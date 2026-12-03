# Expense Tracker MVP Contract

## Implemented scope

The Expense Tracker is a standalone FastAPI application with a project-owned SQLAlchemy schema. Its HTTP MVP supports:

- Create, list, retrieve, partially update, and delete expenses.
- Category filtering, inclusive date-range filtering, deterministic ordering, and limit/offset pagination.
- Category totals and expense counts for a date range.
- Positive `Decimal` amounts with at most two fractional digits and `NUMERIC(12, 2)` persistence.
- ISO date handling and owner-scoped data access.
- Bearer-token authentication mapped to one configured owner.
- Request-scoped transaction commit/rollback.
- Isolated tests and a repeatable SQLite setup/demo.

The API does not expose category-management or budget endpoints. Those persistence helpers remain roadmap exercises.

## API routes

Base path: `/api/v1/expenses`. All routes require `Authorization: Bearer <EXPENSE_TRACKER_API_TOKEN>`.

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/v1/expenses` | Create an expense |
| GET | `/api/v1/expenses` | List/filter/paginate |
| GET | `/api/v1/expenses/{expense_id}` | Retrieve an expense |
| PATCH | `/api/v1/expenses/{expense_id}` | Update supported fields |
| DELETE | `/api/v1/expenses/{expense_id}` | Delete an expense |
| GET | `/api/v1/expenses/summary` | Date-range totals by category |

## Data rules

- `amount` is a positive decimal string, at most two fractional digits, and fits `NUMERIC(12, 2)`.
- `category` is trimmed, non-empty, and at most 50 characters.
- `description` is optional and at most 255 characters.
- `expense_date` is an ISO `YYYY-MM-DD` calendar date.
- Date range bounds are inclusive; reversed ranges are rejected.
- Results are ordered by `expense_date DESC, id DESC`.
- The owner is resolved from server configuration and is never accepted from request data.
- API amount values are returned as strings with exactly two fractional digits.

## Persistence and transaction rules

The project owns its `users`, `expense_categories`, `expenses`, and `expense_budgets` tables. `manage.py init-db` creates missing tables and seeds the configured owner. This is a fresh-schema bootstrap, not a versioned migration system.

CRUD helpers flush but never commit or close the caller-owned session. The API session boundary commits on success and rolls back on failure. Tests use temporary/in-memory SQLite databases.

## Authentication boundary

A configured bearer token maps to one configured owner. This provides a repeatable owner-scoped local API but is not a registration/login flow, password store, token issuance/rotation system, or full multi-tenant identity service. The default development token must not be used outside local development.

## Error semantics

- `400`: invalid body/query values, malformed dates, reversed ranges, or empty PATCH.
- `401`: missing or invalid bearer token.
- `404`: record not found for the configured owner.
- `409`: database integrity conflict.
- `500`: unexpected database failure without internal exception details.

## Explicit limitations

- No public category or budget management endpoints.
- No versioned Alembic migrations.
- The aggregation worker is in-process and non-durable.
- Redis caching, retry/observability examples, failure simulation, and LLD examples are separate learning artifacts, not API runtime integrations.
- PostgreSQL requires separately provisioned infrastructure and a compatible driver.
