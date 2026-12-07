# Backend Engineer Resume Pack

Use only claims supported by the repository. Keep project status and limitations visible; do not add unmeasured throughput, latency, coverage, user, or scale metrics.

## Resume bullets

- **Task Manager and URL Shortener:** Implemented a Flask task API with JWT authentication, owner-scoped CRUD, validation, filtering, sorting, pagination and project-local migrations; built a Django/DRF URL shortener with persistent URL creation, redirects, click analytics and scoped throttling. Verified end-to-end against live PostgreSQL (migrations + API) and live Redis cache backend; **236 total project tests pass in the local environment**, all eight suites pass from clean installs on Python 3.12 and 3.14 in hosted CI (**18/18 checks green on `fcc2339`**).
- **Expense Tracker:** Built a standalone FastAPI expense API with SQLAlchemy persistence, Decimal-safe amounts, configured owner-scoped bearer authentication, CRUD, filtering, pagination and SQL aggregation; verified **27 local tests**, the repeatable SQLite worker demo, and Alembic migrations (`58b80c4a2068`) plus create/list/summary against live PostgreSQL.
- **Chat Application and News Feed:** Implemented authenticated room membership, persistent chat history, WebSocket delivery and reconnect-safe message IDs (**9/9 tests**); built an authenticated follow graph and cursor-paginated feed with deterministic newest-first ordering (**11/11 tests**). Chat is intentionally single-process.
- **RAG, Rate Limiter and Notification System:** Implemented offline RAG ingestion/retrieval with source attribution, abstention and bounded tools (**33/33 tests**, offline demo runs with no network); a token-bucket limiter with an atomic Redis Lua adapter (**29/29 tests**, verified against live Redis: burst, refill, 20-thread atomic concurrency, cross-process visibility); and a notification worker with retries, backoff and idempotency (**17/17 tests**). Live OpenAI answers remain a documented opt-in; the durable notification broker/provider is intentionally out of scope.

## 90-second project explanation

“I built a set of backend portfolio MVPs focused on correctness at the API, persistence and workflow boundaries. The News Feed uses authenticated users, follow relationships and posts, then serves a deterministic cursor-paginated feed from SQLite. The Chat MVP combines authenticated room membership, persistent message history and WebSocket delivery; stable client message IDs make reconnect retries idempotent within the single-process design.

I also implemented reusable backend patterns: a token-bucket rate limiter with an atomic Redis adapter, and a notification workflow with retries, idempotency and delivery state. For the RAG prototype, I separated ingestion, retrieval, generation and tool execution, with source validation and abstention when evidence is insufficient.

I kept the scope honest: local MVPs are not distributed production systems, the notification adapters are in-memory, and live OpenAI answers remain opt-in behind an API key. I did verify the external integrations that matter: the Rate Limiter and URL Shortener run against live Redis, and the Task Manager and Expense Tracker run against live PostgreSQL with their migration chains. The Task Manager and URL Shortener have integrated core API paths, while the Expense Tracker exposes a standalone API with a deliberately narrow single-owner token model and an in-process aggregation worker. All eight project suites — 236 tests locally — pass, and the same suites pass from clean installs on Python 3.12 and 3.14 in hosted CI; the portfolio is an MVP collection rather than a production deployment.”

## Technical deep-dive prompts

| Project | Explain this trade-off |
|---|---|
| News Feed | Why use `(created_at, id)` cursor ordering instead of OFFSET pagination? Explain tie-breaking and why it is not a snapshot across requests. |
| Chat Application | Why persist before broadcasting? Explain retry idempotency and why a process-local WebSocket registry does not scale across workers. |
| Rate Limiter | Explain token refill math, atomic Redis Lua execution, TTL choice, and fail-open versus fail-closed behavior. |
| Notification System | Explain at-least-once delivery, idempotency keys, retry classification and why in-memory queues lose work on restart. |
| RAG / Agent | Explain chunk metadata, retrieval evaluation, source allow-listing, abstention and why deterministic hashing is not semantic embedding. |
| Task Manager | Explain transaction boundaries, ownership checks, migrations, integrated CRUD, filtering and pagination, and the live-PostgreSQL verification path (migration chain + API + ownership). |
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
