# Chatty Rooms

## 1. Overview and MVP scope

An authenticated, single-process chat MVP combining a Flask REST API, SQLite message history, and room-scoped WebSockets. Users register and log in, create rooms, add members as room owners, send messages, read history, and exchange live messages with currently connected room members. Client-generated message IDs make retries idempotent.

## 2. Technology stack and prerequisites

- Python 3.10+.
- Flask 3.1.3, Flask-Sock 0.7.0, and simple-websocket 1.1.0.
- pytest 9.1.1 for tests.
- SQLite is included with Python; no external database or broker is required.
- A WebSocket-capable client is needed for the live demo (the integration tests use `simple-websocket`).
- Health check endpoint: `GET /health`.

## 3. Architecture and project structure

- `app.py`: Flask application factory, SQLite schema initialization, authentication, room/message REST routes, and WebSocket lifecycle; application entry point.
- `templates/index.html`, `static/style.css`, `static/app.js`: a thin dark-theme demo UI served by the same service, so two people can register, share a room, and watch live WebSocket messages.
- `architecture.md`: component diagram, schema, request flows, guarantees, and limitations.
- `tests/test_chat_api.py`: REST, persistence, authorization, WebSocket broadcast, and reconnect-idempotency integration tests.
- `requirements.txt` and `requirements-dev.txt`: project-local runtime and test dependencies.

REST and WebSocket handlers share the same SQLite database. Messages are committed before live broadcast. A process-local registry tracks active sockets by room; the database remains the source of truth for history.

## 4. Installation

Run from `projects/chatty-rooms` (not the repository root):

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

For runtime-only use, install `requirements.txt`. This project does not require another project's environment or root dependency file.

## 5. Configuration

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `CHAT_DATABASE` | No | `chat.sqlite3` beside `app.py` | SQLite file path; parent directories are created automatically. |
| `CHAT_SECRET_KEY` | Required outside local development | `local-chat-secret-change-before-deployment` | HMAC signing key for one-hour bearer tokens. |

Set a long random `CHAT_SECRET_KEY` and keep it out of source control. The fallback is for local learning only. No `.env` loader is included; export variables in the shell before starting the server.

## 6. Database lifecycle

The application creates the SQLite database, tables, indexes, and the `client_message_id` compatibility column when `create_app()` runs. No separate migration command or seed data is required. The default file is `projects/chatty-rooms/chat.sqlite3` when launched from any working directory. To use an isolated database, set `CHAT_DATABASE` to a new path; parent directories are created. To reset, stop the server and delete the selected SQLite file (and any `-wal`/`-shm` sidecars). Tests use a fresh `tmp_path` database per test.

## 7. Start and stop

From this directory with the virtual environment active:

```bash
python app.py
```

The service listens on `http://127.0.0.1:5001`; WebSockets use `ws://127.0.0.1:5001`. Schema initialization occurs at startup. Stop with Ctrl+C. Health check: `curl http://127.0.0.1:5001/health`.

## 8. API and WebSocket usage

Authentication uses `Authorization: Bearer <access_token>` for REST routes. Passwords are stored as salted scrypt hashes; access tokens are HMAC-signed and expire after one hour. Only room members can read/send messages or connect to that room; only the owner can add members.

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/` | Demo UI (HTML page). |
| `POST` | `/auth/register`, `/auth/login` | Register and obtain a token. |
| `POST` | `/rooms` | Create a room; creator becomes owner/member. |
| `GET` | `/rooms` | List the caller's rooms. |
| `POST` | `/rooms/<room_id>/members` | Owner adds an existing user (`{"user_id": 2}`). |
| `POST` | `/rooms/<room_id>/messages` | Persist a message; optional `client_message_id`. |
| `GET` | `/rooms/<room_id>/messages?limit=50&before_id=<id>` | Read chronological history page. |
| WebSocket | `/ws/rooms/<room_id>` | Authenticate and send/broadcast live messages. |
| `GET` | `/health` | Process health. |

Bodies must be non-empty and are limited to 4,000 characters; history page size is capped at 100. Invalid payloads return `400`, missing/invalid authentication returns `401`, non-member access returns `403`, and unknown rooms/users return `404`. REST message retries with the same client ID return the original message with `duplicate: true`.

For WebSocket clients, connect to `ws://127.0.0.1:5001/ws/rooms/<room_id>` and send the first JSON frame `{"token":"<access_token>"}`. On `{"type":"ready"}`, send `{"type":"send","body":"Hello","client_message_id":"stable-client-id"}`. A new message is broadcast as a `message` event to connected members. On reconnect, request REST history and retry any unacknowledged send with the same client ID; the server acknowledges the existing row without broadcasting a duplicate. Never put the token in the WebSocket URL.

## 9. Tests

From this directory:

```bash
python -m pytest tests -q
```

Tests exercise registration/login, room membership and owner authorization, persistence across app instances, input validation, history pagination, REST idempotency, WebSocket authentication, live delivery, broadcast, and reconnect deduplication. The WebSocket integration tests start a local threaded Werkzeug server and use the installed `simple-websocket` client; no external service is required.

## 10. Repeatable end-to-end demo

1. Start the service with `python app.py` and check `/health`.
2. Register Alice and Bob and log in as Alice (repeat login for Bob):

   ```bash
   curl -s http://127.0.0.1:5001/auth/register -H 'Content-Type: application/json' -d '{"username":"alice","password":"correct-horse"}'
   curl -s http://127.0.0.1:5001/auth/register -H 'Content-Type: application/json' -d '{"username":"bob","password":"correct-horse"}'
   curl -s http://127.0.0.1:5001/auth/login -H 'Content-Type: application/json' -d '{"username":"alice","password":"correct-horse"}'
   ```

3. Set Alice's token and Bob's registration ID. Create a room, then copy the returned room `id` into `ROOM_ID`.

   ```bash
   export TOKEN='<alice-access-token>' BOB_ID='<bob-user-id>'
   curl -s http://127.0.0.1:5001/rooms -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' -d '{"name":"general"}'
   export ROOM_ID='<room-id-from-create-response>'
   curl -s "http://127.0.0.1:5001/rooms/$ROOM_ID/members" -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' -d "{\"user_id\":$BOB_ID}"
   ```

4. Send a REST message and repeat the same client ID. The first response is `201`; the retry returns `200` with `duplicate: true` and the same message ID.

   ```bash
   curl -s "http://127.0.0.1:5001/rooms/$ROOM_ID/messages" -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' -d '{"body":"hello room","client_message_id":"demo-1"}'
   curl -s "http://127.0.0.1:5001/rooms/$ROOM_ID/messages" -H "Authorization: Bearer $TOKEN"
   ```

5. Connect two WebSocket clients as Alice and Bob to `ws://127.0.0.1:5001/ws/rooms/$ROOM_ID`; send each the first frame `{"token":"<access-token>"}` and wait for `{"type":"ready"}`. Send `{"type":"send","body":"Hello live","client_message_id":"live-1"}` from Alice. Both sockets receive the same persisted `message` event. After reconnect, retry `live-1`; the server acknowledges the original message only to the retrying socket.

For a clean rerun, stop the server and remove the configured SQLite database. The automated WebSocket integration test is the reproducible executable live-flow demonstration.

## 11. Design decisions and trade-offs

SQLite provides durable local history without an external service; schema setup is performed by the app factory because this MVP has no migration framework. HMAC tokens and scrypt avoid additional auth dependencies. A partial unique index enforces idempotency per room/sender/client ID. Persist-before-broadcast avoids announcing messages that failed to commit. History uses an ID cursor and returns each page chronologically. The socket registry is deliberately process-local to keep the MVP understandable.

## 12. Limitations and external integrations

- Live fan-out reaches sockets connected to the same application process only; multiple workers/hosts need shared pub/sub or a broker.
- Reconnect recovery is client-driven through REST history; there is no automatic WebSocket replay handshake.
- No presence, typing indicators, read receipts, edits/deletes, moderation, or slow-consumer backpressure.
- Tokens have no refresh/revocation endpoint; use TLS and managed secrets in a real deployment.
- SQLite and Flask's development server are local MVP choices, not production deployment infrastructure.

## 13. Deployment (Render)

The service is deployed on Render as a persistent Web Service (WebSockets need a live process, so it cannot run on static/serverless hosts).

- Repository: `backend-engineer-roadmap`, **Root Directory** `projects/chatty-rooms`
- Build Command: `pip install -r requirements.txt`
- Start Command: set in the Render dashboard to the line in the `Procfile` in this directory — `gunicorn --worker-class gevent --workers 1 --bind 0.0.0.0:$PORT 'app:create_app()'`
- Health Check Path: `/health`
- Env vars: `CHAT_SECRET_KEY` (random 64-hex; **required** outside local dev). Optional `CHAT_DATABASE` (default: `chat.sqlite3` beside `app.py`).

Two settings are not optional:

- **`--worker-class gevent`** — Flask-Sock speaks the WebSocket protocol; gunicorn's default `sync` workers cannot handle the upgrade, so live chat silently dies while REST still works.
- **`--workers 1`** — connected sockets live in a process-local registry; with 2+ workers, two tabs may land on different workers and never see each other's messages.

Notes: `app.py` has no module-level `app` instance, so the start target is the factory form `'app:create_app()'` (gunicorn supports callables). `GET /` now serves the demo UI (`templates/index.html` plus `static/style.css` and `static/app.js`); all other 404/health/worker notes stand. The SQLite file lives on Render's ephemeral disk, so users, rooms, and messages reset on redeploy (a demo-grade trade-off, see section 12).

**Live:** <https://chatty-rooms.onrender.com>

No UptimeRobot keepalive monitor is attached to this service yet. Since the service now has a landing UI at `GET /`, a keepalive may make sense to soften free-tier cold starts — an out-of-scope follow-up for this repo.
