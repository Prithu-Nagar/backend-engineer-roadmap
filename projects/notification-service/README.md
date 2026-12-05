# Notification Service

## 1. Overview and MVP scope

A small Flask notification API and in-process worker demonstrating enqueueing, delivery status, bounded retries, exponential backoff, and idempotent request handling. The runnable path uses an in-memory FIFO queue/store and a local provider that records deliveries; it does not send real email, SMS, or push messages. The earlier Observer/Adapter LLD and HLD design notes remain part of this project.

## 2. Technology stack and prerequisites

- Python 3.11+ (`datetime.UTC` is used by the notification model).
- Flask 3.1.3 for the HTTP API.
- pytest 9.1.1 for tests (development dependency).
- No database, Redis, broker, credentials, or network service is required.

## 3. Architecture and project structure

- `app.py`: Flask factory, HTTP routes, response headers, and worker wiring; entry point for the API.
- `models.py`: notification model and lifecycle statuses.
- `service.py`: validation, in-memory notification store, idempotency index, and thread-safe FIFO queue.
- `worker.py`: provider invocation, transient/permanent failure classification, and bounded exponential retry.
- `providers.py`: provider protocol and deterministic local delivery adapter.
- `demo.py`: repeatable retry/idempotency walkthrough.
- `lld_design.py`, `notification_system_design.md`: earlier learning/design artifacts.
- `tests/`: API, service, worker, retry, and idempotency tests.

Flow: API enqueue -> in-memory queue -> worker -> provider adapter -> status update. The API exposes a manual `process-next` operation; it does not launch a background thread automatically.

## 4. Installation

Run from this directory (`projects/notification-service`):

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

`requirements.txt` contains only runtime dependencies. No root-level requirements file or sibling project is needed.

## 5. Configuration

There are no required environment variables. The API uses Flask's default development host/port (`127.0.0.1:5000`) when run directly. The worker's retry defaults are `max_attempts=3` and `base_delay=1.0` seconds; they are set in `NotificationWorker` and can be overridden when constructing it. Do not expose this unauthenticated development API to an untrusted network. No secrets are required or stored.

## 6. Database and state lifecycle

This MVP has no database or migration step. Notification records, idempotency keys, queue items, and local-provider deliveries live only in process memory and are lost when the process exits. Restarting the API starts with empty state. Tests create fresh service instances and do not share persisted state.

## 7. Start and stop

From this directory, with the virtual environment active:

```bash
python app.py
```

The API listens on `http://127.0.0.1:5000`. Stop it with Ctrl+C. The API process owns its own in-memory worker; no separate worker process is started.

## 8. HTTP API usage

No authentication is implemented in this learning MVP.

| Method | Path | Result |
|---|---|---|
| `POST` | `/notifications` | Validates and enqueues a notification; returns `202`. |
| `GET` | `/notifications/<id>` | Returns current status or `404`. |
| `POST` | `/notifications/process-next` | Processes one queued item; returns `processed: true/false`. |

Example (run in another terminal):

```bash
curl -i http://127.0.0.1:5000/notifications -H 'Content-Type: application/json' -H 'Idempotency-Key: order-123' -d '{"recipient":"person@example.com","channel":"email","message":"Your order is ready"}'
curl -i -X POST http://127.0.0.1:5000/notifications/process-next
```

Allowed channels are `email`, `sms`, and `push`. Missing/invalid fields return `400`; reusing an idempotency key with a different payload returns `409`; unknown IDs return `404`. A repeated key with the same payload returns the original notification. Responses include `X-Request-ID`, `X-Content-Type-Options: nosniff`, and `Cache-Control: no-store`.

## 9. Tests

From this directory:

```bash
python -m pytest tests -q
```

The tests cover request validation/status codes, idempotency and key conflicts, local delivery, empty queues, transient retries and exponential delays, retry exhaustion, permanent failures, and queue task accounting. Tests are offline and require no external service.

## 10. Repeatable end-to-end demo

From this directory:

```bash
python demo.py
```

The demo enqueues one email-shaped notification, repeats the same idempotency key, simulates one temporary provider outage, retries immediately using an injected no-op sleeper, and prints final status/attempt/provider ID. Expected outcome: the duplicate reuses the original ID, two worker attempts are processed (first transient failure, then success), final status is `sent`, and one local delivery is recorded. Run it again to start with fresh in-memory state.

## 11. Design decisions and trade-offs

The queue is Python's thread-safe `queue.Queue`; an `RLock` protects the in-memory store and idempotency index. A provider protocol keeps delivery infrastructure replaceable. Only connection/time-out exceptions are retried, using `base_delay * 2 ** (attempts - 1)`; permanent exceptions fail immediately. This keeps the demo deterministic and dependency-light, at the cost of losing state on restart and blocking the request while the worker retry path sleeps.

## 12. Limitations and external integrations

- Queue, state, idempotency, and provider deliveries are process-local and non-durable.
- The API has no authentication/authorization and the worker is triggered manually.
- The local provider records data; it is not an email/SMS/push integration.
- There is no broker, transactional outbox, dead-letter queue, cross-process coordination, or exactly-once delivery guarantee.
- `notification_system_design.md` describes a possible durable architecture; those broker/provider components are design material, not implemented integrations.

## Related design material

See [`notification_system_design.md`](notification_system_design.md) for the HLD and [`lld_design.py`](lld_design.py) for the Observer/Adapter exercise.
