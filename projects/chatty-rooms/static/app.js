// Chat demo client — thin vanilla JS, no framework, no build step.
// REST handles auth, history and the resubmit fallback; the WebSocket
// carries live fan-out. The backend persists every message to SQLite
// before broadcasting it, so a send shows as "sending…" until the
// server row (or a duplicate ack) comes back.
//
// NOTE: the localStorage session below is a demo-only convenience; a
// production client would use a hardened session strategy.

(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);

  // ---- session -------------------------------------------------------------
  let token = localStorage.getItem("chat.token");
  let userId = localStorage.getItem("chat.id");
  let username = localStorage.getItem("chat.username");

  // ---- room / socket state ---------------------------------------------------
  let currentRoom = null;        // { id, name }
  let socket = null;
  let ready = false;
  let reconnectTimer = null;
  let reconnectDelay = 1000;     // ~1 s start, ~10 s cap
  let reconnectFails = 0;
  const pending = new Map();     // client_message_id -> { node, body }
  let nextBeforeId = null;       // cursor for "load earlier messages"

  // ---- tiny helpers -----------------------------------------------------------

  async function api(path, opts = {}) {
    const res = await fetch(path, {
      ...opts,
      headers: {
        ...(opts.body ? { "Content-Type": "application/json" } : {}),
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
    });
    let data = null;
    try { data = await res.json(); } catch { /* some errors have no JSON body */ }
    if (!res.ok) {
      const err = new Error("api_error");
      err.status = res.status;
      err.code = data ? data.error || data.code : null;
      throw err;
    }
    return data;
  }

  let bannerTimer = null;
  function showToast(msg) {
    const banner = $("banner");
    banner.textContent = msg;
    banner.hidden = false;
    clearTimeout(bannerTimer);
    bannerTimer = setTimeout(() => { banner.hidden = true; }, 4500);
  }

  const ERRORS = {
    forbidden: "You're not a member of this room",
    room_not_found: "Room doesn't exist (data may have reset on deploy)",
    username_unavailable: "Take another username",
    user_not_found: "No such user ID",
    invalid_credentials: "Wrong username or password",
  };
  function friendlyError(err) {
    if (err.code && ERRORS[err.code]) return ERRORS[err.code];
    if (err.status === 401) return "Session expired — sign in again";
    return "Something went wrong — try again";
  }

  function fmtTime(unixSeconds) {
    const d = new Date(unixSeconds * 1000);
    return d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", hour12: false });
  }

  // The token payload is base64url JSON with a "sub" claim (our user id).
  // There is no /me endpoint, so a login without a previously stored id
  // recovers the id from the token the server just issued.
  function readIdFromToken(t) {
    try {
      const payload = t.split(".")[0];
      const b64 = payload.replace(/-/g, "+").replace(/_/g, "/") +
        "=".repeat((4 - (payload.length % 4)) % 4);
      const claims = JSON.parse(atob(b64));
      return claims.sub != null ? String(claims.sub) : null;
    } catch {
      return null;
    }
  }

  // ---- views -------------------------------------------------------------------

  function clearSession() {
    localStorage.removeItem("chat.token");
    localStorage.removeItem("chat.id");
    localStorage.removeItem("chat.username");
    token = null;
    userId = null;
    username = null;
  }

  function closeSocket() {
    if (reconnectTimer) { clearTimeout(reconnectTimer); reconnectTimer = null; }
    reconnectFails = 0;
    reconnectDelay = 1000;
    if (socket) {
      socket.onclose = null; // no reconnect from a socket we're discarding
      try { socket.close(); } catch { /* already closed */ }
      socket = null;
    }
    ready = false;
  }

  function showAuthView() {
    closeSocket();
    currentRoom = null;
    pending.clear();
    $("app-view").hidden = true;
    $("auth-view").hidden = false;
    setTab("login");
    $("auth-error").textContent = "";
  }

  function showAppView() {
    closeSocket();
    currentRoom = null;
    pending.clear();
    $("auth-view").hidden = true;
    $("app-view").hidden = false;
    $("room-view").hidden = true;
    $("room-empty").hidden = false;
    $("who").textContent = username || "you";
    $("user-id").textContent = userId ? "#" + userId : "";
    loadRooms();
  }

  function setTab(which) {
    $("login-form").hidden = which !== "login";
    $("register-form").hidden = which !== "register";
    $("tab-login").classList.toggle("active", which === "login");
    $("tab-register").classList.toggle("active", which === "register");
    $("auth-error").textContent = "";
  }

  async function loadRooms() {
    try {
      const data = await api("/rooms");
      const list = $("room-list");
      list.innerHTML = "";
      for (const r of data.rooms) {
        const li = document.createElement("li");
        const btn = document.createElement("button");
        btn.textContent = r.name;
        btn.title = `room #${r.id}`;
        btn.addEventListener("click", () => enterRoom(r.id, r.name));
        li.appendChild(btn);
        list.appendChild(li);
      }
    } catch (err) {
      if (err.status === 401) {
        clearSession();
        showAuthView();
        showToast("Session expired — sign in again");
        return;
      }
      showToast(friendlyError(err));
    }
  }

  // ---- auth ---------------------------------------------------------------------

  $("tab-login").addEventListener("click", () => setTab("login"));
  $("tab-register").addEventListener("click", () => setTab("register"));

  function startSession(newToken, id, uname) {
    token = newToken;
    localStorage.setItem("chat.token", token);
    userId = id != null ? String(id) : (localStorage.getItem("chat.id") || readIdFromToken(token));
    if (userId) localStorage.setItem("chat.id", userId);
    username = uname || localStorage.getItem("chat.username");
    if (username) localStorage.setItem("chat.username", username);
    showAppView();
  }

  $("login-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    $("auth-error").textContent = "";
    try {
      const uname = $("login-username").value.trim();
      const data = await api("/auth/login", {
        method: "POST",
        body: JSON.stringify({ username: uname, password: $("login-password").value }),
      });
      startSession(data.access_token, null, uname);
    } catch (err) {
      $("auth-error").textContent = friendlyError(err);
    }
  });

  $("register-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    $("auth-error").textContent = "";
    try {
      const reg = await api("/auth/register", {
        method: "POST",
        body: JSON.stringify({
          username: $("reg-username").value.trim(),
          password: $("reg-password").value,
        }),
      });
      const login = await api("/auth/login", {
        method: "POST",
        body: JSON.stringify({ username: reg.username, password: $("reg-password").value }),
      });
      startSession(login.access_token, reg.id, reg.username);
    } catch (err) {
      $("auth-error").textContent = friendlyError(err);
    }
  });

  $("sign-out").addEventListener("click", () => {
    clearSession();
    showAuthView();
  });

  // ---- rooms -------------------------------------------------------------------------

  $("new-room-btn").addEventListener("click", async () => {
    const name = prompt("Room name:");
    if (!name || !name.trim()) return;
    try {
      const r = await api("/rooms", {
        method: "POST",
        body: JSON.stringify({ name: name.trim() }),
      });
      await loadRooms();
      enterRoom(r.id, r.name);
    } catch (err) {
      showToast(friendlyError(err));
    }
  });

  async function enterRoom(id, name) {
    closeSocket();
    currentRoom = { id, name };
    pending.clear();
    nextBeforeId = null;
    $("room-empty").hidden = true;
    $("room-view").hidden = false;
    $("room-name").textContent = name;
    $("room-id").textContent = "#" + id;
    $("messages").innerHTML = "";
    markCurrentRoom(id);
    setStatus("connecting");
    await loadHistory(true);
    openSocket();
  }

  function markCurrentRoom(id) {
    [...$("room-list").querySelectorAll("button")].forEach((b) => {
      b.classList.toggle("current", b.title === `room #${id}`);
    });
  }

  async function loadHistory(reset) {
    if (!currentRoom) return;
    try {
      const qs = reset
        ? "?limit=50"
        : (nextBeforeId ? `?limit=50&before_id=${nextBeforeId}` : "?limit=50");
      const data = await api(`/rooms/${currentRoom.id}/messages${qs}`);
      const box = $("messages");
      if (reset) {
        box.innerHTML = "";
        for (const m of data.messages) renderMessage(m);
        nextBeforeId = data.next_before_id;
        box.scrollTop = box.scrollHeight;
      } else {
        // Prepend the older page (oldest ends up on top).
        const frag = document.createDocumentFragment();
        for (let i = data.messages.length - 1; i >= 0; i--) {
          frag.appendChild(renderMessage(data.messages[i]) || document.createElement("span"));
        }
        box.insertBefore(frag, box.firstChild);
        nextBeforeId = data.next_before_id;
        box.scrollTop = 0;
      }
      $("load-older").hidden = nextBeforeId == null;
    } catch (err) {
      showToast(friendlyError(err));
    }
  }

  $("load-older").addEventListener("click", () => loadHistory(false));

  $("add-member-btn").addEventListener("click", async () => {
    const uid = $("add-member").value.trim();
    if (!uid || !currentRoom) return;
    try {
      await api(`/rooms/${currentRoom.id}/members`, {
        method: "POST",
        body: JSON.stringify({ user_id: parseInt(uid, 10) }),
      });
      $("add-member").value = "";
      showToast(`User #${uid} added to ${currentRoom.name}`);
    } catch (err) {
      showToast(friendlyError(err));
    }
  });

  // ---- messages (optimistic + idempotent) ------------------------------------------------

  function renderMessage(m) {
    const box = $("messages");
    const dup =
      (m.id != null && box.querySelector(`[data-id="${m.id}"]`)) ||
      (m.client_message_id && box.querySelector(`[data-cmid="${m.client_message_id}"]`));
    if (dup) return null; // never render the same row twice

    const own = m.sender_id != null && String(m.sender_id) === String(userId);
    const div = document.createElement("div");
    div.className = "msg " + (own ? "own" : "other");
    if (m.id != null) div.dataset.id = String(m.id);
    if (m.client_message_id) div.dataset.cmid = m.client_message_id;
    const meta = document.createElement("div");
    meta.className = "meta";
    meta.textContent = `${m.sender_username || "?"} · ${fmtTime(m.created_at)}`;
    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = m.body;
    div.appendChild(meta);
    div.appendChild(bubble);
    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
    return div;
  }

  function optimisticAppend(cmid, body) {
    const node = renderMessage({
      id: null,
      sender_id: userId ? Number(userId) : 0,
      sender_username: username || "you",
      body,
      created_at: Math.floor(Date.now() / 1000),
      client_message_id: cmid,
    });
    node.classList.add("pending");
    pending.set(cmid, { node, body });
  }

  function resolvePending(cmid) {
    const entry = pending.get(cmid);
    if (entry) {
      entry.node.remove();
      pending.delete(cmid);
    }
  }

  function send(body) {
    const cmid = crypto.randomUUID();
    optimisticAppend(cmid, body);
    if (socket && socket.readyState === WebSocket.OPEN && ready) {
      socket.send(JSON.stringify({ type: "send", body, client_message_id: cmid }));
    } else {
      // Socket is down — REST fallback with the same client id (idempotent).
      api(`/rooms/${currentRoom.id}/messages`, {
        method: "POST",
        body: JSON.stringify({ body, client_message_id: cmid }),
      })
        .then((m) => {
          resolvePending(cmid);
          renderMessage(m); // dedup-safe if the socket ack arrives too
        })
        .catch((err) => {
          resolvePending(cmid);
          showToast(friendlyError(err));
        });
    }
  }

  $("composer").addEventListener("submit", (e) => {
    e.preventDefault();
    const body = $("msg-body").value.trim();
    if (!body || !currentRoom) return;
    $("msg-body").value = "";
    send(body);
  });

  // ---- websocket ----------------------------------------------------------------------

  function openSocket() {
    if (!currentRoom) return;
    const proto = location.protocol === "https:" ? "wss:" : "ws:";
    socket = new WebSocket(`${proto}//${location.host}/ws/rooms/${currentRoom.id}`);

    socket.onopen = () => {
      // First frame carries the token — it never goes in the URL.
      socket.send(JSON.stringify({ token }));
    };

    socket.onmessage = (ev) => {
      let f;
      try { f = JSON.parse(ev.data); } catch { return; }
      if (f.type === "ready") {
        ready = true;
        reconnectFails = 0;
        reconnectDelay = 1000;
        setStatus("live");
        loadHistory(true).then(resubmitPending); // catch up, then resubmit unacked sends
      } else if (f.type === "message") {
        const m = f.message;
        if (m.client_message_id && pending.has(m.client_message_id)) {
          resolvePending(m.client_message_id); // our send got persisted — drop "sending…"
        }
        renderMessage(m); // safe for duplicate acks: deduped by row id / client id
      } else if (f.type === "error") {
        ready = false;
        if (f.error === "unauthorized") {
          clearSession();
          showAuthView();
          showToast("Session expired — sign in again");
        } else if (f.error === "forbidden") {
          showToast("You're not a member of this room");
        } else {
          showToast(`Socket error: ${f.error}`);
        }
        setStatus("closed");
      }
    };

    socket.onclose = () => {
      ready = false;
      socket = null;
      if (!currentRoom) return;
      if (reconnectFails >= 5) { setStatus("closed"); return; } // gave up for this session
      reconnectFails += 1;
      setStatus("reconnecting");
      const delay = reconnectDelay;
      reconnectDelay = Math.min(reconnectDelay * 1.8, 10000); // ~1 s → cap ~10 s
      reconnectTimer = setTimeout(() => {
        reconnectTimer = null;
        if (currentRoom) openSocket(); // reopen re-auths, then recovers in onmessage
      }, delay);
    };
  }

  // After a reconnect, re-send still-pending messages with their original
  // client ids. The server's dedup index makes retries no-ops, so this can
  // never double-post.
  function resubmitPending() {
    if (!socket || socket.readyState !== WebSocket.OPEN) return;
    for (const [cmid, entry] of pending) {
      socket.send(JSON.stringify({
        type: "send",
        body: entry.body,
        client_message_id: cmid,
      }));
    }
  }

  function setStatus(state) {
    const el = $("conn-status");
    el.className = state;
    el.innerHTML = "";
    const dot = document.createElement("span");
    dot.className = "dot";
    const label = document.createElement("span");
    label.textContent = {
      live: "Live",
      reconnecting: "Reconnecting…",
      closed: "Closed",
      connecting: "Connecting…",
    }[state] || "";
    el.appendChild(dot);
    el.appendChild(label);
  }

  // ---- boot --------------------------------------------------------------------------------

  (function boot() {
    if (token) {
      userId = userId || readIdFromToken(token);
      if (userId) localStorage.setItem("chat.id", userId);
      showAppView(); // loadRooms() 401s → back to the auth view
    } else {
      showAuthView();
    }
  })();
})();
