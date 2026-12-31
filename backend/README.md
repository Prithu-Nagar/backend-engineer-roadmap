# Backend Development

This directory contains backend development concepts and Flask implementations covered throughout the Backend Engineer Roadmap.

The focus is on understanding how web applications work, building REST APIs with Flask, implementing authentication and authorization, and gradually moving toward production-oriented backend development.

---

## Topics

> **Repository reorganization :** standalone distributed-systems
> material — `websocket_concepts.py`, `event_driven_api_patterns.py`,
> `streaming_responses.py`, `background_jobs.py`, `job_scheduling.py`, and
> `distributed_systems_interview.md` — now lives in
> [`../distributed-systems/`](../distributed-systems/).
>
> Framework and auth/testing learning modules have also been relocated:
> `flask_basics.py` and `flask_testing.py` now live under
> [`./flask/`](./flask/), `fastapi_testing.py`,
> `fastapi_validation_response_models.py`, and `fastapi_authentication.py`
> now live under [`./fastapi/`](./fastapi/), the auth learning modules
> (`authentication.py`, `authorization.py`, `jwt_authentication.py`, and
> `auth_security_review.py`) now live in [`../authentication/`](../authentication/),
> and the testing learning modules (`testing_basics.py` and
> `ai_service_testing.py`) now live in [`../testing/`](../testing/).
>
> The historical day-log entries below keep their original day-`N` paths for
> record-keeping; follow the links for the current locations.

### HTTP Fundamentals

Covers the fundamentals of HTTP communication between clients and servers.

Topics include:

- HTTP requests
- HTTP responses
- HTTP methods
- Status codes
- Headers
- Request body
- Response body

---

### Flask Basics

Introduction to Flask and the basic structure of a Flask application.

Topics include:

- Flask application creation
- Routes
- Running the development server
- Request handling
- Response generation

---

### Flask Routing

Understanding how URLs are mapped to application functions.

Topics include:

- Route definitions
- URL parameters
- HTTP methods
- Route handlers

---

### REST APIs

Building APIs around REST principles.

Topics include:

- Resources
- HTTP methods
- Request and response formats
- Status codes
- CRUD operations

---

### Flask Blueprints

Organizing Flask applications into modular components using Blueprints.

Blueprints help separate application functionality into logical modules and make larger Flask applications easier to maintain.

## Day 19 — API Documentation

Day 19 introduces API documentation and OpenAPI concepts.

Topics include:

- API contracts
- OpenAPI specification
- Swagger
- Endpoint documentation
- Query parameters
- Path parameters
- Request bodies
- Request/response schemas
- HTTP status-code documentation

File:

`api_documentation.py`

The OpenAPI specification describes the API contract independently of the implementation.

This makes it easier for:

- Backend developers to understand endpoints
- Frontend developers to consume APIs
- Testers to understand expected behavior
- Teams to maintain consistent API contracts
- Documentation tools such as Swagger UI to render interactive API documentation

The repository currently uses a Python dictionary to model the OpenAPI document. It can later be exposed through an API endpoint and connected to Swagger UI.

---

### Request & Response Handling

Working with incoming requests and outgoing responses.

Topics include:

- Request data
- JSON payloads
- Query parameters
- Path parameters
- HTTP status codes
- JSON responses

---

### Error Handling

Handling application errors consistently.

Topics include:

- HTTP error responses
- Custom error handlers
- Validation errors
- Appropriate status codes
- Consistent API error responses

---

### Testing

Day 15 focus: Testing Flask applications with pytest.

Topics include:

- pytest-based Flask testing
- Flask test client
- Fixtures for Flask applications
- Testing request/response cycles
- API integration tests
- Status code assertions
- JSON response validation

**File:** `flask_testing.py`

---

# Authentication

Authentication answers:

> "Who is the user?"

The application verifies the identity of a user before allowing access to protected resources.

File:

`authentication.py`

Topics include:

- Authentication fundamentals
- User identity
- Password-based authentication
- Authentication flow
- Access control foundations

---

# Authorization

Authorization answers:

> "What is the authenticated user allowed to do?"

Authentication and authorization are separate concepts.

```text
Authentication
      ↓
Who are you?
      ↓
Authorization
      ↓
What are you allowed to do?
```

Topics include:

- Roles
- Permissions
- Role-Based Access Control (RBAC)
- Permission checks
- Resource ownership
- Access control

Authorization should be applied after the user has been authenticated.

File:

`authorization.py`

---

# JWT Authentication

JSON Web Tokens can be used to represent authenticated user identity between a client and backend service.

Topics include:

- JWT structure
- Access tokens
- Token generation
- Token validation
- Protected endpoints
- Token-based authentication

The Task Manager project implements JWT authentication incrementally.

---

# Logging

Logging records information about application execution and helps developers monitor, debug, and troubleshoot backend systems.

Day 13 introduces:

- Logging fundamentals
- Log levels
- Logger
- Handlers
- Formatters
- Exception logging
- Structured logging

File:

`logging_basics.py`

Common log levels include:

- `DEBUG`
- `INFO`
- `WARNING`
- `ERROR`
- `CRITICAL`

Structured logs represent important event information in a consistent machine-readable format.

---

# Testing

Testing helps verify that backend logic behaves as expected and prevents regressions as the application grows.

Day 14 introduces:

- Unit tests
- Assertions
- Test functions
- Arrange / Act / Assert patterns
- Automated verification for backend behavior

File:

`testing_basics.py`

Testing is especially useful for:

- Authentication checks
- Authorization rules
- Request validation
- Business logic validation
- Route behavior

A project-level test suite is also being added to the Task Manager API to validate behavior as the roadmap advances.

---

# Flask Testing

Day 15 introduces testing Flask applications specifically.

Topics include:

- pytest-flask integration
- Test client for simulating requests
- Fixtures for Flask apps and clients
- Testing request/response cycles
- Mock testing patterns
- Status code assertions
- JSON response validation
- Error response handling
- Authentication header testing

File:

`flask_testing.py`

Flask testing allows you to:

- Test routes without running the server
- Simulate HTTP requests and responses
- Test error handling
- Validate response formats
- Test authentication and authorization
- Test edge cases and error conditions

---

## Day 18 — Standardized API Errors

Day 18 extends error handling into a consistent API error-response format.

The standard structure is:

```json
{
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "The requested task was not found."
  }
}
```

The API uses appropriate HTTP status codes:

| Status code | Meaning |
|---|---|
| `400` | Bad Request |
| `401` | Unauthorized |
| `403` | Forbidden |
| `404` | Not Found |
| `409` | Conflict |
| `500` | Internal Server Error |

The goal is to avoid different endpoints returning inconsistent error formats.

---

# Day 20 — Flask Application Refactor

Day 20 introduces a production-oriented Flask application structure.

The main goals are:

- Application factory pattern
- Configuration separation
- Environment-specific configuration
- Blueprint registration
- Easier testing
- Better application organization

## Application Factory

The application is created through:

```python
create_app()
```

---

# Backend Learning Progress

Completed:

- HTTP Fundamentals
- Flask Basics
- Flask Routing
- REST APIs
- Flask Blueprints
- Request & Response Handling
- Error Handling
- Authentication Fundamentals
- Authorization
- JWT Authentication
- Logging Fundamentals
- Testing Basics

## Day 90 Coverage Status

The backend learning material now includes Docker and containerized service
exercises, deployment strategies, CI/CD, health checks, observability, security
hardening, performance reviews, and final interview assessments. These are
documented learning exercises; they do not certify that the Task Manager
capstone is deployed or production-ready.

The remaining project-level work is to integrate the Task Manager modules into
one application entry point and verify its database, authorization, Docker
Compose, and deployment path end to end. See `projects/task-manager/README.md`.

---

## Learning Approach

For each backend topic:

1. Understand the underlying web concept.
2. Implement the concept using Flask or Python.
3. Build small API examples where appropriate.
4. Apply the concept to the Task Manager project when the roadmap assigns a project milestone.
5. Consider security and scalability implications.
6. Test the implementation.
7. Document the design and important decisions.

The goal is to gradually transform the Task Manager project from a basic Flask API into a production-style backend application.

---

# Day 22 —  Django Models, Migrations & Admin

Day 22 extends the Django fundamentals from Day 21 into database-backed
application development.

Topics include:

- Django models
- Model fields
- Model metadata
- Migrations
- Django admin
- Model registration
- URL Shortener domain modeling

File:

`django_models.py`

The repository's URL Shortener project also contains a Django model,
migration, and admin registration:

```text
projects/url-shortener/
├── admin.py
├── models.py
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

The model represents a short URL and includes:

- Unique short code
- Original URL
- Creation timestamp
- Optional expiration timestamp
- Active/inactive state

Migrations provide version-controlled database schema changes derived from
the model definition.

---

# Day 23 — Django REST Framework Fundamentals

Day 23 introduces Django REST Framework (DRF) as the API layer on top of
Django.

Topics include:

- DRF fundamentals
- Serializers
- Input validation
- Representation of model-backed data
- API endpoint boundaries

File:

`django_rest_framework.py`

Serializers provide an explicit boundary between application data and API
representations. They can validate incoming data and control which fields are
returned to API clients.

The URL Shortener project applies these concepts through DRF serializers and
class-based API views.

---

# Day 24 — DRF ViewSets, Routers & Permissions

Day 24 builds on the DRF serializer and endpoint work from Day 23.

Topics include:

- DRF ViewSets
- Generic ViewSets and mixins
- Routers
- Permission classes
- Validation boundaries
- Consistent success response envelopes

File:

`django_rest_framework.py`

The URL Shortener project applies the same concepts through a router-registered
ViewSet with explicit read/write permission behavior.

---

# Day 25 — Django Authentication, Sessions & Permissions

Day 25 adds Django's built-in authentication model to the backend roadmap.

Topics include:

- Credential authentication
- Session-based login/logout
- `login_required` boundaries
- Permission checks
- Authenticated ownership of project resources

File:

`django_authentication.py`

The URL Shortener project uses the authenticated Django user as the owner of
new short URLs and restricts API access to authenticated users.

---

## Day 26 — FastAPI Fundamentals

Day 26 introduces FastAPI as the next backend framework in the roadmap and
compares its request handling model with the Django/DRF work from Days 21–25.

Topics include:

- FastAPI application setup
- Route declarations
- Path and query parameters
- Dependency injection with `Depends`
- Automatic API schema generation
- Lightweight, function-oriented endpoint definitions

File:

`fastapi_fundamentals.py`

The URL Shortener project also contains a small FastAPI implementation so the
framework can be compared against the existing Django/DRF version without
removing the earlier work.

---

## Day 27 — FastAPI Validation & Response Models

Day 27 extends the FastAPI foundation with explicit validation, response
contracts, and reusable dependencies.

Topics include:

- Pydantic request models
- Field constraints
- Path and query parameter validation
- Response models
- `Depends`
- Dependency-injected request context and storage
- Automatic API schema generation

Files:

- `fastapi_validation_response_models.py`
- `fastapi_fundamentals.py`

The URL Shortener FastAPI comparison implementation also applies these patterns
to a small project-level API.

---

## Day 28 — FastAPI Authentication with OAuth2 & JWT

Day 28 introduces authentication patterns for FastAPI applications.

Topics include:

- OAuth2 bearer-token concepts
- `OAuth2PasswordBearer`
- JWT access tokens
- Token expiration and validation
- Authentication vs authorization
- Protecting endpoints with FastAPI dependencies
- `401 Unauthorized` responses and the `WWW-Authenticate` header

File:

`fastapi_authentication.py`

The example focuses on the authentication boundary. Authorization decisions
such as roles and permissions remain a separate concern.

---

## Day 29 — FastAPI API Testing

Day 29 focuses on testing FastAPI endpoints as an HTTP API rather than testing
only individual functions.

Topics include:

- FastAPI `TestClient`
- Request and response assertions
- Request validation testing
- HTTP error response testing
- Dependency overrides
- Isolated test state
- Testing async endpoints through the API boundary

File:

`fastapi_testing.py`

The URL Shortener project contains the complete project-level API test suite
under `projects/url-shortener/tests/`.

---

## Day 30 — Flask vs Django vs FastAPI

Day 30 reviews the backend frameworks used throughout the roadmap and focuses
on choosing the right tool for a given service.

### Framework Comparison

| Area | Flask | Django / DRF | FastAPI |
|---|---|---|---|
| Core approach | Lightweight WSGI framework | Full-stack framework + REST toolkit | API-focused ASGI framework |
| Best fit | Small services and custom applications | Feature-rich applications with ORM/admin/auth needs | Typed APIs and async-friendly services |
| ORM | External choice | Django ORM | External choice |
| Validation | Extension/application layer | DRF serializers | Pydantic / FastAPI validation |
| API schema | Extension/tooling | DRF/OpenAPI tooling | Automatic OpenAPI support |
| Async model | Possible with supporting stack | Django supports async patterns | First-class async endpoint model |
| Batteries included | Low | High | Focused on APIs |
| Main trade-off | More components are chosen separately | Larger framework surface | API-centric rather than full-stack |

### Selection Checklist

Choose based on:

1. Application scope and complexity.
2. Existing team and project conventions.
3. ORM, admin, and authentication requirements.
4. Async I/O requirements.
5. Validation and type-safety needs.
6. Deployment and operational constraints.
7. Long-term maintainability.

File:

`framework_comparison.py`

---

## Day 31 — Database Connection Pooling

Day 31 introduces database connection pooling as a backend resource-management
concern.

Topics include:

- Reusing database connections
- Bounded connection pools
- Borrowing and returning connections
- Pool exhaustion
- Connection leaks
- Long-running transactions
- Pool sizing across multiple application instances

File:

`connection_pooling.py`

The example uses a small standard-library pool abstraction so the lifecycle can
be studied without requiring a specific database driver.

---

## Day 32 — SQLAlchemy / ORM Session Concepts

Day 32 introduces SQLAlchemy 2.x ORM session patterns for database-backed
backend services.

Topics include:

- Declarative ORM models
- `Session` lifecycle
- Adding and querying ORM entities
- Explicit commit and rollback
- Flush and refresh behavior
- Keeping transaction ownership explicit

File:

`sqlalchemy_session.py`

The example uses a small Expense model and a local SQLite database so the ORM
session lifecycle can be studied without requiring an external database.

---

## Day 33 — Background Jobs

Day 33 introduces background jobs as a way to move work that does not need to
complete in the request path into asynchronous processing.

Topics include:

- Background job boundaries
- Producer and worker responsibilities
- In-process job queues
- Job lifecycle
- Waiting for completion during controlled shutdown
- Separating request latency from background work
- When a durable external queue is preferable

File:

`background_jobs.py`

The example uses the standard library to demonstrate the application-side
producer/worker boundary without introducing a third-party task framework.

---

## Day 34 — Job Scheduling

Day 34 introduces application-level job scheduling concepts for work that
should run at a later time or according to priority.

Topics include:

- Scheduled job representation
- Delayed execution
- Priority ordering
- Queue-based scheduling
- Job lifecycle and completion handling
- Separating scheduling from job execution

File:

`job_scheduling.py`

The example uses a heap-based priority queue from the standard library so the
scheduling mechanics can be studied without introducing a task-queue framework.

---

## Day 35 — Application-Level Caching

Day 35 introduces caching inside application code using a cache-aside pattern.

Topics include:

- Cache lookup before database access
- Cache misses and population
- TTL-based expiration
- Explicit invalidation
- In-process cache limitations
- Shared cache considerations for multiple application instances

File:

`caching.py`

The example keeps the cache boundary small and injectable so the same service
pattern can later be backed by a shared cache such as Redis.

---

## Day 36 — Redis Caching

Day 36 extends application-level caching into a shared Redis-backed cache.

Topics include:

- Redis cache adapters
- Cache-aside reads
- TTL configuration
- Key namespacing
- Explicit invalidation
- JSON serialization for cached values
- Shared cache behavior across application instances

File:

`redis_caching.py`

The example keeps Redis behind a small cache interface so application code can
remain decoupled from the cache client.

---

## Day 37 — Structured Logging & Correlation IDs

Day 37 focuses on structured application logging for distributed backend
services.

Topics include:

- JSON log records
- Correlation/request IDs
- Request lifecycle logging
- Flask request hooks
- Correlation ID response headers
- Safe request metadata
- Connecting application logs with distributed tracing

File:

`structured_logging.py`

The example uses a small Flask application to show how a correlation ID can
follow a request from ingress through application log events.

---

## Day 38 — Robust Error Handling Across Services

Day 38 focuses on keeping service failures consistent and safe across backend
boundaries.

Topics include:

- Service-level error contracts
- Dependency failure translation
- Retryable vs non-retryable errors
- Safe client-facing messages
- Internal exception logging
- Avoiding leakage of implementation details

File:

`service_error_handling.py`

The example uses Flask handlers to translate known service failures into stable
responses while keeping unexpected exception details in server-side logs.

---

## Day 39 — Service / Repository Layer Patterns

Day 39 introduces service and repository boundaries for backend applications.

Topics include:

- Service layer responsibilities
- Repository layer responsibilities
- Protocol-based repository contracts
- Dependency injection
- Keeping persistence details out of application rules
- Separating domain validation from transport concerns

File:

`service_repository.py`

The example uses an in-memory repository so the separation can be studied
without coupling the example to a database or framework.

---

## Day 40 — API + Database Integration Review

Day 40 reviews the boundary between backend APIs and the database systems that
support them.

Review areas:

- Request validation and service-layer boundaries
- Transaction boundaries around API operations
- Repository and persistence abstractions
- Connection management and pooling
- Concurrency and integrity failures
- Error translation between database and API layers
- Caching and consistency considerations
- Observability across API and database operations
- Reliable handling of partial dependency failures

The review focuses on reasoning across the full request path rather than
studying the API and database layers in isolation.

---

## Day 41 — Docker Fundamentals

Day 41 introduces Docker as the runtime boundary for a Python backend.

Topics include:

- Docker images vs containers
- Base images
- Dependency installation
- Working directories
- Port exposure
- Container startup commands
- Reproducible application packaging
- Stateless application-container principles

Practical implementation:

`projects/task-manager/Dockerfile`

The Dockerfile packages the existing Task Manager backend without replacing its
application code. Docker Compose is intentionally deferred to Day 42.

---

## Day 42 — Docker Compose for Flask + DB + Redis

Day 42 expands Docker fundamentals into a multi-container Flask backend
environment.

Topics include:

- Docker Compose
- Flask application containers
- PostgreSQL service configuration
- Redis service configuration
- Environment variables
- Service-name based networking
- Health checks
- Persistent database volumes
- Dependency startup conditions

Practical implementation:

`docker-compose.yml`

The Compose stack builds the existing Task Manager image and runs it alongside
PostgreSQL and Redis. Application logic remains unchanged.

---

## Day 43 — Production Engineering

Day 43 introduces the first continuous-integration quality gate.

Topics include:

- CI workflow structure
- Python linting with Ruff
- Automated pytest execution
- Docker build validation
- GitHub Actions basics

Detailed notes:

`ci-basics.md`

Workflow:

`.github/workflows/ci.yml`

---

## Day 44 — GitHub Actions CI/CD

Day 44 extends the CI quality gate into GitHub Actions-based CI/CD concepts.

Topics include:

- Workflows, jobs, steps, and runners
- CI validation on pushes and pull requests
- Test coverage in CI
- Artifact flow
- Secrets and protected environments
- Deployment guardrails

Detailed notes:

`github_actions_cicd.md`

---

## Day 45 — Deployment Fundamentals

Day 45 prepares the Flask application for production serving.

Topics include:

- Production WSGI serving
- Gunicorn process management
- WSGI entry points
- ASGI entry points for FastAPI applications
- Environment-driven deployment configuration
- Separating development servers from production servers

Files:

- `wsgi.py`
- `asgi.py`
- `config.py`

---

## Day 46 — Monitoring & Health Checks

Day 46 introduces operational endpoints for production monitoring.

Topics include:

- Liveness checks
- Readiness checks
- Dependency-aware readiness
- HTTP 503 for instances that are not ready
- Keeping liveness checks lightweight
- Registering health endpoints in the Flask application

File:

`monitoring_health_checks.py`

The application now exposes `/health/live` and `/health/ready`.

---

## Day 47 — API Security

Day 47 introduces application-layer API security controls.

Topics include:

- Input validation as a trust-boundary control
- Explicit CORS origin allow-lists
- CSRF protection for cookie-authenticated state-changing requests
- Security response headers
- Keeping secrets in deployment configuration
- Avoiding sensitive values in logs and client-facing errors

File:

`api_security.py`

The helpers are intentionally dependency-light so the security concepts remain
visible without adding a third-party CORS or CSRF package to the example.

---

## Day 48 — Dependency Pinning & Security Scanning

Day 48 adds dependency supply-chain controls to the backend workflow.

Topics include:

- Exact dependency version pinning
- Reproducible installation from `python-fundamentals/requirements.txt`
- Dependency vulnerability scanning with `pip-audit`
- Treating dependency updates as security-sensitive changes
- Failing CI when the pinned dependency set contains an audit finding

File:

`dependency_security.py`

The CI workflow installs the pinned dependency set and runs `pip-audit`
against the same requirements file.

---

## Day 49 — Incident Handling

Day 49 introduces a structured incident lifecycle for backend services.

Topics include:

- Incident detection
- Severity classification
- Assessment and evidence collection
- Mitigation and rollback
- Recovery verification
- Incident runbook structure

File:

`incident_handling.py`

The example keeps incident state and operational actions explicit so the
response process can be tested and reviewed.

---

## Day 50 — Production Readiness Review

Day 50 reviews the backend capabilities required to move a service from
implementation toward production operation.

Review areas:

- Deployment configuration and WSGI/ASGI serving
- Docker and Compose workflows
- CI/CD checks and reproducible dependencies
- Health and readiness checks
- Structured logging and monitoring
- API validation and security controls
- Secret and dependency management
- Incident handling, rollback, and recovery
- Testing and operational error handling

The review connects the individual production-engineering controls into a
single backend-readiness checklist without replacing earlier implementations.

---

## Day 51 — LLM API Integration Patterns

Day 51 introduces provider-neutral patterns for integrating an LLM API into a
backend service.

Topics include:

- API-key configuration from environment variables
- Explicit request payload construction
- HTTP timeouts
- External dependency error handling
- Response-shape validation
- Keeping provider-specific behavior behind a client boundary

File:

`llm_api_integration.py`

The example uses Python's standard-library HTTP client so the integration
boundary remains visible without requiring a specific LLM provider SDK.

---

## Day 52 — Streaming API Responses

Day 52 introduces incremental HTTP responses for long-running backend and AI
operations.

Topics include:

- Async generators as response producers
- `StreamingResponse` in FastAPI
- Server-Sent Events (SSE)
- Chunked text delivery
- Avoiding full-response buffering
- Streaming-friendly connection and timeout considerations

File:

`streaming_responses.py`

The example keeps the producer separate from the HTTP response boundary so the
same streaming pattern can be reused for LLM output, progress events, or other
incremental workloads.

---

## Day 53 — RAG API Design

Day 53 introduces a backend API boundary for Retrieval-Augmented Generation.

Topics include:

- Typed RAG request and response models
- Tenant-aware query parameters
- Explicit service boundaries for retrieval and generation
- Keeping provider-specific logic outside the HTTP route
- Async orchestration for network-bound RAG stages

File:

`rag_api.py`

The example keeps the route focused on HTTP validation and delegates the RAG
workflow to a service boundary that can later connect to retrieval, reranking,
and LLM providers.

---

## Day 54 — RAG Ingestion Service

Day 54 adds a backend service boundary for offline RAG ingestion.

Topics include:

- Source-document ingestion
- Chunking and metadata preservation
- Embedding generation behind a provider interface
- Persistence behind a repository interface
- Async ingestion orchestration
- Keeping ingestion separate from online RAG serving

File:

`rag_ingestion_service.py`

The service keeps parsing/chunking, embedding, and persistence behind explicit
interfaces so the ingestion workflow can run as a background job without
expanding the online RAG API route.

---

## Day 55 — Tool-Calling API Patterns

Day 55 introduces backend boundaries for safely exposing application tools to
an agent.

Topics include:

- Structured tool-call requests
- Tool request validation
- Tool allowlists
- Application-owned execution
- Permission checks
- Stable API response envelopes

File: `tool_calling_api.py`

---

## Day 56 — Agent Backend Service

Day 56 adds a provider-neutral backend service boundary for AI agents.

Topics include:

- Agent request and response contracts
- Session persistence
- Agent runtime abstraction
- Conversation history loading
- Assistant response persistence
- Tool-result boundaries
- Separation of HTTP/service concerns from model-provider logic

File:

`agent_backend_service.py`

The service keeps session storage and agent execution behind protocols so the
API layer can remain independent of a specific database or LLM provider.

---

## Day 57 — MCP-Enabled Backend Concept

Day 57 introduces an application-owned adapter for exposing approved tools and
resources through an MCP-style boundary.

Topics include:

- Tool request contracts
- Resource request contracts
- Tool registries
- Resource registries
- Argument validation
- Application-service boundaries
- Keeping protocol concerns separate from business logic

File:

`mcp_enabled_backend_concept.py`

The example keeps the MCP-style adapter provider-neutral and makes the
application capability boundary explicit.

---

## Day 58 — AI Service Testing

Day 58 adds provider-neutral testing patterns for AI-backed backend services.

Topics include:

- Dependency injection for AI providers
- Deterministic provider doubles
- Input validation
- Provider failure propagation
- Response validation
- Testing the service boundary independently from the model provider

File:

`ai_service_testing.py`

The example keeps provider behavior behind a small protocol so service tests
can cover success and failure paths without calling an external AI API.

---

## Day 59 — Rate Limiting AI Endpoints

Day 59 adds a provider-neutral rate-limiting boundary for expensive AI-backed
endpoints.

Topics include:

- Token-bucket rate limiting
- Per-tenant or per-client keys
- Refill-based quota recovery
- Request cost based on estimated token usage
- Higher or lower quota cost for request priority
- Keeping rate-limit policy independent from the web framework

File:

`rate_limiting_ai_endpoints.py`

The limiter is intentionally framework-neutral so the same policy can be
enforced in a route, service boundary, or gateway.

---

## Day 60 — AI Backend Review

Day 60 consolidates the backend patterns used to expose AI capabilities as a
controlled application service.

Review areas:

- Provider-neutral AI service boundaries
- Request and response validation
- Dependency injection and deterministic testing
- Streaming responses and async execution
- Rate limiting, quotas, and token-aware cost controls
- Timeouts, retries, circuit breakers, and fallbacks
- Prompt-injection and data-boundary controls
- Observability for latency, tokens, cost, failures, and usage

The review connects the individual AI backend examples without replacing their
existing implementations.

---

## Day 61 — Layered Backend Architecture

Day 61 introduces layered backend design as the practical bridge from LLD
principles to service architecture.

Topics include:

- Presentation/controller layer
- Application/use-case layer
- Domain responsibilities
- Repository and infrastructure boundaries
- Dependency direction
- Composition and dependency injection
- Keeping transport and persistence concerns out of business policy

File:

`layered_architecture.py`

The example is framework-neutral so the same boundary model can be applied to
Flask, Django, or FastAPI without coupling the core use case to a web framework.

---

## Day 62 — Service / Repository Patterns Review

Day 62 revisits service/repository boundaries as part of the System Design & LLD
phase.

Review focus:

- Keeping application policy in a service layer
- Defining repository contracts at the application boundary
- Separating persistence details from business rules
- Keeping transaction ownership outside individual repository methods
- Using composition and dependency injection for replaceable adapters
- Reusing the existing repository example rather than introducing a duplicate
  implementation

Existing file reviewed:

`service_repository.py`

The Day 62 focus is on applying the existing pattern deliberately in LLD rather
than adding another persistence abstraction solely for the sake of the pattern.

---

## Day 63 — Dependency Injection

Day 63 applies dependency injection to a notification-oriented backend service.

Topics include:

- Constructor injection
- Protocol-based repository and sender contracts
- Explicit application composition
- Keeping infrastructure replaceable
- Validation inside the application boundary
- Test-friendly dependency replacement

File:

`dependency_injection.py`

The example keeps the notification service independent from the concrete
repository and sender implementations so infrastructure can be replaced without
changing application policy.

---

## Day 64 — Domain / Service Boundaries

Day 64 connects LLD patterns to backend service boundaries.

Topics include:

- Domain entities with explicit invariants
- Application service ownership of use-case policy
- Repository contracts
- Persistence hidden behind an interface
- Validation at the application boundary
- Keeping framework and infrastructure concerns outside domain policy

File:

`domain_service_boundaries.py`

The example uses a URL Shortener use case so the service boundary can be
related directly to the project's HLD work.

---

## Day 65 — API Versioning

Day 65 introduces explicit API versioning so backend contracts can evolve
without silently breaking existing clients.

Topics include:

- Stable v1 response contracts
- Explicit v2 representation changes
- Version selection at the API boundary
- Sharing domain/application logic across versions
- Deprecation and migration windows
- Rejecting unsupported versions explicitly

File:

`api_versioning.py`

The example keeps the domain `Task` model shared while version-specific
serialization remains at the API boundary.

---

## Day 66 — API Evolution and Compatibility

Day 66 extends API versioning into an explicit compatibility layer.

Topics include:

- Stable legacy response contracts
- Version-specific serializers
- Explicit version rejection
- Deprecation metadata
- Sunset and successor-version headers
- Keeping domain models shared while representations evolve at the API boundary

File:

`api_evolution_compatibility.py`

The example keeps compatibility policy outside the domain model so API changes
do not require duplicating business logic.

---

## Day 67 — Event-Driven API Patterns

Day 67 introduces API patterns for event-driven backend workflows.

Topics include:

- Event contracts and validation
- Durable event persistence
- Transaction boundaries before publication
- Publisher and event-store interfaces
- Outbox-oriented publication flow
- Framework-neutral composition and testability

File:

`event_driven_api_patterns.py`

The example keeps event persistence and publication behind explicit contracts so
the same application boundary can later be connected to a database and message
broker.

---

## Day 68 — WebSocket Concepts

Day 68 introduces the backend boundaries needed for WebSocket-based real-time
applications.

Topics include:

- WebSocket connection lifecycle
- Connection ownership at the gateway layer
- Room-based connection tracking
- Broadcast and fan-out
- Authentication and authorization boundaries
- Isolating slow or failed connections
- Separating durable persistence from live delivery

File:

`websocket_concepts.py`

The example is framework-neutral and models the connection manager and message
boundary without requiring a concrete WebSocket framework.

---

## Day 69 — Pagination and Caching at Scale

Day 69 applies cursor pagination and bounded caching to a read-heavy backend.

Topics include:

- Stable cursor-based pagination
- Bounded page sizes
- Cache-aside reads
- Short TTLs
- Explicit cache keys
- First-page invalidation
- Cache failure fallback to durable storage
- Avoiding deep `OFFSET` scans
- Keeping cache policy separate from domain logic

File:

`pagination_caching_at_scale.py`

The example is framework-neutral and keeps the cache as an optimization rather
than the source of truth.

---

## Day 71 — HTTP and REST Interview Questions

Day 71 reviews HTTP request flow, method semantics, status codes, REST
constraints, error contracts, authentication versus authorization, API
compatibility, and idempotent writes.

Review artifact: `http_rest_interview.md`.

---

## Day 72 — Flask, Django, and FastAPI Interview Review

Day 72 compares the request lifecycle, routing, dependency patterns, validation,
testing, and deployment considerations across common Python web frameworks.

Review artifact: `framework_interview.md`.

Be prepared to explain why a framework fits a specific workload, how request
validation and error handling are implemented, and how tests isolate database
and external-service dependencies. Avoid claiming one framework is universally
faster or better without defining the workload and measurement method.

---

## Day 74 — Testing, Logging, and Security Interview Review

File: `testing_logging_security_interview.md`

The review covers unit/integration/end-to-end testing, deterministic tests, structured logging, logs vs metrics vs traces, secure secret handling, authorization, CI quality gates, and incident triage.

---

## Day 75 — Docker and Deployment Interview Review

Added `docker_deployment_interview.md` covering image/container fundamentals, configuration and secrets, health checks, migrations, deployment strategies, and production troubleshooting.

---

## Day 76 — API Design Interview Review

Added `api_design_interview.md` covering REST resource contracts, HTTP method semantics, validation, consistent errors, pagination, idempotency, compatibility, authorization, and observability.

---

## Day 78 — Build-a-REST-API Timed Exercise

Added `build_rest_api_timed_exercise.py`, a compact Flask CRUD API exercise with
request validation, consistent JSON errors, bounded pagination, health checks,
and explicit HTTP status codes. It uses in-memory storage and is not intended
as a production persistence layer.

---

## Day 79 — Backend Debugging Exercise

File: `backend_debugging_exercise.py`

A small task-store exercise for validating inputs, diagnosing missing records, maintaining identifiers, and testing status transitions. Run the module directly to execute its smoke tests.

---

## Day 81 — API Architecture Review

File: `api_architecture_review.py`

Practices endpoint contract validation and consistent success/error response envelopes with request correlation IDs. The module is framework-independent interview practice; the HTTP adapter remains responsible for status codes and transport concerns.

---

## Day 82 — Authentication and API Security Review

File: `auth_security_review.py`

Framework-independent smoke-tested exercises for authentication checks,
resource ownership/role authorization, and bounded pagination. These examples
support interview practice and are not a replacement for a maintained auth
library or a full application security review.

---

## Day 83 — Testing, Logging, and Metrics Review

`day83_testing_logging_metrics_review.py` provides a framework-independent
example for instrumenting backend operations.

It records request totals, server-error totals, status counts, and average
latency; emits structured completion events; and logs exceptions without
swallowing them. Process-local metrics are illustrative and should be replaced
or exported to a production metrics system in deployed services.

---

## Day 84 — Docker, CI/CD, and Deployment Review

`day84_docker_cicd_deployment_review.py` models basic deployment configuration validation and release gates for tests, image scanning, and configuration. It is framework-independent and does not deploy a service by itself.

---

## Day 86 — Security Hardening Review

`day86_security_hardening_review.py` demonstrates fail-safe production configuration checks, resource ownership checks, and client-safe error payloads. Integrate equivalent controls with the framework's authentication, authorization, logging, and exception-handling layers.
