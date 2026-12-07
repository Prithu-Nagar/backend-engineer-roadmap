# Backend Engineer Resume Pack

Use only claims supported by the repository. Keep project status and limitations visible; do not add unmeasured throughput, latency, coverage, user, or scale metrics.

## Resume bullets

- **Task Manager and URL Shortener:** Implemented a Flask task API with JWT authentication, owner-scoped CRUD, validation, filtering, sorting, pagination and project-local migrations; built a Django/DRF URL shortener with persistent URL creation, redirects, click analytics and scoped throttling. Independent clean-clone startup/demo acceptance remains pending.
- **Expense Tracker:** Built a standalone FastAPI expense API with SQLAlchemy persistence, Decimal-safe amounts, configured owner-scoped bearer authentication, CRUD, filtering, pagination and SQL aggregation; verified **33 local tests** and the repeatable SQLite worker demo.
- **Chat Application and News Feed:** Implemented authenticated room membership, persistent chat history, WebSocket delivery and reconnect-safe message IDs; built an authenticated follow graph and cursor-paginated feed with deterministic newest-first ordering. Local dependency-complete walkthroughs remain pending; Chat is intentionally single-process.
- **RAG, Rate Limiter and Notification System:** Implemented offline RAG ingestion/retrieval with source attribution, abstention and bounded tools; a token-bucket limiter with an atomic Redis Lua adapter; and a notification worker with retries, backoff and idempotency. Offline tests pass where listed in the release audit; live OpenAI/Redis and a durable notification broker/provider remain unverified or intentionally out of scope. Clean-install startup/demo walkthroughs remain pending.

## 90-second project explanation

“I built a set of backend portfolio MVPs focused on correctness at the API, persistence and workflow boundaries. The News Feed uses authenticated users, follow relationships and posts, then serves a deterministic cursor-paginated feed from SQLite. The Chat MVP combines authenticated room membership, persistent message history and WebSocket delivery; stable client message IDs make reconnect retries idempotent within the single-process design.

I also implemented reusable backend patterns: a token-bucket rate limiter with an atomic Redis adapter, and a notification workflow with retries, idempotency and delivery state. For the RAG prototype, I separated ingestion, retrieval, generation and tool execution, with source validation and abstention when evidence is insufficient.

I kept the scope honest: local MVPs are not distributed production systems, the notification adapters are in-memory, and live Redis/OpenAI integrations need separate environment-backed verification. The Task Manager and URL Shortener have integrated core API paths, while the Expense Tracker exposes a standalone API with a deliberately narrow single-owner token model and an in-process aggregation worker. All eight project test suites pass in the existing local environment, but the portfolio is an MVP collection rather than a production deployment; clean-clone acceptance remains pending.”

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
