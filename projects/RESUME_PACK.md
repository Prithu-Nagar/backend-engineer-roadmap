# Backend Engineer Resume Pack

Use only claims supported by the repository. Keep project status and limitations visible; do not add unmeasured throughput, latency, coverage, user, or scale metrics.

## Resume bullets

### News Feed API — scoped MVP implementation

- Built an authenticated Flask news-feed API with SQLite persistence for users, follow relationships and posts; enforced ownership and follow authorization.
- Implemented cursor-based feed pagination with deterministic newest-first ordering and stable post-ID tie-breaking, plus focused integration tests.

### Chat Application — scoped MVP implementation

- Developed a Flask and WebSocket chat MVP with authenticated room membership, SQLite-persisted message history and room-scoped live message delivery.
- Added reconnect-safe client message identifiers so retries return the original persisted message without duplicating room broadcasts.

### Rate Limiter — core implementation present; middleware verification pending

- Implemented a thread-safe token-bucket limiter with injectable time, per-key quotas, retry metadata and a Flask middleware response contract.
- Added an atomic Redis Lua-backed variant and deterministic adapter tests for shared state, TTL behavior and concurrent decisions; the Flask middleware test was skipped because Flask was unavailable in the local verification environment, and live Redis integration remains unverified.

### Notification System — implementation present; in-memory MVP

- Built a notification API and worker abstraction with provider adapters, bounded exponential retries, delivery status and idempotency-key handling.
- Added deterministic tests for duplicate requests, transient/permanent provider failures and delivery outcomes; the current queue and provider are local in-memory demo adapters.

### RAG / Agent Prototype — offline MVP verified; live provider pending

- Implemented document ingestion, metadata-aware chunking, embedding and retrieval interfaces, grounded answer generation with source allow-list checks, explicit abstention and a bounded tool registry.
- Verified the offline demo and deterministic test suite, including retrieval evaluation (Precision@K, Recall@K and MRR), citation checks and abstention; live OpenAI calls require credentials and were not run.

### Task Manager / URL Shortener / Expense Tracker

The Task Manager has integrated authenticated CRUD, filtering, sorting,
pagination, migration-backed persistence, and API tests. The URL Shortener has
its own Django/DRF settings and entry point, migrations, persistent URL creation,
redirect/expiry handling, analytics, and throttling tests. The Expense Tracker
has a standalone FastAPI CRUD/reporting API, project-owned SQLAlchemy schema,
single-configured-owner bearer-token boundary, isolated API/persistence tests,
and a repeatable SQLite worker demo. Its clean dependency installation remains
unverified, so the portfolio acceptance status is still pending.

## 90-second project explanation

“I built a set of backend portfolio MVPs focused on correctness at the API, persistence and workflow boundaries. The News Feed uses authenticated users, follow relationships and posts, then serves a deterministic cursor-paginated feed from SQLite. The Chat MVP combines authenticated room membership, persistent message history and WebSocket delivery; stable client message IDs make reconnect retries idempotent within the single-process design.

I also implemented reusable backend patterns: a token-bucket rate limiter with an atomic Redis adapter, and a notification workflow with retries, idempotency and delivery state. For the RAG prototype, I separated ingestion, retrieval, generation and tool execution, with source validation and abstention when evidence is insufficient.

I kept the scope honest: local MVPs are not distributed production systems, the notification adapters are in-memory, and live Redis/OpenAI integrations need separate environment-backed verification. The Task Manager and URL Shortener have integrated core API paths, while the Expense Tracker exposes a standalone API with a deliberately narrow single-owner token model and an in-process aggregation worker. Its clean-install acceptance remains pending.”

## Technical deep-dive prompts

| Project | Explain this trade-off |
|---|---|
| News Feed | Why use `(created_at, id)` cursor ordering instead of OFFSET pagination? Explain tie-breaking and why it is not a snapshot across requests. |
| Chat Application | Why persist before broadcasting? Explain retry idempotency and why a process-local WebSocket registry does not scale across workers. |
| Rate Limiter | Explain token refill math, atomic Redis Lua execution, TTL choice, and fail-open versus fail-closed behavior. |
| Notification System | Explain at-least-once delivery, idempotency keys, retry classification and why in-memory queues lose work on restart. |
| RAG / Agent | Explain chunk metadata, retrieval evaluation, source allow-listing, abstention and why deterministic hashing is not semantic embedding. |
| Task Manager | Explain transaction boundaries, ownership checks, migrations, integrated CRUD, filtering and pagination, plus independent setup acceptance still to verify. |
| URL Shortener | Explain collision handling, Django/DRF ownership, migrations, redirect/expiry behavior, throttling, and why FastAPI remains a separate in-memory comparison. |
| Expense Tracker | Explain Decimal money handling, transaction ownership, bearer-token owner scoping, API validation, aggregation, and the limits of the in-process worker. |

## Evidence links

- [Portfolio status and audit](PORTFOLIO_RELEASE.md)
- [All project entry points](README.md)
- [News Feed README](news-feed/README.md)
- [Chat Application README](chat-application/README.md)
- [Rate Limiter README](rate-limiter/README.md)
- [Notification System README](notification-service/README.md)
- [RAG / Agent README](rag-agent-prototype/README.md)
