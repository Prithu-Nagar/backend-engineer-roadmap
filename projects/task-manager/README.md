# Task Manager REST API

## 1. Overview

The Task Manager is an authenticated Flask REST API for managing personal tasks. Its implemented MVP includes account registration and login, signed JWT bearer tokens, role-aware authorization, owner-scoped task CRUD, request validation, filtering, search, sorting, page-based pagination, standardized errors, and health endpoints.

The application uses the repository's shared `backend` application modules. Its independent runner, database file, Alembic migration history, dependency list, tests, and configuration are kept in this project directory. It does not use the Expense Tracker database or migrations.

## 2. Technology stack and prerequisites

- Python 3.12 or newer (the Docker image uses Python 3.12).
- Flask 3.1, Flask-SQLAlchemy 3.1, Flask-Migrate 4.1, SQLAlchemy 2.0, and PyJWT 2.15.
- SQLite by default; PostgreSQL is optional.
- pytest 9.1 for tests; Gunicorn for the container/server deployment command.

No Redis, message broker, or external authentication provider is required.

## 3. Architecture and project structure

The request path is:

```text
HTTP client
  -> projects/task-manager/manage.py (independent runner)
  -> backend.app.create_app (Flask application factory)
  -> auth_routes / flask_routing / monitoring_health_checks
  -> backend.models + backend.extensions
  -> project-local database
```

Important files:

- `manage.py` — project-specific application factory wrapper, configuration selection, and Flask CLI entry point. It adds the repository root to the import path so the shared `backend` package can be reused from this project directory.
- `migrations/` — Task Manager-only Alembic migration history; the initial migration creates `users` and `tasks` only.
- `instance/` — default location for the local SQLite database (created at runtime; database files are ignored by Git).
- `tests/` — Task Manager tests, including API integration, authentication, validation, pagination, and isolated migration checks.
- `authorization.py`, `jwt_authentication.py`, `schemas.py`, `validation.py`, `pagination.py`, and the other day-labelled modules — focused learning/reference exercises; only the modules wired through the shared Flask app participate in the live API.
- `requirements.txt` — dependencies required by this project and its test suite.
- `Dockerfile` — container build: installs the project dependencies, copies the shared `backend/` modules, runs `flask --app manage:app db upgrade`, and starts Gunicorn on port 5000.
- `../..` `backend/` — shared Flask application modules and SQLAlchemy models used by the runner. `backend/` is not another Phase 2 project.

The app factory retains its repository-level migration default for other backend exercises. This project's runner explicitly selects `projects/task-manager/migrations` and a project-local SQLite database, avoiding shared Expense Tracker schema/data.

## 4. Installation

Run the following from the repository root:

```bash
cd projects/task-manager
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead of the `source` command.

The dependency file is project-specific. The runner imports the shared `backend` application modules from the repository checkout; no other project's virtual environment or setup is needed.

## 5. Configuration

Copy `.env.example` to `.env`, replace both secret placeholders with independently generated random values, and export the variables before running the app. The application does not automatically parse `.env` files.

```bash
cp .env.example .env
# Edit .env, then export its values in this shell:
set -a
. ./.env
set +a
```

| Variable | Required | Default / purpose |
|---|---|---|
| `APP_ENV` | No | `development`; set to `production` to enable production validation. |
| `APP_DEBUG` | No | `true` in development, otherwise `false`; keep false outside local debugging. |
| `SECRET_KEY` | Production | Flask signing secret; development fallback is intentionally unsafe. |
| `JWT_SECRET` | Production | JWT signing secret; defaults to `SECRET_KEY`; use a separate random value of at least 32 characters in production. |
| `JWT_ACCESS_TOKEN_TTL_SECONDS` | No | `1800`; positive JWT lifetime in seconds. |
| `PASSWORD_MIN_LENGTH` | No | `8`; minimum registration password length. |
| `DATABASE_URL` | No | Unset uses `instance/task_manager.sqlite3`; set a PostgreSQL URL to use PostgreSQL. |
| `PORT` | No | `5000`; used by the direct `manage.py` run command. |

For PostgreSQL, install `psycopg[binary]` in the environment and set `DATABASE_URL`, for example `postgresql://user:password@localhost:5432/task_manager`. Keep credentials out of source control. Production mode requires a database URL, a non-default Flask secret, a JWT secret of at least 32 characters, and a positive token lifetime.

## 6. Database lifecycle

With the virtual environment active and the current directory still `projects/task-manager`:

```bash
flask --app manage:app db upgrade
flask --app manage:app db current
```

The default database is `projects/task-manager/instance/task_manager.sqlite3`. Migrations create only `users` and `tasks`; they do not create Expense Tracker tables. There is no mandatory seed data.

To reset a local demo database, stop the server, delete `instance/task_manager.sqlite3` (and any SQLite `-wal`/`-shm` sidecars), then rerun `flask --app manage:app db upgrade`. Do not use this reset procedure against a shared or production database.

Tests use isolated in-memory SQLite databases and a project-specific migration directory; they do not mutate the local demo database.

## 7. Start and stop

From `projects/task-manager` with the environment activated and configuration exported:

```bash
flask --app manage:app run --host 127.0.0.1 --port 5000
```

The API listens at `http://127.0.0.1:5000`. Stop it with `Ctrl+C`. The direct alternative is `python manage.py` (uses `PORT`, default `5000`).

## 8. API usage

### Authentication

Register a regular account:

```bash
curl -i -X POST http://127.0.0.1:5000/api/auth/register \
  -H 'Content-Type: application/json' \
  -d '{"username":"alice","email":"alice@example.com","password":"correct-horse"}'
```

Log in with the username or email:

```bash
curl -s -X POST http://127.0.0.1:5000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"alice","password":"correct-horse"}'
```

The response contains `access_token`, `token_type` (`Bearer`), and `expires_in`. Send the token as `Authorization: Bearer <access_token>` on protected task endpoints. `GET /api/auth/me` returns the authenticated profile.

### Tasks

| Method and path | Purpose |
|---|---|
| `GET /api/tasks/` | List tasks visible to the caller. |
| `POST /api/tasks/` | Create a task owned by the caller. |
| `GET /api/tasks/<id>` | Retrieve one visible task. |
| `PATCH /api/tasks/<id>` | Partially update a visible task. |
| `DELETE /api/tasks/<id>` | Delete a visible task; returns `204`. |
| `GET /api/tasks/search` | Search task titles via the `query` parameter (at most 200 characters); regular users see their own titles, administrators see all. |
| `GET /api/paginated-tasks` | Demo pagination endpoint returning sample tasks. |

Example create request:

```bash
curl -i -X POST http://127.0.0.1:5000/api/tasks/ \
  -H 'Authorization: Bearer YOUR_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"title":"Prepare release","description":"Write release notes","status":"pending","priority":"high"}'
```

Writable fields are `title` (required on create, non-empty, maximum 200 characters), `description` (string or null), `status` (`pending`, `in_progress`, `completed`), and `priority` (`low`, `medium`, `high`). Unknown fields are rejected. List query parameters are `status`, `priority`, `search`, `page`, `per_page` (1–100), `sort_by` (`id`, `title`, `status`, `priority`, `created_at`, `updated_at`), and `sort_order` (`asc`, `desc`). The response includes pagination metadata.

Regular users see and modify only their own tasks. A request for another user's task returns `404`; administrators can list and retrieve tasks across owners. Public registration always creates a regular user; it cannot grant administrator privileges.

Errors use `{"error":{"code":"...","message":"..."}}`. Missing/invalid authentication returns `401`; invalid JSON or fields return `400`/`422`; duplicate account registration returns `409`; missing or non-owned tasks return `404`.

Health endpoints: `GET /health/live` reports process liveness; `GET /health/ready` reports application readiness; `GET /health/database` performs a database connectivity query.

## 9. Tests

From `projects/task-manager`:

```bash
python -m pytest -q tests
```

The suite covers the integrated Flask API, authentication and ownership, CRUD, validation, filtering/sorting/pagination, error handling, database constraints, and Task Manager-only migrations. Tests use in-memory SQLite fixtures and do not require a running server, Redis, PostgreSQL, or network access. The optional PostgreSQL path is not exercised by the default test suite.

## 10. Repeatable end-to-end demo

1. Install dependencies and export configuration as described above.
2. Initialize the local database with `flask --app manage:app db upgrade`.
3. Start the server with `flask --app manage:app run --host 127.0.0.1 --port 5000`.
4. Register `alice` using the registration request above, then log in and copy the returned token.
5. Create a task using the create request above. Record the id of the returned `task` object.
6. List tasks with `GET /api/tasks/?status=pending&page=1&per_page=10` and the bearer token; the created task should appear with pagination metadata.
7. Retrieve it with `GET /api/tasks/<id>`, update its status with `PATCH` and `{"status":"completed"}`, then delete it with `DELETE`. Confirm the final response is `204` and a subsequent retrieve returns `404`.
8. Stop the server with `Ctrl+C`. For a clean repeat, reset only the local demo database using the instructions in the database section.

## 11. Architectural decisions and trade-offs

- Flask application factory and blueprints keep routing, authentication, and health endpoints separated while reusing the repository's shared backend modules.
- SQLAlchemy persists users/tasks; Alembic migrations are project-local so Task Manager setup does not create or depend on Expense Tracker schema.
- Passwords are stored as Werkzeug PBKDF2-SHA256 hashes. JWTs are signed, short-lived bearer tokens; the authenticated user is reloaded from the database on protected requests.
- Task queries are owner-scoped in the database. Page-based pagination and bounded page sizes are simple to understand and suitable for this MVP; cursor pagination is not implemented.
- SQLite is the zero-service local default. PostgreSQL is configurable but requires the optional driver and a separately provisioned database.

## 12. Limitations

- This is a single Flask application process; no distributed task processing or multi-instance coordination is implemented.
- Administrator creation is an operational/database task; public registration cannot create admins.
- Refresh-token rotation, password reset, email verification, and account lockout are not implemented.
- PostgreSQL operation is configurable but not verified by the default offline test suite.
- The default local SQLite database and development secrets are for demonstration only. Use managed secrets, HTTPS, production database controls, and deployment-specific hardening before any real deployment.
