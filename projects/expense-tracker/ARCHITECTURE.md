# Expense Tracker Architecture

## Runtime shape

The project is a standalone FastAPI application backed by SQLAlchemy. SQLite is the default local database; PostgreSQL is supported through `DATABASE_URL` and a compatible DBAPI driver.

```text
HTTP client
  |
  | Bearer token
  v
FastAPI authentication + request validation
  |
  | configured owner ID (never from request JSON)
  v
Route / reporting service
  |
  | request-scoped SQLAlchemy Session
  v
CRUD + SQL aggregation
  |
  v
Project-owned relational schema
```

## Persistence and ownership

`crud.py` owns the `User`, `Category`, `Budget`, and `Expense` SQLAlchemy models. The Expense Tracker creates its own `users` table; it does not reference the Task Manager database or import Task Manager models.

The configured bearer token maps to one configured owner (`EXPENSE_TRACKER_OWNER_ID`). All expense reads and writes are filtered by that owner. This is an intentionally small local/portfolio authentication boundary, not a full user-registration or identity provider.

CRUD functions call `flush()` but do not commit or close the caller's session. The API session dependency commits after a successful request and rolls back on an exception. The test suite creates isolated temporary databases.

## Database lifecycle

`python manage.py init-db` creates missing tables from SQLAlchemy metadata and ensures the configured owner row exists. This is a repeatable initial bootstrap, not a versioned Alembic migration history. `schema.sql` provides PostgreSQL-oriented reference DDL.

The default SQLite file lives under `projects/expense-tracker/instance/`, not the repository root or another project's instance directory.

## Reporting and background work

`reporting.py` performs owner-scoped totals and category aggregates with SQL `SUM`/`COUNT`. `background_aggregation.py` performs category aggregation for a date range.

`async_processing.py` provides an `asyncio.Queue` worker and calls blocking SQLAlchemy work through `asyncio.to_thread()`. Jobs and results exist only in process memory. This demonstrates local producer/consumer coordination; it is not a durable queue or a distributed worker service.

## Monetary correctness

The canonical persisted model uses `Decimal` and `NUMERIC(12, 2)`. API values are accepted as decimal strings and serialized with two fractional digits. The separate caching/LLD exercises that use `float` are not wired into the API's monetary path.

## Supporting roadmap modules

- `caching_layer.py` and `redis_caching.py`: cache-aside exercises, not used by the API. Redis serialization currently uses floating-point amounts and must be redesigned before being used for financial values.
- `reliability.py`, `observability.py`, and `failure_simulation.py`: framework-independent exercises; not wired as automatic API middleware or a real circuit breaker.
- `architecture_refactor.py` and `lld_design.py`: independent design-pattern examples, not the canonical persistence model.
- Budget/category CRUD and budget reporting helpers remain persistence-level exercises; there are no public budget/category management endpoints.

## Trade-offs and limitations

- A single configured bearer token/owner keeps the MVP independently runnable but is not multi-user authentication.
- SQLite minimizes local setup; production PostgreSQL requires separately provisioned infrastructure and a driver.
- `create_all` is sufficient for fresh local initialization but does not replace versioned migrations for evolving production schemas.
- The in-process worker is lost on process exit and has no retry/durable broker semantics.
- Docker provides a repeatable local container path; it does not establish production readiness or multi-instance safety.
