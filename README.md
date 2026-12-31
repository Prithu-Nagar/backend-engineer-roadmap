# Backend Engineer Roadmap

![CI](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/workflows/ci.yml/badge.svg)

A structured roadmap to become a Backend Engineer through consistent
learning, hands-on coding, and project-based development.

This repository documents my journey towards becoming an interview-ready
Backend Engineer. It combines Data Structures & Algorithms, Python,
Backend Development, SQL, System Design, Generative AI, and practical
projects into a single organized learning repository.

The primary objective is not just to study these topics, but to
implement them with clean, well-documented code while maintaining a
repository that demonstrates continuous learning and practical
problem-solving.

## Architecture Overview

```mermaid
graph TB
    %% Core learning areas
    subgraph Learning["Phase 1: Learning Foundations"]
        DSA[Data Structures & Algorithms]
        Python[Python Fundamentals]
        Backend[Backend Development]
        SQL[SQL & Databases]
        SystemDesign[System Design]
        GenAI[Generative AI]
    end

    %% Project portfolio
    subgraph Portfolio["Phase 2: Portfolio Projects"]
        TM[Task Manager REST API]
        US[URL Shortener]
        ET[Expense Tracker]
        RAG[RAG / Agent Prototype]
        RL[Rate Limiter]
        NS[Notification System]
        CR[Chatty Rooms]
        NF[News Feed]
        Auth[Authentication API]
        Blog[Blog API]
        Jobs[Background Job Processing]
    end

    %% Shared infrastructure
    subgraph Shared["Shared Infrastructure"]
        BackendModules[backend/ shared modules]
        Migrations[alembic/ migrations]
        CI[GitHub Actions CI]
        Docker[Multi-container Docker]
    end

    %% Connections
    DSA --> Python
    Python --> Backend
    Backend --> SystemDesign
    SystemDesign --> GenAI
    GenAI --> Portfolio

    BackendModules --> TM
    BackendModules --> US
    BackendModules --> ET
    BackendModules --> RAG
    BackendModules --> RL
    BackendModules --> NS
    BackendModules --> CR
    BackendModules --> NF
    Migrations --> TM
    Migrations --> ET
    CI --> Portfolio
    Docker --> Portfolio
```

---

## Getting started

This repository is a learning and portfolio monorepo, not a single application.
There is no root-wide virtual environment or dependency installation to run.
Each Phase 2 project owns its dependency manifest, configuration, database
lifecycle, startup command, tests, and demonstration instructions.

```bash
git clone https://github.com/Prithu-Nagar/backend-engineer-roadmap.git
cd backend-engineer-roadmap
```

To run a project, open its entry in the [project index](projects/README.md),
change into that project's directory, and follow only its README. Do not reuse
another project's virtual environment or local database. The Phase 1 learning
materials are organized under `dsa/`, `leetcode/`, `python-fundamentals/`,
`backend/` (with `backend/flask/` and `backend/fastapi/`), `authentication/`,
`testing/`, `databases/`, `system-design/`, `ai-engineering/`,
`distributed-systems/`, `docker/`, `deployment/`, and
`interview-preparation/`.

---

## Repository Goals

- Strengthen problem-solving using Data Structures & Algorithms.
- Master Python for backend development.
- Learn backend development with Flask, Django/DRF, and FastAPI.
- Build strong SQL fundamentals.
- Understand core System Design concepts.
- Explore Generative AI fundamentals.
- Develop a production-style backend project incrementally.

---

## Learning Progress

### Data Structures & Algorithms
- ✅ Arrays
- ✅ Strings
- ✅ Linked List
- ✅ Stack
- ✅ Queue
- ✅ Binary Search
- ✅ Binary Trees
- ✅ Binary Search Trees
- ✅ Heap
- ✅ Graph
- ✅ Shortest Path / Dijkstra
- ✅ Dynamic Programming
- ✅ 1D DP
- ✅ 2D DP
- ✅ Intervals
- ✅ Greedy Algorithms
- ✅ Prefix Sums / Difference Arrays

---

### Python
- ✅ Iterables & Iterators
- ✅ `enumerate()`
- ✅ `zip()`
- ✅ List Comprehensions
- ✅ Dictionary Comprehensions
- ✅ Functions
- ✅ `*args` & `**kwargs`
- ✅ Variable Scope (LEGB)
- ✅ Lambda Functions
- ✅ First-Class Functions
- ✅ Higher-Order Functions
- ✅ Nested Functions
- ✅ Closures
- ✅ Decorators
- ✅ Generators
- ✅ Exception Handling
- ✅ Context Managers
- ✅ Threading
- ✅ Multiprocessing
- ✅ AsyncIO
- ✅ Type Hints
- ✅ Dataclasses
- ✅ OOP Design
- ✅ Composition vs Inheritance
- ✅ SOLID Principles
- ✅ Packaging & Virtual Environments
- ✅ Dependency Management
- ✅ FastAPI Typing & Pydantic Models
- ✅ Async Testing & Mocks

---

### Backend
- ✅ HTTP Fundamentals
- ✅ Flask Basics
- ✅ Flask Routing
- ✅ REST APIs
- ✅ Flask Blueprints
- ✅ Request & Response Handling
- ✅ Error Handling
- ✅ Authentication Fundamentals
- ✅ Authorization
- ✅ JWT
- ✅ Logging
- ✅ Testing
- ✅ API Documentation
- ✅ OpenAPI / Swagger
- ✅ Django
- ✅ Django REST Framework
- ✅ FastAPI
- ✅ FastAPI API Testing
- ✅ Job Scheduling
- ✅ Docker
- ✅ Docker Compose (learning and deployment exercises)
- ✅ Deployment concepts and deployment-readiness exercises

---

### SQL
- ✅ SQL Basics
- ✅ Joins
- ✅ Aggregate Functions
- ✅ Subqueries
- ✅ Common Table Expressions (CTEs)
- ✅ Window Functions
- ✅ Indexes
- ✅ Query Optimization
- ✅ Django/relational database indexing
- ✅ Transactions
- ✅ Constraints
- ✅ Database Normalization
- ✅ PostgreSQL JSON / JSONB
- ✅ Database Migration Strategy
- ✅ Database Partitioning

---

### System Design
- ✅ Monolith vs Microservices
- ✅ Reverse Proxy
- ✅ Load Balancing
- ✅ Caching
- ✅ Database Scaling
- ✅ Redis
- ✅ Authentication & Authorization
- ✅ API Gateway
- ✅ Rate Limiting
- ✅ Idempotency
- ✅ Idempotency Keys
- ✅ Duplicate Request Handling
- ✅ Service Communication
- ✅ Message Queue Semantics
- ✅ Event-Driven Architecture
- ✅ Schema Evolution & Backward Compatibility
- ✅ Database Partitioning / Sharding
- ✅ Kafka concepts and event-driven design (no live broker deployment claimed)

---

### Generative AI
- ✅ Prompt Engineering
- ✅ Prompt Chaining
- ✅ Prompt Templates
- ✅ Tokens & Tokenization
- ✅ Embeddings
- ✅ Vector Databases
- ✅ Retrieval-Augmented Generation (RAG)
- ✅ RAG Evaluation
- ✅ Tool Integration
- ✅ LangChain
- ✅ AI Agents
- ✅ LangChain + FastAPI Integration
- ✅ Model Context Protocol fundamentals and client/server flow

---

## Projects

The repository contains eight scoped backend portfolio projects. The current
implementation status and honest MVP boundaries are tracked in
[`projects/README.md`](projects/README.md) and the
[portfolio release audit](projects/PORTFOLIO_RELEASE.md).

| Project | Implementation | Status |
|---|---|---|
| [Task Manager REST API](projects/task-manager/README.md) | Flask API with JWT authentication, owner-scoped CRUD, validation, filtering, sorting, pagination, project-local migrations and tests | MVP verified; live PostgreSQL checked |
| [URL Shortener](projects/url-shortener/README.md) | Django/DRF URL creation and redirect lifecycle, persistence, click analytics, scoped throttling, migrations and tests; FastAPI comparison is separate | MVP verified; live Redis cache checked |
| [Expense Tracker](projects/expense-tracker/README.md) | Standalone FastAPI CRUD/reporting API, project-owned SQLite bootstrap, configured bearer-token owner scope, isolated tests and worker demo | MVP verified; live PostgreSQL checked |
| [RAG / Agent Prototype](projects/rag-agent-prototype/README.md) | Offline ingestion/retrieval, grounded-generation and abstention tests, bounded tools and retrieval evaluation | Offline MVP verified — live OpenAI path is a documented opt-in (`OPENAI_API_KEY`), not part of acceptance |
| [Rate Limiter](projects/rate-limiter/README.md) | In-process token bucket, Redis Lua adapter, Flask middleware and deterministic adapter tests | MVP verified; live Redis concurrency checked |
| [Notification System](projects/notification-service/README.md) | Flask API/worker workflow, local provider, retries, delivery status and idempotency | MVP verified — queue/state/provider intentionally in-memory (durable broker out of scope) |
| [Chatty Rooms](projects/chatty-rooms/README.md) | Authenticated rooms, SQLite history, WebSocket messaging and reconnect-safe IDs | MVP verified (single-process socket registry, intentional) |
| [News Feed](projects/news-feed/README.md) | Authenticated users/follows/posts, SQLite persistence and cursor-paginated feed | MVP verified |

See the [project index](projects/README.md), [portfolio architecture map](projects/PORTFOLIO_RELEASE.md#architecture-and-demo-map), and [resume pack](projects/RESUME_PACK.md). “MVP verified” describes the acceptance decision recorded in the release audit, not a claim of production hardening. The [portfolio release audit](projects/PORTFOLIO_RELEASE.md) — final decision **READY** — records the evidence: clean-clone CI on Python 3.12 and 3.14, 236 project tests, live Redis and live PostgreSQL checks, with each project's honest limitation noted above. The [Day 7 audit section](projects/PORTFOLIO_RELEASE.md#day-7-final-acceptance) is kept as the historical record of what was still pending at that time; it is superseded by the release decision.

---

## Repository Structure

```
backend-engineer-roadmap/
├── .github/workflows/ci.yml           # GitHub Actions CI/CD
├── backend/                           # Shared Flask/FastAPI modules
│   ├── flask/                         # Flask-specific modules
│   └── fastapi/                       # FastAPI-specific modules
├── dsa/                               # Data Structures & Algorithms
├── leetcode/                          # LeetCode practice
├── python-fundamentals/               # Python learning
├── authentication/                    # Auth concepts
├── testing/                           # Testing concepts
├── databases/                         # SQL learning
├── system-design/                     # System design concepts
├── ai-engineering/                    # Generative AI
├── distributed-systems/               # Distributed systems
├── docker/                            # Docker learning
├── deployment/                        # Deployment concepts
├── interview-preparation/             # Interview prep
├── projects/                          # Portfolio projects
│   ├── task-manager/                  # Flask REST API
│   ├── url-shortener/                 # Django/DRF
│   ├── expense-tracker/               # FastAPI
│   ├── rag-agent-prototype/           # RAG / Agent
│   ├── rate-limiter/                  # Rate limiting
│   ├── notification-service/          # Notifications
│   ├── chatty-rooms/                  # WebSocket chat
│   └── news-feed/                     # News feed
├── alembic/                           # Shared migrations (Task Manager, Expense Tracker)
├── docker-compose.yml                 # Root compose validation
├── .dockerignore                      # Docker build context
├── requirements.txt                   # Root dev dependencies
├── PROMPTS.md                         # Prompt tracking
├── README.md                          # This file
├── CONTRIBUTING.md                    # Contribution guidelines
├── LICENSE                            # MIT License
├── SECURITY.md                        # Security policy
├── CHANGELOG.md                       # Release notes
└── .env.example                       # Environment template
```

---

## Prerequisites

- **Python 3.12 or newer** (the Docker images use Python 3.12)
- **Git** for version control
- **Docker** for containerized deployments
- **PostgreSQL** (optional, for live database verification)
- **Redis** (optional, for live cache verification)

---

## Installation Instructions

### Learning Materials (Phase 1)

Each learning directory contains its own setup instructions. Most are standalone Python scripts or notebooks.

```bash
# Example: run a Python fundamentals script
cd python-fundamentals
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python script.py
```

### Portfolio Projects (Phase 2)

Each project is independently installable and runnable:

```bash
# Clone the repository
git clone https://github.com/Prithu-Nagar/backend-engineer-roadmap.git
cd backend-engineer-roadmap

# Navigate to a specific project
cd projects/task-manager

# Create virtual environment
python3.12 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database (if applicable)
python manage.py init-db

# Run tests
python -m pytest -q

# Run demo/server
python manage.py serve  # or python demo.py
```

---

## Environment Configuration

Each project includes a `.env.example` file in its directory. Copy it to `.env` and adjust values:

```bash
cp .env.example .env
# Edit .env with your configuration
```

Common environment variables:
- `APP_ENV`: development | testing | production
- `DEBUG`: true | false
- `SECRET_KEY`: random string for JWT signing
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `OPENAI_API_KEY`: for RAG live provider (optional, opt-in)

---

## Database Setup

Projects with persistence use project-local Alembic migrations:

```bash
# Task Manager (SQLite by default, PostgreSQL optional)
cd projects/task-manager
python manage.py init-db  # creates SQLite DB or applies migrations

# Expense Tracker
cd projects/expense-tracker
python manage.py init-db  # creates SQLite DB or applies migrations
```

---

## Running the Application

### Development Server

```bash
cd projects/<project-name>
python manage.py serve
```

### Docker Container

```bash
# Build from repository root
docker build -f projects/task-manager/Dockerfile -t task-manager-api .

# Run
docker run --rm -p 5000:5000 task-manager-api
```

### Health Checks

Most projects expose `/health` or `/health/live` endpoints for container orchestration.

---

## API Documentation

Each project documents its API contract in its respective README. Key patterns:

- **Task Manager**: `/api/tasks` (CRUD with pagination, filtering, sorting)
- **URL Shortener**: `/api/shorten`, `/api/expand/<code>`, `/api/analytics/<code>`
- **Expense Tracker**: `/api/expenses`, `/api/reports`
- **RAG / Agent**: `/api/ingest`, `/api/query`, `/api/evaluate`
- **Rate Limiter**: `/api/rate-limit`, `/api/stats`
- **Notification System**: `/api/notifications`, `/api/send`
- **Chatty Rooms**: WebSocket `/ws/rooms/<id>`, REST `/api/rooms`
- **News Feed**: `/api/posts`, `/api/follows`, `/api/feed`

OpenAPI/Swagger documentation is available in projects that enable it (Flask with Flasgger, FastAPI auto-generated).

---

## Example Requests and Responses

### Task Manager - Create Task

```http
POST /api/tasks HTTP/1.1
Host: localhost:5000
Authorization: Bearer <jwt-token>
Content-Type: application/json

{
  "title": "Complete backend roadmap",
  "description": "Finish all 8 portfolio projects",
  "due_date": "2026-12-31T23:59:59Z",
  "priority": "high"
}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 123,
  "title": "Complete backend roadmap",
  "description": "Finish all 8 portfolio projects",
  "due_date": "2026-12-31T23:59:59Z",
  "priority": "high",
  "status": "pending",
  "owner_id": 42,
  "created_at": "2026-12-28T10:00:00Z",
  "updated_at": "2026-12-28T10:00:00Z"
}
```

### URL Shortener - Create Short URL

```http
POST /api/shorten HTTP/1.1
Host: localhost:8000
Authorization: Bearer <jwt-token>
Content-Type: application/json

{
  "original_url": "https://example.com/very/long/url",
  "expires_at": "2027-01-01T00:00:00Z"
}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "short_code": "aB3xYz",
  "original_url": "https://example.com/very/long/url",
  "expires_at": "2027-01-01T00:00:00Z",
  "created_at": "2026-12-28T10:00:00Z",
  "click_count": 0
}
```

---

## Testing Instructions

### Project-level Tests

```bash
cd projects/<project-name>
python -m pytest -q  # standard run
python -m pytest --cov=. --cov-report=term-missing  # with coverage
```

### Repository-level CI

The GitHub Actions workflow runs on every push and pull request:

```yaml
# .github/workflows/ci.yml
# - Test matrix: 8 projects × Python 3.12/3.14
# - Lint: Ruff
# - Security: pip-audit
# - Docker: Build validation
```

---

## Docker Instructions

### Multi-stage Builds

Each project includes a Dockerfile with multi-stage builds:

```dockerfile
# Example from Task Manager
FROM python:3.12-slim AS builder
# Install dependencies
FROM python:3.12-slim AS production
# Copy built artifacts, run migrations, start Gunicorn
```

### Docker Compose

Some projects include `docker-compose.yml` for local development with PostgreSQL/Redis:

```bash
cd projects/expense-tracker
docker compose up -d
```

### Health Checks

Docker images include health checks:
- Task Manager: `/health/live`
- URL Shortener: `/health`
- Expense Tracker: `/health`

---

## Deployment Guide

### Container Deployment

```bash
# Build and push to registry
docker build -f projects/task-manager/Dockerfile -t registry.example.com/task-manager:latest .
docker push registry.example.com/task-manager:latest

# Deploy with Kubernetes/ECS/Docker Swarm
# Ensure environment variables are configured:
# - SECRET_KEY
# - DATABASE_URL
# - REDIS_URL
# - APP_ENV=production
# - DEBUG=false
```

### Environment Requirements

- **Single-worker deployment** recommended for in-memory rate limiter and notification system
- **Reverse proxy** (NGINX/Traefik) for TLS termination and HTTP headers
- **Load balancer** for horizontal scaling
- **Database backups** for PostgreSQL
- **Redis persistence** for rate limiter state

---

## Performance Information

No production performance benchmarks have been measured. All projects are local MVPs with:
- In-memory SQLite for most projects
- In-memory rate limiter storage (single-worker)
- In-memory notification queue
- Single-process WebSocket registry (Chatty Rooms)

---

## Known Limitations

| Project | Limitation |
|---------|------------|
| **Task Manager** | Project-local migrations, no distributed caching |
| **URL Shortener** | Django/DRF stack, Redis cache required for production |
| **Expense Tracker** | Single-owner token model, no public budget/category routes |
| **RAG / Agent** | Live OpenAI path is opt-in, offline path uses feature hashing |
| **Rate Limiter** | In-process token bucket fallback, Redis required for multi-worker |
| **Notification System** | In-memory queue/provider (durable broker out of scope) |
| **Chatty Rooms** | Single-process socket registry (does not scale across workers) |
| **News Feed** | Cursor pagination deterministic, not snapshot-isolated |

---

## Future Roadmap

- [ ] Complete remaining Phase 2 projects documentation
- [ ] Add load testing benchmarks for critical paths
- [ ] Implement distributed notification broker option
- [ ] Add multi-worker WebSocket scaling (Redis Pub/Sub)
- [ ] Expand RAG live provider evaluation
- [ ] Add distributed tracing (OpenTelemetry)
- [ ] Implement API versioning strategy
- [ ] Add database sharding experiments

---

## Contributing Guidelines

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

### Quick Summary

1. **Fork** the repository
2. **Clone** your fork locally
3. **Create** a feature branch: `git checkout -b feature/your-feature`
4. **Make** changes, ensuring tests pass
5. **Commit** with descriptive messages
6. **Push** to your fork
7. **Open** a pull request

### Coding Standards

- Follow PEP 8 and use [Ruff](https://docs.astral.sh/ruff/) for linting
- Use type hints for all public functions
- Write tests for new functionality
- Update documentation when changing behavior
- Keep commits atomic and focused

### Pull Request Process

1. Update README.md if needed
2. Update version in CHANGELOG.md
3. Ensure CI passes (GitHub Actions)
4. Maintainers review and merge

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Security Policy

See [SECURITY.md](SECURITY.md) for vulnerability reporting procedures and supported versions.

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for release notes.

---
*Last updated: 2026-12-28*