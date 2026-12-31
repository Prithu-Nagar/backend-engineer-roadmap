# Authentication API

## 1. Overview and MVP scope

A FastAPI backend for user registration, login, and token lifecycle management:
short-lived JWT access tokens, server-stored refresh tokens with rotation, refresh
revocation, and a minimal admin RBAC endpoint for changing user roles. The runnable
path uses an independently-configured SQLite database (a single file or in-memory)
and PyJWT with HS256; it does not call any external identity provider. Passwords
are never stored in plaintext: they are hashed with PBKDF2-HMAC-SHA256 and a random
per-user salt. Refresh secrets are stored only as SHA-256 fingerprints, so the
database does not hold a usable refresh token.

## 2. Technology stack and prerequisites

- Python 3.11+ (`datetime.UTC` is used by the service).
- FastAPI 0.141.1 and Uvicorn 0.48.0 for the HTTP API.
- SQLAlchemy 2.0.54 (ORM) and Pydantic 2.13.5 for models and validation.
- PyJWT 2.15.0 for access and refresh token signing/verification.
- pytest 9.1.1 and httpx 0.28.1 for tests (development dependencies).
- No broker, Redis, or external service is required.

## 3. Architecture and project structure

- `auth_models.py`: SQLAlchemy `User` and `RefreshToken` models.
- `auth_security.py`: password hashing/verification and token primitives (create/decode
  access tokens, generate refresh secrets, fingerprint and expiry helpers).
- `auth_service.py`: `AuthService` — the stateful business layer (register, authenticate,
  issue/verify access tokens, rotate/revoke refresh tokens, user payloads) plus its
  domain exceptions.
- `auth_roles.py`: role constants and the RBAC helpers used by the admin route.
- `auth_api.py`: FastAPI application factory `create_app`, request-scoped session
  dependency, centralized error handlers, and the HTTP routes. Module-level `app`
  exposes a ready-made instance.
- `manage.py`: small CLI (`init-db`, `serve`) wrapping the app factory and Uvicorn.
- `demo.py`: repeatable offline end-to-end walkthrough of the full token lifecycle.
- `tests/`: HTTP acceptance tests for every route and the error contract.

Flow: HTTP route -> request-scoped session -> `AuthService` -> `User`/`RefreshToken`
rows. Access tokens are stateless JWTs; refresh tokens are server-issued opaque
secrets tracked by fingerprint so rotation and revocation are authoritative.

## 4. Installation

Run from this directory (`projects/authentication-api`):

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` contains the runtime and test dependencies. No root-level
requirements file or sibling project is needed.

## 5. Configuration

Optional environment variables (all have safe local defaults):

- `DATABASE_URL`: connection string. Default is `sqlite:///instance/auth_api.sqlite3`
  under this directory. Use `sqlite://` for an in-memory database.
- `JWT_SECRET`: HS256 signing secret. Default is a clearly-labeled local value
  (`local-development-secret-change-me-in-deployment`). Always override in any
  non-local deployment; it is a required secret and is never hard-coded into a
  running app in production.
- `JWT_ACCESS_TTL_MINUTES` and `JWT_REFRESH_TTL_DAYS`: token lifetimes. Defaults are
  15 minutes and 7 days.

## 6. Database and state lifecycle

Tables are created by `manage.py init-db` (or automatically when the app starts,
unless disabled). Two tables exist:

- `users`: one row per user, with a unique, indexed `username`, a PBKDF2 digest and
  salt, a `role`, and a created timestamp.
- `refresh_tokens`: one row per issued refresh secret, keyed by a unique `jti`,
  storing the SHA-256 fingerprint, owner, created/expires timestamps, and a nullable
  `revoked_at` for rotation/revocation.

A file database persists across restarts; an in-memory one does not.

## 7. Start and stop

From this directory, with the virtual environment active:

```bash
python manage.py init-db
python manage.py serve
```

`serve` runs Uvicorn on `http://127.0.0.1:8000` with a single worker (in-memory and
file-DB apps should not run as multiple workers). Stop with Ctrl+C. The app is a
development API: place it behind your usual host-level protections and never expose
an unauthenticated development instance to an untrusted network.

## 8. HTTP API usage

Bearer-token routes send the access token in the `Authorization` header.

| Method | Path | Auth | Result |
|---|---|---|---|
| `GET` | `/health` | none | `{"status": "ok"}`. |
| `POST` | `/api/v1/auth/register` | none | Creates a user; `201`. |
| `POST` | `/api/v1/auth/login` | none | Returns the user, a new access token, and a rotated refresh secret; `200`. |
| `POST` | `/api/v1/auth/refresh` | none | Rotates the presented refresh secret; `200`. |
| `POST` | `/api/v1/auth/revoke` | none | Revokes a refresh secret; `204`. |
| `GET` | `/api/v1/users/me` | bearer | Returns the authenticated user; `200`. |
| `POST` | `/api/v1/admin/users/{id}/role` | bearer (admin) | Changes a user's role; `200`. |

Example (run in another terminal after `python manage.py serve`):

```bash
curl -i http://127.0.0.1:8000/api/v1/auth/register -H 'Content-Type: application/json' \
     -d '{"username":"alice","password":"password-one-123"}'

# capture the tokens, then:
curl -i http://127.0.0.1:8000/api/v1/users/me -H 'Authorization: Bearer <access>'
```

`register` accepts `username` (3-80 chars, no whitespace) and `password`
(12-128 chars); a duplicate returns `409` with code `USER_ALREADY_EXISTS`.
`login` with a wrong password returns `401`/`INVALID_CREDENTIALS`; an unknown
username returns `404`/`UNKNOWN_USER`. The admin route returns `403`/`FORBIDDEN`
to any non-admin bearer. Every error is a uniform `{"error": {"code", "message"}}`
payload.

## 9. Tests

From this directory:

```bash
python -m pytest tests -q
```

The tests are offline and use a fresh SQLite database per test. They cover the
health endpoint, registration and duplicate handling, short-password validation,
login and token issuance, wrong-password and unknown-user errors, `/users/me`
with a valid, missing, and tampered token, refresh rotation (the old secret
becomes invalid), idempotent revocation, an unknown refresh secret, and the RBAC
gate on the admin role route.

## 10. Repeatable end-to-end demo

From this directory:

```bash
python demo.py
```

The demo runs the full lifecycle against a fresh in-memory database: register a
user, an admin (promoted out-of-band, since there is no self-promotion route),
and a plain user; login; read `/users/me`; rotate the refresh token; show the
old refresh token is now invalid; revoke the new one; then show the admin route
promotes a target and a plain user is denied it. Re-running starts fresh because
the default database is in-memory (override with `DATABASE_URL` to persist).

## 11. Design decisions and trade-offs

Passwords use PBKDF2-HMAC-SHA256 with a random 32-byte salt and 200k iterations,
and are verified with `hmac.compare_digest` for constant-time comparison. Access
tokens are stateless HS256 JWTs with `sub`, `iat`, and `exp`; refresh tokens are
opaque server-side secrets tracked by SHA-256 fingerprint so rotation revokes the
presented secret and issues a new pair. Revocation is idempotent. This keeps the
system dependency-light and auditable, at the cost of statelessness being
traded away for refresh tokens (they require the database round-trip by design).

## 12. Limitations and external integrations

- No user deletion, email, or password-recovery flow is implemented.
- There is no rate limiting, lockout, or audit log; this is a learning MVP.
- The admin route is intentionally minimal (role changes only) and has no
  delegation of that power to non-admins.
- SQLite is used for the demo; a production deployment would swap in a
  managed database via `DATABASE_URL` and a rotated `JWT_SECRET`.
- No real secrets are committed or generated here.
