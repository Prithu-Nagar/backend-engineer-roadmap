# URL Shortener

Day 21 starts a backend URL shortener project that is developed incrementally
through the Django/DRF and FastAPI learning milestones in this repository.

> **Current status:** The canonical Django/DRF implementation includes
> persistent URL creation, owner-scoped metadata, redirect lifecycle handling,
> click analytics, scoped abuse throttles, a runnable Django entry point, and
> Docker Compose setup. Run the documented acceptance commands in the target
> environment before treating the deployment as verified. FastAPI remains a
> separate in-memory framework-comparison example.

## Phase 2 — Framework Selection Decision

**Canonical implementation: Django + Django REST Framework (DRF).**

The Django/DRF implementation is the foundation that will be completed as the
URL Shortener MVP. FastAPI remains a clearly labelled framework-comparison
example and will not receive a second full feature implementation.

### Audit findings

| Area | Django + DRF | FastAPI |
|---|---|---|
| Persistence | Django `ShortURL` model, migrations, and click counter are present | In-memory dictionary store |
| API layer | DRF serializer, ViewSet, and router are present | Create, list, and lookup routes are present |
| Validation | Serializer plus reusable URL validation helper | Pydantic request model |
| Identity and ownership | Optional user relation, authenticated ViewSet, and owner permission are present | No authentication or ownership boundary |
| Automated API tests | Django/DRF creation and redirect lifecycle tests are present; execution still requires the declared dependencies | Existing FastAPI `TestClient` suite is retained |
| Runtime integration | Project-local `settings.py`, `manage.py`, and `wsgi.py` are present; clean local migration/server startup still needs independent verification | The standalone FastAPI app can be exercised by its comparison tests |

### Why Django/DRF is canonical

- The target MVP requires durable URL mappings, and the Django model and
  migrations already provide the strongest persistence foundation.
- Authentication and user ownership are already represented in the model,
  DRF permissions, and owner-scoped queryset.
- The existing DRF serializer, ViewSet, and router provide a coherent API
  boundary to extend with collision-safe creation, redirects, expiry, and
  analytics.
- Choosing Django/DRF avoids maintaining two competing implementations of the
  same product while preserving the useful FastAPI learning artifact.

### FastAPI's retained role

`fastapi_app.py` remains a comparison implementation for routing, Pydantic
validation, dependency injection, async endpoint syntax, and API testing. Its
in-memory store is test/demo state only; it is not the canonical persistent
service and must not be described as one.

### Implementation boundary and known gaps

This is a framework-selection decision, not a claim that independent project
acceptance is complete. The project now includes its own Django settings,
management entry point, WSGI entry point, migrations, persistent creation and
redirect/expiry/analytics handlers, and focused Django/DRF tests. A clean local
migration/server walkthrough remains to be verified in the target environment;
the FastAPI comparison code and tests are preserved unchanged.

## Goal

Accept a long URL, generate a unique short code, and redirect requests
from the short URL to the original destination.

## Core Requirements

### Create Short URL

The API should accept:

- Original URL
- Optional custom alias, if supported

The response should return:

- Short code
- Short URL
- Original URL

### Redirect

A request to:

```text
GET /<short_code>
```

should:

1. Look up the short code.
2. Verify that the record is active.
3. Redirect to the original URL.

### Validation

The service should validate:

- URL format
- Short-code uniqueness
- Required fields
- Reasonable URL length

### Persistence

The database should retain:

- Original URL
- Short code
- Creation timestamp
- Optional expiration timestamp
- Active/inactive state
- Successful redirect count (`click_count`)

The initial schema and the click-count field are represented in `schema.sql`.

## Suggested API Shape

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/urls` | Create a short URL |
| GET | `/<short_code>` | Redirect to the original URL |
| GET | `/api/urls/<short_code>` | Retrieve URL metadata |

## Example Request

```json
{
  "original_url": "https://example.com/articles/backend-engineering"
}
```

## Example Response

```json
{
  "short_code": "aB91x",
  "short_url": "https://short.example/aB91x",
  "original_url": "https://example.com/articles/backend-engineering"
}
```

## Initial Architecture

```text
Client
  |
  v
URL Shortener API
  |
  +----> URL Service
  |          |
  |          v
  |      Repository
  |          |
  |          v
  |       Database
  |
  +----> Redirect Handler
             |
             v
         URL Lookup
             |
             v
        HTTP Redirect
```

## Day 21 Scope

This day focuses on:

- Requirements
- Data model
- Database schema
- Clear API boundaries

Application implementation, framework integration, migrations, and
production concerns can be added in later project days.

---

## Day 22 — Django Model + Migration

Day 22 connects the existing URL Shortener requirements and relational schema
to Django's model layer.

### Model

File:

`models.py`

The `ShortURL` model contains:

| Field | Type | Purpose |
|---|---|---|
| `short_code` | `CharField` | Unique short identifier |
| `original_url` | `URLField` | Destination URL |
| `created_at` | `DateTimeField` | Creation timestamp |
| `expires_at` | `DateTimeField` | Optional expiration |
| `is_active` | `BooleanField` | Lifecycle state |

### Migration

File:

`migrations/0001_initial.py`

The initial migration creates the `ShortURL` table from the model definition.

### Django Admin

File:

`admin.py`

The model is registered with Django Admin with:

- List display for important fields
- Filtering by active state
- Search by short code and original URL

This establishes the first Django persistence layer for the URL Shortener
before API endpoints are added in later days.

---

## Day 23 — Django REST Framework Endpoints

Day 23 adds the first API layer to the Django-backed URL Shortener using
Django REST Framework.

### Serializer

File:

`serializers.py`

The `ShortURLSerializer` controls the API representation and validation of
`ShortURL` data.

### Endpoints

Files:

- `views.py`
- `urls.py`

The project now defines:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/urls/` | List active short URLs |
| POST | `/api/urls/` | Create a short URL |
| GET | `/api/urls/<short_code>/` | Retrieve active URL metadata |

The endpoint layer is intentionally small. Redirect handling remains a
separate concern from the API metadata endpoints.

### Day 23 Flow

```text
HTTP Request
     |
     v
DRF URL pattern
     |
     v
Generic API View
     |
     v
Serializer <----> ShortURL Model
     |
     v
HTTP Response
```

This keeps the API representation separate from the underlying Django model
while building on the persistence layer introduced on Day 22.

---

## Day 24 — Validation + API Responses

Day 24 strengthens the DRF API boundary introduced on Day 23.

### Validation

Files:

- `serializers.py`
- `validation.py`

The API now validates and normalizes the original URL, checks expiration
semantics, and generates a unique short code on creation rather than requiring
clients to supply one.

### ViewSet + Permissions

File:

`views.py`

The project uses a router-friendly `ShortURLViewSet` with explicit DRF
permission configuration. The current scope exposes list, create, and retrieve
operations.

### Router

File:

`urls.py`

A `DefaultRouter` registers the ViewSet and keeps endpoint URL generation
centralized.

### Response Shape

Successful responses use a small envelope:

```json
{
  "data": {
    "short_code": "aB91x"
  }
}
```

List responses also include lightweight metadata:

```json
{
  "data": [],
  "meta": {
    "count": 0
  }
}
```

This establishes a consistent response contract before later roadmap days add
authentication, administration, and broader API capabilities.

## Day 25 — Authentication + Admin

Day 25 adds authenticated ownership to the URL Shortener while preserving the
Day 24 validation and API response behavior.

### Ownership

The `ShortURL` model now has an optional Django user relationship so existing
records can migrate safely. New API-created records are assigned to the
authenticated user.

### Authentication

The DRF ViewSet now requires authentication. List and retrieve operations are
scoped to the current user's active URLs, preventing users from seeing another
user's resources.

### Permissions

File:

`permissions.py`

`IsShortURLOwner` provides an explicit object-level ownership check.

### Admin

The Django admin now exposes the owner in list, filter/search, and ownership
selection fields.

### Files

- `models.py`
- `serializers.py`
- `views.py`
- `urls.py`
- `admin.py`
- `permissions.py`
- `migrations/0002_shorturl_owner.py`

The Day 24 serializer validation, generated short codes, router, and consistent
`data`/`meta` response envelopes are retained.

---

## Day 26 — FastAPI Comparison Implementation

Day 26 adds a FastAPI version of the core URL Shortener API for framework
comparison while preserving the existing Django/DRF implementation.

### FastAPI Implementation

File:

`fastapi_app.py`

The example demonstrates:

- FastAPI route declarations
- Pydantic request and response models
- Dependency injection with `Depends`
- HTTP status codes and error responses
- Create, list, and retrieve operations

### Comparison

| Area | Django + DRF | FastAPI |
|---|---|---|
| Routing | Django URL configuration + DRF router | Decorator-based route declarations |
| Validation | DRF serializers | Pydantic models |
| Dependency handling | Django/DRF application patterns | FastAPI dependency injection |
| API schema | DRF/OpenAPI tooling | Automatic OpenAPI generation |
| Current project storage | Django ORM | In-memory comparison store |

The FastAPI implementation is deliberately small. It is a comparison artifact,
not a replacement for the authenticated Django/DRF URL Shortener.

---

## Day 27 — FastAPI Validation & Dependency Injection

Day 27 extends the FastAPI comparison implementation with explicit validation,
response contracts, and reusable dependencies.

### Validation

`CreateURLRequest` uses a Pydantic model to define the request contract. FastAPI
uses that model to validate the request body and expose the schema in generated
API documentation.

### Response Models

`ShortURLResponse` defines the fields returned by the API. Declaring
`response_model` keeps the response contract explicit and prevents accidental
exposure of unrelated internal values.

### Dependency Injection

The FastAPI implementation now injects:

- Request context from the `X-Request-Id` header.
- The URL store through a separate dependency.

This keeps endpoint functions focused on HTTP behavior while making supporting
components easier to replace in tests or future implementations.

The project still uses an in-memory FastAPI comparison store. The existing
Django/DRF models, migrations, authentication, ownership, and persistence remain
unchanged.

---

## Day 28 — Async FastAPI Endpoint

Day 28 extends the FastAPI comparison implementation with asynchronous request
handling.

### Async Endpoint

File:

`fastapi_app.py`

The URL listing endpoint now uses `async def` and yields to the event loop
before returning the in-memory collection.

This demonstrates the FastAPI async endpoint model while keeping the example
self-contained. In a real service, the awaited work would normally be an
async-compatible database or HTTP operation.

The existing Django/DRF implementation remains the persistent project source
of truth.

---

## Day 29 — Complete FastAPI Test Suite

Day 29 adds a complete API test suite for the FastAPI comparison
implementation.

### Test Fixtures

Files:

- `tests/conftest.py`
- `tests/__init__.py`

The test fixture overrides the URL-store dependency so each test receives an
isolated in-memory store.

### API Tests

File:

`tests/test_fastapi_app.py`

The suite covers:

- Successful URL creation
- Invalid URL validation
- Listing URLs
- Retrieving an existing short URL
- `404 Not Found` for missing URLs
- Dependency override behavior

The tests use FastAPI's `TestClient` so the endpoints are exercised through the
HTTP API boundary.

The existing Django/DRF implementation remains the persistent project source of
truth, while the FastAPI comparison implementation now has a repeatable test
suite.

---

## Day 30 — Phase Milestone

Day 30 is the Backend Engineering phase checkpoint for the URL Shortener.

The project now contains the planned Day 21–29 progression:

- Django model and migration foundation
- DRF endpoints
- Validation and response contracts
- Authentication, permissions, and ownership
- FastAPI comparison implementation
- Async FastAPI endpoint
- Complete FastAPI API test suite
- Schema migration and backward-compatibility learning artifacts

### Milestone Review

The goal is to confirm that the project can be explained from both the
implementation and architecture perspectives:

- Why Django/DRF is the persistent project implementation
- Why FastAPI is retained as a comparison artifact
- How authentication and ownership boundaries work
- How dependencies are overridden during API tests
- How schema changes can be introduced safely

Day 30 does not replace or remove any earlier project implementation. It
documents the completed Backend Engineering milestone before the roadmap moves
to database and distributed-systems topics.

---

## Day 64 — URL Shortener HLD

Day 64 turns the URL Shortener into a high-level architecture exercise.

Added:

- `hld_design.md`

The HLD covers:

- Functional and non-functional requirements
- Traffic and storage assumptions
- Create and redirect request flows
- URL/User service boundaries
- Database ownership
- Cache placement
- Horizontal application scaling
- Database scaling options
- Reliability and failure modes
- Architecture trade-offs
- Interview discussion points

The HLD is intentionally consistent with the existing URL Shortener learning
implementation and does not replace earlier Django/DRF or FastAPI artifacts.

---

## Day 65 — Design Document

Day 65 deepens the URL Shortener architecture after the Day 64 HLD milestone.

Added:

- `design_document.md`

The design document captures:

- Requirements and API contracts
- API versioning strategy
- URL/User service ownership
- Data model and uniqueness constraints
- Redirect and create request flows
- Cache, database, replica, and partitioning strategy
- Reliability and observability
- Interview-ready architecture explanation

The document complements `hld_design.md`; it does not replace the existing
Django/DRF or FastAPI implementations.

---

## Day 72 — Resume Bullet Drafts

Day 72 adds `resume_bullets.md` with evidence-based resume bullet options for
the URL Shortener. The bullets are intended to be checked against the actual
implementation and design artifacts before being used in a job application.
Do not claim deployment scale, latency improvements, or production traffic
without measurements that can be demonstrated.


---

## Day 90 Verification Notes

The Django/DRF model and API artifacts are present, including owner-aware
migrations and permissions. The FastAPI comparison app is a separate example;
its storage and behavior must be evaluated from `fastapi_app.py` and its tests,
not inferred from the Django implementation.

Before presenting this as a finished project, verify:

- [ ] A documented Django settings module and runnable project entry point exist.
- [ ] Migrations apply cleanly to the intended database.
- [ ] Create/list/retrieve operations enforce owner scoping.
- [ ] `GET /<short_code>` returns a real redirect for active records.
- [ ] Expired, inactive, and unknown short codes have defined behavior.
- [ ] Tests exercise the full HTTP flow and persistence across restarts.
- [ ] Docker/deployment configuration starts this project rather than another app.

Keep the FastAPI in-memory comparison labelled as a framework exercise unless
it is separately upgraded and tested for persistence and redirect semantics.

---

## Day 7 — Persistent URL Creation

The canonical Django/DRF implementation now has a database-backed URL creation
path with the following behavior:

- The destination URL is normalized and validated as an HTTP(S) URL.
- Destination URLs support the same 2,048-character limit enforced by the
  reusable validation layer.
- Short codes are generated from a cryptographically secure alphanumeric
  alphabet.
- Each insert is protected by a database transaction. The unique
  `short_code` constraint resolves concurrent collisions; a confirmed
  collision triggers a bounded retry.
- Non-collision database integrity errors are allowed to surface rather than
  being misreported as code-generation failures.
- Authenticated creation persists the record and associates it with the
  requesting user.

The Django migration updates the destination column length. The SQL reference
schema now reflects the Django table name, optional user ownership, unique
short-code constraint, and lookup indexes.

The FastAPI implementation remains a separate in-memory comparison example;
it is not the persistent source of truth.


---

## Phase 2 — Day 8: Redirect Lifecycle + Analytics

The canonical Django/DRF implementation now handles short-code redirects and
records successful visits.

### Redirect behavior

| Request condition | Behavior |
|---|---|
| Existing, active, unexpired short code | HTTP `302` redirect to the original URL |
| Unknown short code | HTTP `404 Not Found` |
| Disabled or expired short code | HTTP `410 Gone` |

The redirect handler checks lifecycle state before counting a visit. Successful
visits increment `click_count` with a database-side `F()` expression, avoiding
a read-modify-write race between concurrent requests.

### Analytics

- `ShortURL.click_count` stores the number of successful redirects.
- The count is included as a read-only field in URL metadata responses.
- The Django migration and reference SQL schema include the counter.
- Redirect tests cover successful redirects, repeated visits, expired and
  disabled records, unknown codes, and metadata analytics.

The FastAPI comparison implementation remains unchanged; Day 8 behavior is
implemented in the canonical persistent Django/DRF service.


## Phase 2 — Day 9: Abuse Safeguards and Runnable Setup

### Rate limits

The canonical DRF API applies separate scoped limits:

- URL creation: `10/hour` per authenticated user by default.
- Public redirects: `60/minute` per client IP by default.
- The limits can be changed with `URL_CREATE_RATE` and `URL_REDIRECT_RATE`.
- DRF returns HTTP `429 Too Many Requests` when a scope is exceeded.
- The Compose stack configures Django's Redis cache so application workers
  share throttle state. Local runs without `REDIS_URL` use Django's local-memory
  cache. DRF's cache-backed throttle is a best-effort abuse control, not a
  strict concurrency-safe quota; high-volume deployments should enforce hard
  quotas with an atomic Redis operation or API gateway.

### Local setup

Install the repository dependencies and run the Django migrations:

```bash
python -m pip install -r python/requirements.txt
cd projects/url-shortener
python manage.py migrate
python manage.py runserver
```

The local default database is SQLite. Set `DATABASE_URL` to a PostgreSQL URL
when using PostgreSQL. Set a non-development `SECRET_KEY` before exposing the
service outside a local environment.

### Docker Compose

From the repository root:

```bash
docker compose -f projects/url-shortener/docker-compose.yml up --build
```

The stack starts the Django/DRF service, PostgreSQL, and Redis. The API is
available at `http://localhost:8000`; the unauthenticated health endpoint is
`GET /health/`. Create/list/metadata endpoints require authentication. The
public redirect endpoint is `GET /<short_code>`.

Stop the stack with:

```bash
docker compose -f projects/url-shortener/docker-compose.yml down
```

Add `-v` only when intentionally deleting the local PostgreSQL volume.

### Demo path

1. Create a Django user with `python manage.py createsuperuser`.
2. Authenticate to `POST /api/urls/` using HTTP Basic authentication and submit
   `{"original_url":"https://example.com"}`.
3. Open the returned short URL and confirm the browser redirects to the target.
4. Retrieve `GET /api/urls/<short_code>/` as the owner and inspect `click_count`.
5. Repeat requests beyond the configured scope limit and confirm HTTP `429`.

### Day 9 verification commands

```bash
python -m pytest projects/url-shortener/tests -q
python manage.py check
python manage.py migrate --check
```

Run Django management commands from `projects/url-shortener`. The automated
suite includes persistent creation/redirect lifecycle coverage and focused
rate-limit boundary tests. Docker Compose startup requires Docker Engine and
Compose to be available.
