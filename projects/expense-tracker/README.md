# Expense Tracker

A standalone, single-configured-owner expense-tracking API built with FastAPI and SQLAlchemy. It records expenses in a relational database, supports owner-scoped CRUD and filtering, and provides category/date-range summaries. A local SQLite setup is the default; PostgreSQL can be configured independently.

**MVP status:** Core API, persistence, CRUD, validation, reporting, isolated tests, and a repeatable local demo are implemented. Authentication uses one configured bearer token mapped to one configured owner; this is a small portfolio MVP, not a user-registration or multi-tenant identity service.

## 1. Scope and functionality

Implemented API workflows:

- Create, list, retrieve, partially update, and delete expenses.
- Filter lists by category and inclusive date range.
- Stable ordering (`expense_date DESC, id DESC`) and limit/offset pagination.
- Owner-scoped access derived from a configured bearer token; `owner_id` is never accepted from request bodies.
- Category totals and expense counts for an inclusive date range.
- Decimal monetary persistence and string serialization with two fractional digits.
- Database constraints, caller-owned transaction boundaries, rollback on failure, and a local aggregation worker.
- Project-owned `users`, `expense_categories`, `expenses`, and `expense_budgets` tables.

The API does not expose category-management or budget endpoints. Existing category/budget CRUD and budget-progress helpers remain persistence-layer learning increments; they are not advertised as public API functionality.

### Scope deviation from the original Phase 2 blueprint

The original Phase 2 blueprint listed transaction CRUD, **category CRUD, and budgets** among the Expense Tracker requirements. The final MVP was intentionally scoped down: the public HTTP API exposes only expense CRUD and reporting. Category/budget management is **not exposed through the API** even though the underlying persistence exists. This is a deliberate, documented scope deviation — the original blueprint requirements are **not** marked as fully implemented, and this is recorded here rather than silently claimed as complete.

| Layer | Category | Budget |
|---|---|---|
| **Implemented and exposed via the public API** | Filtering expenses by `category` and category totals in `/summary` | Monthly budget-progress figures are **not** exposed through the API |
| **Implemented internally, not exposed** | `expense_categories` model + persistence helpers in `crud.py` (`create/get/update/delete_category`) | `expense_budgets` model + persistence helpers in `crud.py` (`create/get/list/update/delete_budget`) and `monthly_budget_progress` in `reporting.py` |
| **Not implemented** | Category-management endpoints | Budget-management endpoints and a public budget-progress endpoint |

The internal helpers are covered by `tests/test_crud.py` and `tests/test_reporting.py`. They exist as persistence-layer learning increments and are not advertised as public API functionality.

## 2. Technology stack and prerequisites

- Python 3.11 or newer.
- FastAPI and Uvicorn.
- SQLAlchemy 2.x.
- Pydantic 2.x.
- SQLite (default) or a separately configured PostgreSQL database.
- pytest and HTTPX for tests.

Docker is optional. No Redis, Task Manager service, Task Manager database, or external queue is required for the core API or tests.

## 3. Architecture and project structure

```text
expense-tracker/
├── api.py                       # FastAPI app factory, auth, routes, error mapping
├── manage.py                    # database initialization and server commands
├── crud.py                      # project-owned models and transaction-neutral CRUD
├── reporting.py                 # date-range summaries and budget progress helpers
├── background_aggregation.py    # SQL category aggregation
├── async_processing.py         # local in-process aggregation worker
├── demo.py                      # repeatable SQLite + worker demonstration
├── schema.sql                   # PostgreSQL reference schema
├── alembic.ini                  # migration configuration
├── alembic/
│   └── versions/58b80c4a2068_initial_schema.py  # initial schema migration
├── tests/
│   ├── test_api.py              # HTTP acceptance and validation tests
│   ├── test_crud.py             # persistence, ownership, and transaction tests
│   ├── test_reporting.py        # aggregation and budget-helper tests
│   └── test_async_processing.py # worker lifecycle and failure tests
└── requirements.txt
```

Request flow: bearer-token validation resolves the configured owner; the route validates input; SQLAlchemy CRUD/reporting operates within a request-scoped session; the dependency commits on success and rolls back on exceptions. CRUD helpers flush but do not commit or close caller-owned sessions.

## 4. Installation

Run commands from this directory (`projects/expense-tracker`), not from another project's directory.

```bash
cd projects/expense-tracker
python -m venv .venv
```

Activate the environment:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install this project's dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The project has its own dependency manifest. It does not require the root repository environment or another project's requirements file.

## 5. Configuration

The application reads these environment variables. `.env.example` is a safe template; the application does not automatically load dotenv files, so export the values in your shell or inject them through your process/container configuration.

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `DATABASE_URL` | No | Project-local SQLite file under `instance/` | SQLAlchemy database URL |
| `EXPENSE_TRACKER_API_TOKEN` | Set a private value outside local development | `local-development-token` | Bearer token required by API routes |
| `EXPENSE_TRACKER_OWNER_ID` | No | `1` | Project-owned user record associated with the token |
| `EXPENSE_TRACKER_OWNER_NAME` | No | `local-owner` | Username seeded for the configured owner |
| `HOST` | No | `127.0.0.1` | Development server bind host |
| `PORT` | No | `8000` | Development server port |

For local development, the default token is intentionally predictable and must not be used outside a local machine. Set a strong random token before exposing the service. Never commit a real token.

Example (macOS/Linux):

```bash
export EXPENSE_TRACKER_API_TOKEN='replace-with-a-long-random-secret'
export EXPENSE_TRACKER_OWNER_ID=1
export EXPENSE_TRACKER_OWNER_NAME='local-owner'
# Optional PostgreSQL example:
# export DATABASE_URL='postgresql+psycopg://expense_user:password@localhost:5432/expense_tracker'
```

For a local-only run using the built-in development default, set the matching shell variable before using the curl examples:

```bash
export EXPENSE_TRACKER_API_TOKEN='local-development-token'
```

Example (Windows PowerShell):

```powershell
$env:EXPENSE_TRACKER_API_TOKEN = "replace-with-a-long-random-secret"
$env:EXPENSE_TRACKER_OWNER_ID = "1"
$env:EXPENSE_TRACKER_OWNER_NAME = "local-owner"
```

The configured token represents one owner. To use another local identity, configure a different owner ID/name and token for that deployment. This is not a general-purpose user login or token-issuance system.

## 6. Database lifecycle

The default database is created at `instance/expense_tracker.sqlite3` inside this project directory. The directory is created automatically when the SQLite engine is initialized.

Initialize tables and the configured owner:

```bash
python manage.py init-db
```

Runs Alembic migrations (`alembic upgrade head`) against the configured database, then seeds the configured owner if missing. It is idempotent and safe to rerun. `schema.sql` is the PostgreSQL reference DDL; it is not automatically executed by the SQLite bootstrap.

To use PostgreSQL, install the driver, set `DATABASE_URL`, create the database/user with appropriate permissions, and run `python manage.py init-db`:

```bash
python -m pip install "psycopg[binary]"
export DATABASE_URL='postgresql+psycopg://expense_user:password@localhost:5432/expense_tracker'
python manage.py init-db
```

To reset local data, stop the server and delete `instance/expense_tracker.sqlite3`, then rerun `python manage.py init-db`. Do not delete a database containing data you need. Tests use isolated temporary SQLite databases and never use the developer's default database.

## 7. Start the API

After initialization:

```bash
python manage.py serve
```

The API listens on `http://127.0.0.1:8000`. Stop it with `Ctrl+C`.

Interactive API documentation is available at `http://127.0.0.1:8000/docs`; health check: `GET /health`.

Equivalent server command:

```bash
uvicorn api:app --host 127.0.0.1 --port 8000
```

The application initializes the schema on startup as a convenience; running `init-db` explicitly makes the setup step visible and repeatable.

## 8. API usage

All `/api/v1` endpoints require:

```http
Authorization: Bearer <EXPENSE_TRACKER_API_TOKEN>
```

The owner is derived from server configuration. Do not send `owner_id`.

### Create an expense

```bash
curl -X POST http://127.0.0.1:8000/api/v1/expenses \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"amount":"125.50","category":"Food","description":"Lunch","expense_date":"2025-01-15"}'
```

Returns `201 Created`, including the generated ID, amount as a two-decimal string, category, description, date, and audit timestamps.

### List, filter, and paginate

```bash
curl "http://127.0.0.1:8000/api/v1/expenses?category=Food&start_date=2025-01-01&end_date=2025-01-31&limit=20&offset=0" \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN"
```

Returns `200 OK` with `items`, `limit`, and `offset`. Date bounds are inclusive; results are ordered newest date/ID first.

### Retrieve, update, and delete

```bash
curl http://127.0.0.1:8000/api/v1/expenses/1 \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN"

curl -X PATCH http://127.0.0.1:8000/api/v1/expenses/1 \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"amount":"130.25","description":null}'

curl -X DELETE http://127.0.0.1:8000/api/v1/expenses/1 \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN"
```

Delete returns `204 No Content`. A missing or non-visible expense returns `404`.

### Summary report

```bash
curl "http://127.0.0.1:8000/api/v1/expenses/summary?start_date=2025-01-01&end_date=2025-01-31" \
  -H "Authorization: Bearer $EXPENSE_TRACKER_API_TOKEN"
```

Returns a decimal-string total, expense count, and stable category totals. An optional `category` query parameter narrows the summary to one category.

### Validation and error semantics

- `400`: invalid body/query values, malformed dates, reversed date range, or empty PATCH.
- `401`: missing or invalid bearer token.
- `404`: expense does not exist for the configured owner.
- `409`: database uniqueness/integrity conflict.
- `500`: database failure without leaking internal exception details.

Amounts must be positive decimal strings with at most two fractional digits and fit `NUMERIC(12, 2)`. Categories are trimmed and limited to 50 characters; descriptions are limited to 255 characters. Dates use ISO `YYYY-MM-DD`.

## 9. Tests

Install the project's requirements, then run from this directory:

```bash
python -m pytest tests -q
```

The suite covers HTTP authentication, create/list/retrieve/update/delete, summary reporting, invalid values, persistence CRUD, owner isolation, constraints, transaction rollback, date boundaries, and asynchronous worker success/failure/shutdown.

All tests use isolated in-memory or temporary SQLite databases. No PostgreSQL, Redis, external API, or network service is required for the offline suite.

## 10. Repeatable end-to-end demonstration

1. Initialize the local database:

   ```bash
   python manage.py init-db
   ```

2. Set a local API token in the current shell (or retain the documented local-development default).
3. Start the API in one terminal:

   ```bash
   python manage.py serve
   ```

4. In a second terminal, create an expense using the POST example above.
5. List expenses and verify the created record appears with amount `"125.50"`.
6. Request the summary endpoint for a date range containing the expense and verify the category total.
7. PATCH the record, retrieve it, then DELETE it and verify a subsequent GET returns `404`.
8. Repeat the flow with the same database to verify persistence. To reset, stop the server, delete the project-local SQLite database, and run `init-db` again.

A separate offline worker demonstration is available:

```bash
python demo.py
```

It seeds one sample expense only when the demo owner has no expenses, then runs the actual in-process SQL aggregation worker and prints category totals. When `DATABASE_URL` is set it uses that database; otherwise it uses `expense-tracker.db` in this project directory.

## 11. Architecture decisions and trade-offs

- SQLAlchemy 2.x models and CRUD functions form the persistence boundary. Callers own transaction commit/rollback; CRUD helpers only flush.
- SQLite provides a zero-service local path. PostgreSQL can be configured with a separate URL and driver.
- Monetary values use `Decimal` and `NUMERIC(12, 2)`; API amounts are serialized as strings to avoid binary-float ambiguity.
- A configured bearer token maps to one configured owner. This keeps owner scoping testable without pretending that a complete registration, password, or token-issuance subsystem exists.
- Reporting uses SQL aggregation over persisted rows. The async worker moves blocking aggregation to a thread but remains in-process and memory-backed.
- `schema.sql` documents PostgreSQL DDL; the app's startup path creates missing tables with SQLAlchemy `create_all` on a fresh SQLite file, while `python manage.py init-db`/`migrate` run the versioned Alembic migrations for schema evolution.

## 12. Limitations and future improvements

- Authentication is a single configured bearer token/owner mapping, not multi-user registration, password management, token rotation, or role-based access control.
- The HTTP startup path uses `create_all` for schema creation; versioned schema evolution goes through the Alembic migrations run by `python manage.py init-db`/`migrate`.
- The async queue is in-memory and loses pending jobs on process exit; it is not a durable broker or distributed worker.
- Redis caching, cache-aside examples, reliability examples, observability helpers, and LLD pattern modules are separate learning artifacts. The Redis and float-based examples are not on the canonical monetary request path and must not be used for persisted money without Decimal-safe conversion and invalidation design.
- Category/budget persistence helpers exist, but category/budget management is not exposed through the HTTP API.
- Docker is an optional local container path, not evidence of production deployment or orchestration.

## Docker

From the repository root:

```bash
docker compose -f projects/expense-tracker/docker-compose.yml up --build
```

The Compose service runs the API and persists SQLite data in a named volume. The container listens on port `8000`; set `EXPENSE_TRACKER_API_TOKEN` in the environment before using the API. Stop it with:

```bash
docker compose -f projects/expense-tracker/docker-compose.yml down
```

Docker commands must be run with Docker Engine/Compose installed and available.
