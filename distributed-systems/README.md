# Distributed Systems Lab

Practical patterns for building backend systems that coordinate work across
processes, machines, and time. Each pattern below follows the same structure:
what it is, why it matters, where it is used in the wild, a runnable example,
an exercise, common mistakes, interview questions, and an advanced challenge.

## Contents

Executable examples in this directory:

- [`websocket_concepts.py`](websocket_concepts.py) — connection lifecycle,
  fan-out, and slow-consumer handling for a real-time channel.
- [`event_driven_api_patterns.py`](event_driven_api_patterns.py) — outbox
  publication, consumer-side idempotency, and publisher/consumer contracts.
- [`streaming_responses.py`](streaming_responses.py) — chunked delivery with
  `asyncio` and FastAPI `StreamingResponse`, including cancellation.
- [`background_jobs.py`](background_jobs.py) — in-process job queue with
  worker pool, retries, and graceful shutdown.
- [`job_scheduling.py`](job_scheduling.py) — priority-queue scheduler with
  deduplication and bounded execution windows.

Supporting documentation:

- [`distributed_systems_interview.md`](distributed_systems_interview.md) —
  interview-oriented notes on these patterns.

Design documents that complement the examples (in
[`../system-design/`](../system-design/)):

- [`message_queues.md`](../system-design/message_queues.md)
- [`worker-queues.md`](../system-design/worker-queues.md)
- [`event-driven-architecture.md`](../system-design/event-driven-architecture.md)
- [`distributed-locks.md`](../system-design/distributed-locks.md)
- [`idempotency.md`](../system-design/idempotency.md)
- [`retries.md`](../system-design/retries.md) and
  [`circuit-breakers-bulkheads.md`](../system-design/circuit-breakers-bulkheads.md)

## 1. Background Job Processing

**What:** Decouple work that does not need to complete inside the request
lifecycle from the request path. The API enqueues a durable description of the
work; a worker process claims and executes it, with retry and dead-lettering
on failure.

**Why it matters:** A request that waits for email delivery, report
generation, or video transcoding is slow, fragile, and couples your latency
budget to third-party services. Moving that work to a queue gives you
independent scaling, bounded request latency, and a buffer that absorbs
spikes.

**Real-world use:** Celery workers for Django/Flask task suites; RabbitMQ or
Redis Streams as durable brokers; AWS SQS/Cloud Tasks in managed
environments; the notification worker in
[`../projects/notification-service/worker.py`](../projects/notification-service/worker.py)
in this repository.

**Runnable example:** `background_jobs.py` implements a stdlib job queue with
worker threads, exponential-backoff retries, and a shutdown hook. Run it:

```bash
python distributed-systems/background_jobs.py
```

**Exercise:** Extend `background_jobs.py` with a dead-letter queue: after
`max_retries`, persist the failed job (its input + last error) to a separate
queue and emit a structured log line with a correlation id.

**Common mistakes:**

- Retrying *every* failure — idempotent-but-slow is fine, non-idempotent
  retries are data corruption. Classify errors first.
- Unbounded queues — memory growth under load; backpressure or a durable
  broker is required.
- No idempotency key on the consumer side — duplicates are normal in queue
  systems (at-least-once), so consumers must deduplicate.

**Interview questions:** At-least-once vs exactly-once? How do you make a
consumer idempotent? What is a poison pill and how do you handle it? How do
you scale workers vs the broker?

**Advanced challenge:** Implement a lease-based worker claim (like
Celery's `acks_late`) where a crashed worker's jobs are reclaimed by other
workers after a lease timeout.

## 2. Job Scheduling

**What:** Deterministic, prioritized execution of work at the right time:
fixed-delay retries, periodic runs, and priority-ordered dispatch.

**Why it matters:** "Eventually" needs a policy. Scheduling answers *when*
and *in what order*, which is a product decision with cost and latency
consequences.

**Real-world use:** Cron-style periodic batch runs; retry ladders after
upstream 5xx; rate-shaped dispatch to third-party APIs.

**Runnable example:** `job_scheduling.py` uses a heap-based priority queue
with `(priority, sequence)` ordering so equal-priority jobs run FIFO. Run:

```bash
python distributed-systems/job_scheduling.py
```

**Exercise:** Add a per-key cooldown: submitting a job for a key already in
cooldown returns the existing run instead of scheduling a second one.

**Common mistakes:** Scheduling duplicate periodic runs with overlapping
durations (add a lock or a "last run before next run" guard); ignoring
timezone/DST in cron expressions.

**Interview questions:** How does a priority queue stay correct under
worker scaling? How would you add a rate limit to dispatch without a
central broker?

**Advanced challenge:** Implement a bounded executor: at most N jobs run
concurrently; a high-priority job can preempt a running low-priority one
(cooperative cancellation point only).

## 3. Message Queues and Event-Driven Flows

**What:** Producer → broker → consumer pipelines. The producer publishes a
fact ("order-placed"), not a command ("give me your order"); consumers
react.

**Why it matters:** Loosely couples services in time and space; one event
can fan out to many consumers; the broker buffers bursts.

**Real-world use:** Kafka for event logs; RabbitMQ for task work; outbox
patterns to keep DB writes and event publication consistent.

**Runnable example:** `event_driven_api_patterns.py` models an outbox table,
a publisher that drains it, and consumers that deduplicate by event id.
Run:

```bash
python distributed-systems/event_driven_api_patterns.py
```

**Exercise:** Add a schema-version field to the event and write a consumer
that rejects unknown major versions with a structured error.

**Common mistakes:** Using events for synchronous request/response (use
HTTP); publishing before the transaction commits (use the outbox pattern in
`event_driven_api_patterns.py`); consumers that are not idempotent.

**Interview questions:** When do you choose a queue over an event log?
What does at-least-once mean for your consumer? What is the outbox pattern
and why does it exist?

**Advanced challenge:** Extend the outbox with a publish-confirmation log so
a crashed publisher can resume without re-sending unpublished events only —
you must also detect and replay published-but-unacknowledged events.

## 4. WebSockets and Real-Time Delivery

**What:** A long-lived, bidirectional TCP connection. The server *pushes*
events; the client sends input. Replaces polling when latency or message
volume make polling uneconomical.

**Why it matters:** Chat, live dashboards, multiplayer state sync, and
streaming notifications are fundamentally push workloads.

**Real-world use:** The
[`../projects/chatty-rooms/`](../projects/chatty-rooms/) project in this
repository; Socket.IO in client-heavy products; Redis Pub/Sub for
fan-out across app instances.

**Runnable example:** `websocket_concepts.py` is an importable reference
module implementing a room-scoped connection manager with fan-out and
failure isolation. The folder is hyphenated (`distributed-systems`), so it
is not a conventional import package — load the file by path instead:

```python
import asyncio
import importlib.util

spec = importlib.util.spec_from_file_location(
    "websocket_concepts", "distributed-systems/websocket_concepts.py"
)
mod = importlib.util.module_from_spec(spec)
import sys

sys.modules["websocket_concepts"] = mod  # dataclasses needs the module registered
spec.loader.exec_module(mod)


class FakeConnection:  # anything with an async send() satisfies the Protocol
    def __init__(self):
        self.received = []

    async def send(self, message: str) -> None:
        self.received.append(message)


manager = mod.ConnectionManager()
conn = FakeConnection()
manager.connect("general", conn)
asyncio.run(
    mod.handle_message(
        manager, mod.ChatMessage(room_id="general", sender_id=1, body="hi")
    )
)
print(conn.received)  # ['hi']
```

(No CLI demo is shipped; the module is unit-testable and framework-neutral.
The end-to-end real-time version lives in
[`../projects/chatty-rooms/`](../projects/chatty-rooms/).)

**Exercise:** Add heartbeats: a connection with no ping within 30 seconds is
reaped and its rooms updated.

**Common mistakes:** One process per user connection (you cannot scale
past one host without a shared fan-out broker); unbounded per-socket buffers
(memory blowup from one slow client); doing auth only at connect time
(token expires mid-session).

**Interview questions:** How do you scale WebSockets beyond a single
instance? What happens on reconnect — how does a client catch up? Why bound
the per-socket outbox?

**Advanced challenge:** Implement resumable delivery: assign each message a
monotonic sequence per room; a reconnecting client sends its last seen
sequence and the server replays from the ring buffer.

## 5. Streaming Responses

**What:** Produce the response body in chunks over the open HTTP
connection instead of buffering the whole body.

**Why it matters:** LLM answer streaming, live log tailing, and
large-report delivery all need first-byte latency far below
total-generation time.

**Real-world use:** `StreamingResponse` in FastAPI; SSE for browsers;
generator-based responses in Flask.

**Runnable example:** `streaming_responses.py` wires an `async` producer
into a FastAPI `StreamingResponse` — `/stream` for chunked text and
`/events` for Server-Sent Events. It requires FastAPI (available in the
root `.venv`). The folder is hyphenated, so load it by path:

```python
import asyncio
import importlib.util

spec = importlib.util.spec_from_file_location(
    "streaming_responses", "distributed-systems/streaming_responses.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


async def collect(agen):
    return [item async for item in agen]


print(asyncio.run(collect(mod.token_stream(["stream", "ing"]))))
# -> ['stream', 'ing']
print(asyncio.run(collect(mod.sse_stream([{"status": "started"}]))))
# -> ['data: {"status": "started"}\n\n']
```

`mod.app` is a ready FastAPI instance with the `/stream` and `/events`
routes — host it with uvicorn if you want to observe the chunked
delivery over HTTP.

**Exercise:** Add a per-chunk timeout: if the producer stalls for more than
5 seconds, the consumer cancels it and closes the stream with a reason.

**Common mistakes:** Buffering the entire body "just in case" (defeats the
point); forgetting that the client may disconnect mid-stream (your
producer must be cancellation-safe); sending partial JSON in streaming JSON
APIs without framing.

**Interview questions:** How does cancellation propagate through an async
generator? What is the difference between SSE and a raw chunked body? How
would you implement resume-from-offset for a streaming endpoint?

**Advanced challenge:** Build a backpressure-aware producer: if the client
drains slowly, the producer must apply pressure (bounded queue between
producer and response writer) and degrade gracefully rather than OOM the
process.

## Exercise Map (cross-link)

- Durable-queue production system:
  [`../projects/notification-service/`](../projects/notification-service/)
- Real-time chat end-to-end:
  [`../projects/chatty-rooms/`](../projects/chatty-rooms/)
- Distributed rate limiting on shared state:
  [`../projects/rate-limiter/`](../projects/rate-limiter/)
