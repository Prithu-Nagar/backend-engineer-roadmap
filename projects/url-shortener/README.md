# URL Shortener — Django REST Framework

## 1. Overview

The canonical persistent URL Shortener is a Django 6.1 and Django REST Framework application. It creates six-character short codes, stores URL records, redirects public visitors, tracks successful clicks, supports expiration/deactivation, scopes authenticated API records to their owner, and applies separate creation and redirect throttles.

A small FastAPI implementation is retained as a framework-comparison exercise. It uses an in-memory store and is not the persistent application or the public redirect service. The Django/DRF application is the source of truth for the project MVP.

## 2. Technology stack and prerequisites

- Python 3.12 or newer (the Docker image uses Python 3.12).
- Django 6.1.4 and Django REST Framework 3.18.2.
- SQLite by default; PostgreSQL and Redis are optional integrations.
- FastAPI and HTTPX are included for the comparison implementation and its tests.
- pytest 9.1 and Gunicorn.

## 3. Architecture and project structure

```text
HTTP client
  -> manage.py / wsgi.py
  -> Django settings + URL configuration
  -> DRF ShortURLViewSet (authenticated owner-scoped API)
  -> ShortURLSerializer (validation + collision-safe code creation)
  -> ShortURL model -> configured database

Public GET /<short_code>
  -> active/expiry check -> atomic click counter update -> HTTP redirect
```

Important files:

- `manage.py` — standalone Django management entry point; it bootstraps the `url_shortener` package from this directory.
- `settings.py` — environment-based Django, database, host, and DRF throttle settings.
- `urls.py`, `views.py`, `serializers.py`, `permissions.py` — route registration, API/redirect behaviour, validation/representation, and owner checks.
- `models.py`, `migrations/` — persistent URL model and project-local migration history.
- `wsgi.py` — WSGI entry point that bootstraps the `url_shortener` package; used by Gunicorn in the container.
- `validation.py` — reusable URL scheme/host checks used by the serializer.
- `admin.py`, `apps.py` — Django admin registration for the model and the `URLShortenerConfig` app configuration.
- `fastapi_app.py` — in-memory FastAPI comparison only.
- `docker-compose.yml` — optional container path running the app with PostgreSQL and Redis.
- `tests/` — Django persistence/redirect/throttle tests plus FastAPI comparison tests.
- `requirements.txt` — project dependencies, including the comparison test dependencies.

The project owns its SQLite file and migration history. It does not depend on Task Manager's database, environment, or running process.

## 4. Installation

Run from the repository root:

```bash
cd projects/url-shortener
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead of `source`.

## 5. Configuration

Copy `.env.example` to `.env`, replace the secret placeholder, and export the values in the current shell. Django does not automatically load `.env` files.

```bash
cp .env.example .env
# Edit .env, then export its values:
set -a
. ./.env
set +a
```

| Variable | Required | Default / purpose |
|---|---|---|
| `SECRET_KEY` | Production | Django signing secret; local fallback is development-only. |
| `DEBUG` | No | `false`; enable only for local debugging. |
| `ALLOWED_HOSTS` | Deployment | `localhost,127.0.0.1,testserver`; comma-separated allowed hosts. |
| `DATABASE_URL` | No | Unset uses `projects/url-shortener/db.sqlite3`; PostgreSQL URLs use `postgres://` or `postgresql://`. |
| `REDIS_URL` | No | Unset uses Django's default local-memory cache; when set, configures Django's Redis cache. |
| `URL_CREATE_RATE` | No | `10/hour`; scoped creation limit. |
| `URL_REDIRECT_RATE` | No | `60/minute`; public redirect limit per client IP. |

For PostgreSQL, install `psycopg[binary]` and provision a database before setting `DATABASE_URL`. For Redis, install `redis` and start a compatible Redis server before setting `REDIS_URL`. Both integrations are optional; local SQLite and local-memory cache are the default path. Do not commit real secrets or production credentials.

## 6. Database lifecycle

From `projects/url-shortener` with the virtual environment active:

```bash
python manage.py check
python manage.py migrate
python manage.py showmigrations
```

The default database is `projects/url-shortener/db.sqlite3`. All five existing Django migrations are stored in this project. There is no required seed data. Create a local API user for the demo with:

```bash
python manage.py shell -c "from django.contrib.auth import get_user_model; get_user_model().objects.create_user(username='demo', password='demo-password')"
```

To reset the local demo database, stop the server, delete `db.sqlite3` and any SQLite sidecars, then run `python manage.py migrate` again. This removes all local URL records and users; never run the reset against a shared/production database.

The pytest fixtures migrate an isolated in-memory SQLite database and flush it between tests. They do not read or modify the local demo database.

## 7. Start and stop

```bash
python manage.py runserver 127.0.0.1:8000
```

The Django API and redirect endpoint are available at `http://127.0.0.1:8000`. Stop the development server with `Ctrl+C`. The FastAPI comparison is not started by this command; to run it separately use `uvicorn fastapi_app:app --host 127.0.0.1 --port 8001` from this directory (`uvicorn` is a FastAPI extra, so install it explicitly with `python -m pip install uvicorn`).

## 8. API usage

### Authentication and URL management

The DRF API uses Django's Basic Authentication and requires an authenticated user for URL creation, listing, and retrieval. The following examples use the demo account created above.

Create a short URL:

```bash
curl -i -u demo:demo-password -X POST http://127.0.0.1:8000/api/urls/ \
  -H 'Content-Type: application/json' \
  -d '{"original_url":"https://example.com/articles/backend"}'
```

A successful response is `201 Created` with a `data` object containing `short_code`, absolute `short_url`, `original_url`, timestamps, active/expiry state, click count, and owner ID. The code is generated using a cryptographically secure random choice and a database uniqueness constraint; collisions are retried.

| Method and path | Authentication | Behaviour |
|---|---|---|
| `POST /api/urls/` | Required | Create an owned short URL; throttled by `URL_CREATE_RATE`. |
| `GET /api/urls/` | Required | List the caller's active URLs. |
| `GET /api/urls/<short_code>/` | Required | Retrieve the caller's active URL record. |
| `GET /<short_code>` | Public | Redirect to the destination; throttled by `URL_REDIRECT_RATE`. |
| `GET /health/` | Public | Return `{"status":"ok"}`. |

The create body accepts `original_url` and optional `expires_at` (an ISO-8601 timestamp in the future, no more than ten years ahead). Invalid destinations and invalid expiration values return serializer validation errors. Missing authentication returns the DRF authentication response; unknown codes return `404`; expired or disabled codes return `410 Gone`; rate-limit breaches return `429`. Successful redirects return `302` and atomically increment `click_count`. Only the owner can retrieve a URL through the authenticated API; redirects remain public.

### FastAPI comparison

The separate in-memory comparison exposes `POST /api/urls`, `GET /api/urls`, and `GET /{short_code}` on port `8001`. It has no authentication, persistent database, expiry, analytics, or DRF throttling. Its data is lost when the process stops. Do not confuse this comparison path with the Django/DRF MVP.

## 9. Tests

From `projects/url-shortener`:

```bash
python -m pytest -q tests
```

The suite covers Django URL creation and persistence, invalid destination validation, generated-code collision retry, owner assignment, public redirects, click analytics, expired/disabled/missing codes, API retrieval, creation and redirect throttling, health checks, and FastAPI comparison behaviour. Django tests use a migrated in-memory SQLite database and clear state/cache between tests. The default suite does not require PostgreSQL, Redis, credentials, or external network access.

## 10. Repeatable end-to-end demo

1. Install dependencies and export configuration as described above.
2. Initialize the database with `python manage.py migrate`.
3. Create the demo user with the `createsuperuser`-free shell command in the database section.
4. Start Django with `python manage.py runserver 127.0.0.1:8000`.
5. Submit the authenticated create request above and copy `data.short_code` from the response.
6. Open `http://127.0.0.1:8000/<short_code>` or run `curl -i http://127.0.0.1:8000/<short_code>`. Expect a `302` response with a `Location` header pointing to the destination.
7. Retrieve the record with `curl -u demo:demo-password http://127.0.0.1:8000/api/urls/<short_code>/`; verify that `click_count` increased.
8. Stop the server with `Ctrl+C`. To repeat from a clean state, reset the local SQLite database and recreate the demo user.

## 11. Architectural decisions and trade-offs

- Django/DRF is the persistent source of truth; the FastAPI implementation remains a deliberately small comparison exercise.
- SQLite provides a zero-service local setup. PostgreSQL is supported by configuration but requires a separately provisioned service and optional driver.
- Short codes are generated randomly and protected by a database unique constraint. The serializer retries actual collisions instead of relying on an application-only existence check.
- URL ownership is enforced on authenticated API reads; redirects are public by design. Successful click counts use a database-side increment to avoid a read/modify/write race.
- Django's local-memory cache keeps throttling self-contained for a single process. Redis cache can be selected with `REDIS_URL`; multi-instance rate-limit consistency depends on using a shared cache backend.

## 12. Limitations

- There are no update/delete API endpoints for short URL records; the current DRF ViewSet supports create, list, and retrieve.
- The FastAPI comparison uses process-local memory and is not durable.
- The default local-memory throttle cache is per process and is not a distributed rate limiter. Use a shared Redis cache for multi-worker consistency; that external integration is optional and is not exercised by the default test suite.
- PostgreSQL and Redis are configurable but are not verified by the default offline tests.
- There is no abuse-reporting/takedown workflow, custom alias support, analytics dashboard, or background cleanup of expired rows.
- Local development secrets and SQLite are not production deployment settings; use managed secrets, HTTPS, a production database, and operational monitoring before real deployment.
