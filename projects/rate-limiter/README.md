# Rate Limiter

**Status:** All three test modules — in-process token bucket, Redis Lua adapter (deterministic in-memory test double), and Flask middleware — collect and pass: 29 tests total. The automated suite is fully offline and requires no Redis server. A live-Redis integration of the real `RedisTokenBucketRateLimiter` Lua script was separately verified against a running Redis 7.4.12 (burst, refill, atomic concurrency, and cross-process key visibility); that evidence is recorded in [`projects/PORTFOLIO_RELEASE.md`](../PORTFOLIO_RELEASE.md).

## 1. Overview

This project implements a token-bucket rate limiter with:
- A thread-safe, process-local implementation with independent buckets per key.
- An injectable monotonic clock for deterministic refill and boundary tests.
- A Redis-backed implementation that executes the read/refill/consume/update operation in one Lua script using Redis server time.
- Flask middleware with quota headers, HTTP 429 responses, and an explicit backend-failure policy.
- Deterministic local demos and tests.

The in-process implementation is the default runnable path. Redis is an optional shared-state adapter; a live Redis deployment is not required for the offline test suite.

## 2. Technology stack and prerequisites

- Python 3.10 or newer.
- Flask 3.1.3 for the HTTP middleware and API demo.
- pytest 9.1.1 for tests.
- Optional: redis-py 8.1.0 for applications choosing the Redis adapter.
- Optional: Redis server 6.2+ for a real Redis-backed run. Docker can be used to start Redis but is not required by the local implementation.

The project pins its dependencies in its own `requirements.txt`; it does not require installing the repository-wide Python dependency set.

## 3. Architecture and project structure

```text
HTTP request
    |
    v
Flask middleware --> trusted key function
    |
    v
Limiter interface
    |                         |
    v                         v
In-process bucket        Redis Lua script
(thread-safe lock)       (atomic shared state)
    |                         |
    +------------+------------+
                 v
          allow / deny decision
                 |
          +------+------+
          |             |
       endpoint       HTTP 429
          |
   quota response headers
```

- `token_bucket.py`: `RateLimitDecision`, per-key bucket state, injectable clock, refill/consume logic, and reset support.
- `redis_token_bucket.py`: Redis Lua script, server-time refill, atomic state update, and idle-key TTL.
- `flask_middleware.py`: global Flask request hooks, trusted key callback, quota headers, and fail-open/fail-closed handling.
- `api_demo.py`: runnable Flask endpoint protected by the in-process limiter.
- `demo.py`: deterministic token-bucket walkthrough.
- `tests/`: token-bucket, middleware contract, and Redis-adapter tests.
- `design_pseudocode.md`: HLD/pseudocode reference; it is not a separate production service.

## 4. Installation

Run these commands from `projects/rate-limiter`:

```bash
python --version
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

To use the optional Redis client adapter, also install:

```bash
python -m pip install -r requirements-redis.txt
```

## 5. Configuration

The in-process demo and Flask API need no environment variables.

`RedisTokenBucketRateLimiter` receives an already-configured Redis client. The library does not silently create a connection or read environment variables. For example, from this directory:

```python
import os
import redis

from redis_token_bucket import RedisTokenBucketRateLimiter

client = redis.Redis.from_url(
    os.environ.get("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=False,
)
limiter = RedisTokenBucketRateLimiter(
    client,
    capacity=100,
    refill_rate=10,
    key_prefix="my-api:rate-limit",
)
decision = limiter.allow("user:123")
```

Set `REDIS_URL` in the environment only when using the optional Redis adapter. The example default is local Redis on port 6379; do not put credentials in source control. Applications are responsible for Redis connection lifecycle, TLS/authentication settings, and their own secret management.

## 6. Database and state lifecycle

There is no relational database, schema migration, or seed step.

- In-process state lives in a Python dictionary and disappears when the process exits. `reset(key)` clears one key; `reset()` clears all keys.
- Redis state is stored under `{key_prefix}:{key}`. The Lua script uses Redis server time and sets a TTL equal to the time required to refill an empty bucket. An idle bucket expires and starts full when used again.
- All application instances must use the same Redis deployment, compatible capacity/refill policy, key derivation, and prefix to share a quota. Different prefixes or Redis databases produce independent quotas.

## 7. Start and use the HTTP API

From `projects/rate-limiter`:

```bash
python api_demo.py
```

The Flask development server listens on `http://127.0.0.1:5000`. Stop it with `Ctrl+C`. The demo applies a five-token bucket with a refill rate of one token per second.

Allowed request:

```bash
curl -i -H "X-Client-ID: demo-user" http://127.0.0.1:5000/resource
```

Expected: HTTP 200, JSON `{"message":"Request allowed"}`, and `X-RateLimit-Limit` / `X-RateLimit-Remaining` headers.

Repeat the same request quickly until the bucket is empty. The next request returns HTTP 429 with JSON error `rate_limit_exceeded` and a `Retry-After` header. The middleware also returns HTTP 503 by default if the limiter backend raises. `fail_open=True` is an explicit alternative and marks the response with `X-RateLimit-Status: unavailable`.

`X-Client-ID` is an untrusted demonstration identity only. Real applications should derive the key from an authenticated principal or API key; do not trust client-supplied forwarding headers unless a trusted proxy has normalized them.

## 8. Local demos

Run the deterministic token-bucket demo from this directory:

```bash
python demo.py
```

It shows three initial allowed requests, a denied fourth request with a one-second retry estimate, then an allowed request after advancing the fake clock.

For a real Redis-backed application, start a Redis service separately and use the configured `RedisTokenBucketRateLimiter` example above. The repository's automated Redis-adapter tests use an atomic in-memory test double; they do not prove a live Redis server integration.

## 9. Tests

From this project directory:

```bash
python -m pytest tests -q
```

The full suite is **29 tests** across three modules. Run a single module the same way, for example `python -m pytest tests/test_token_bucket.py -q`.

| Module | Count | What it verifies | Runs offline? |
|---|---|---|---|
| `tests/test_token_bucket.py` | 12 | Token consumption, fractional refill, capacity ceiling, retry-after calculation, key isolation, backward-clock handling, reset, invalid policy/input, and concurrent requests. | Yes |
| `tests/test_flask_middleware.py` | 5 | Flask allowed/rejected response semantics, quota headers, fail-closed 503, fail-open behavior, and invalid middleware configuration. | Yes (requires Flask from `requirements.txt`) |
| `tests/test_redis_token_bucket.py` | 12 | Redis Lua adapter invocation contract, shared atomic state across adapter instances, TTL calculation, concurrency, key prefixes, and invalid responses. | Yes (uses a deterministic in-memory Redis test double — no Redis server needed) |

All three modules run offline. The Redis-adapter tests deliberately use an in-memory test double that mirrors the Lua script's atomic read/refill/consume/update semantics; they prove the adapter contract but not a live Redis server. No Redis server or credentials are needed for the default test suite.

**Live Redis integration.** A real-server run of the `RedisTokenBucketRateLimiter` Lua script (burst: 3 allowed / 2 rejected at capacity; refill after the token period; exactly 4 of 20 concurrent threads admitted at capacity 4; cross-process key visibility) was verified against live Redis 7.4.12. That evidence is recorded in [`projects/PORTFOLIO_RELEASE.md`](../PORTFOLIO_RELEASE.md). For a self-serve smoke check, start a Redis server and call `limiter.allow()` twice with a capacity of one; the second call should be denied until refill.

## 10. Repeatable end-to-end demonstration

1. Change into `projects/rate-limiter`.
2. Create and activate `.venv`, then install `requirements.txt`.
3. Run `python demo.py` and confirm the fourth request is denied and the next is allowed after the fake clock advances.
4. Run `python api_demo.py` in a terminal.
5. In another terminal, send repeated `curl -i -H "X-Client-ID: demo-user" http://127.0.0.1:5000/resource` requests. Confirm HTTP 200 responses until the quota is exhausted, then HTTP 429 with `Retry-After`.
6. Stop the server with `Ctrl+C`. No persistent local database or state reset is required.

## 11. Architectural decisions and trade-offs

- Token bucket allows short bursts up to capacity while enforcing a long-term average refill rate.
- The in-process implementation uses a lock around read/refill/consume so concurrent threads in one process cannot overdraw a bucket. It does not coordinate separate processes.
- The Redis implementation performs the decision in one Lua script, preventing read-modify-write races across application instances. Redis server time avoids relying on application-host clock synchronization.
- Redis keys expire after a full-refill interval to avoid retaining idle bucket state indefinitely.
- Middleware fails closed with HTTP 503 on backend errors by default. Fail-open is configurable but may bypass quota enforcement during a Redis outage.
- The middleware accepts an injected identity function so the application controls trusted identity derivation.

## 12. Limitations and external integrations

- The in-process limiter is single-process only; multiple workers have independent counters.
- Redis is an optional adapter, not an automatically provisioned service. The committed automated tests use a deterministic fake client and do not, by themselves, prove a live Redis server; a live-Redis run of the Lua script (burst/refill/concurrency/visibility) was verified against Redis 7.4.12 and is recorded in [`projects/PORTFOLIO_RELEASE.md`](../PORTFOLIO_RELEASE.md).
- The Redis adapter does not manage connection pools, TLS, credentials, retries, metrics, or failover. The caller owns those operational concerns.
- The Flask demo uses an untrusted `X-Client-ID` header solely for demonstration. It is not authentication.
- The middleware is global to the Flask app where registered; per-route policies, dynamic policy storage, and metrics are outside this MVP.
- `design_pseudocode.md` includes broader design discussion; pseudocode is not an implemented distributed gateway.
