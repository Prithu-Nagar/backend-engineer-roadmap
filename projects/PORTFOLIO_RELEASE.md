# Portfolio Release Audit

## Release scope

This audit reviews the eight project areas against the Phase 2 completion criteria: runnable MVP behavior, persistence where required, authorization, validation/failure handling, meaningful tests, reproducible setup, architecture, demo instructions, limitations, and honest status.

## Final project assessment

| Project | Evidence present in repository | Current assessment / honest status |
|---|---|---|
| Task Manager | Flask application factory and shared backend modules, SQLAlchemy models, Task Manager-only Alembic migrations and SQLite database path, JWT authentication, owner-aware CRUD, filtering/sorting/pagination routes, project tests and Dockerfile | Project-specific runner, dependencies, migration history, configuration, tests and repeatable API demo are documented. Local dependency installation and clean-environment acceptance remain unverified. **In progress** |
| URL Shortener | Project-local Django settings, `manage.py`, WSGI entry point, DRF serializers/ViewSet/router, migrations, persistent creation, redirect lifecycle, click analytics, scoped throttling, Docker files and tests | Project-specific dependencies, environment configuration, database lifecycle, server/API/demo instructions and limitations are documented. Local dependency installation and clean-environment migration/server acceptance remain unverified. **In progress** |
| Expense Tracker | Standalone FastAPI CRUD/reporting API, project-owned SQLAlchemy identity and expense schema, configured bearer-token owner scope, date/category filtering, pagination, isolated API/persistence/worker tests, SQLite demo, Dockerfile and Compose | Local API startup, health endpoint, database initialization, worker demo, and 27 project tests were verified during Day 3. Clean dependency installation, Docker/Compose, and PostgreSQL were not verified locally. **MVP implemented — clean-install acceptance pending** |
| RAG / Agent | Ingestion/chunking, deterministic local feature-hashing retrieval, OpenAI adapters, grounded citation checks, abstention, bounded tool registry, evaluation cases, offline demo and tests | 33 offline tests and the standalone retrieval demo passed. Grounded generation/abstention use deterministic provider doubles in tests; live embeddings/generation require credentials and remain unverified. **MVP verified — live provider unverified** |
| Rate Limiter | Injectable-clock in-process token bucket, atomic Redis Lua adapter, Flask middleware, API/demo entry points and deterministic adapter/concurrency tests | 24 token-bucket/Redis-adapter tests and the standalone demo passed. The full suite is blocked at Flask middleware test collection because Flask is unavailable; Redis adapter tests use an in-memory test double, and live Redis remains unverified. **In progress — middleware verification pending** |
| Notification System | Flask API, enqueue/worker abstraction, local provider, retry/backoff, idempotency, delivery status, deterministic demo and tests | Project-local dependencies and standalone setup/demo documentation added. Queue, notification state and provider are in-memory; no durable broker or external delivery provider is implemented. Local API tests could not run because Flask is unavailable. **MVP implemented — verification pending** |
| Chat Application | Authenticated room membership, SQLite-persisted messages/history, room-scoped WebSocket delivery, reconnect-safe client message IDs, integration tests and demo | Project-local Flask/WebSocket dependencies, database configuration, and standalone setup/demo documentation added. Single-process socket registry remains intentional; no multi-instance delivery. Local test collection could not run because Flask-Sock/simple-websocket are unavailable. **MVP implemented — verification pending** |
| News Feed | Authenticated registration/login, follow graph, post creation/retrieval, SQLite persistence, deterministic newest-first cursor pagination, integration tests and demo | Project-local Flask dependency and standalone setup/demo documentation added. No snapshot pagination, engagement ranking or distributed feed fan-out. Local tests were skipped because Flask is unavailable. **MVP implemented — verification pending** |

At the Day 1 baseline, the eight projects were intentionally not promoted to `Completed`: source and test presence, plus a green CI run, do not establish that every project can be independently installed, configured, started, tested, and demonstrated using only its README. The project-specific README completion work is sequenced across Days 2–5.
## Day 4 — RAG / Agent and Rate Limiter verification

The two Day 4 projects were inspected and their project READMEs were updated with project-local installation, configuration, run, test, demo, architecture, trade-off, and limitation instructions. Each now has a project-specific `requirements.txt`. No live provider or Redis service was available.

| Project / check | Result | Evidence / limitation |
|---|---|---|
| RAG / Agent: `python -m pytest -q` from `projects/rag-agent-prototype` | **Passed** | 33 passed. Includes ingestion, retrieval, evaluation, citation validation, bounded context, abstention, and bounded-tool tests. |
| RAG offline demo: `python demo.py` from `projects/rag-agent-prototype` | **Passed** | Printed retrieved sample passages with source IDs and explicitly labelled feature-hashing mode as offline. |
| RAG live OpenAI demo | **Not run** | Requires `OPENAI_API_KEY`, network access, and may incur provider charges. |
| Rate Limiter core: `python -m pytest tests/test_token_bucket.py tests/test_redis_token_bucket.py -q` from `projects/rate-limiter` | **Passed** | 24 passed. These deterministic tests cover in-process token bucket and Redis adapter behavior through an in-memory test double. |
| Rate Limiter full suite: `python -m pytest tests -q` from `projects/rate-limiter` | **Blocked at collection** | `tests/test_flask_middleware.py` requires Flask; Flask is declared in the project requirements but could not be installed because package-index DNS/network access was unavailable. |
| Rate Limiter deterministic demo: `python demo.py` from `projects/rate-limiter` | **Passed** | Three allowed requests, one rejected request with retry timing, then an allowed request after advancing the injected clock. |
| Rate Limiter Flask API startup / middleware acceptance | **Not run** | Flask was unavailable. Installing pinned project dependencies was blocked by package-index DNS/network failure. |
| Redis Lua integration against live Redis | **Not run** | Adapter tests use an atomic in-memory Redis test double; no live Redis server was available. |

The local runtime was Python 3.13.5. `pip install Flask==3.1.3` was attempted but failed because package-index DNS resolution was unavailable. Therefore the Rate Limiter is not promoted to verified completion until its Flask middleware acceptance path is run in an environment with the declared dependencies. The RAG offline MVP acceptance path is verified; the optional live provider path remains unverified.

## CI configuration and evidence

The default branch is `main`. The latest visible default-branch commit at the Day 1 baseline is `520d71226a8657b8e9c3d03512b45fca123f319d` (`chore(Ph2-Day-30): Finalize backend portfolio release and acceptance audit`).

The latest hosted GitHub Actions run is [CI #90](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/runs/46355299033), triggered by that commit on November 30, 2026. The run completed with **Success**: the `Lint and test` job completed in 58 seconds and the `Build Docker image` job completed in 31 seconds. The workflow provisions Python 3.12, installs the pinned requirements plus Ruff and pip-audit, runs the dependency audit and Ruff, executes all eight project test directories, and builds the Task Manager and Expense Tracker Docker images.

The run page displayed two non-failing deprecation warnings: `actions/checkout@v4` and `actions/setup-python@v5` target Node.js 20 and were forced to run on Node.js 24. No job failure was reported. Hosted CI success is verified from the run page; it is not a substitute for the Day 2–7 clean-environment independent-project walkthroughs.
## Local checks attempted

The archive was inspected in a Python 3.13.5 environment. Installing the pinned root dependency set was attempted with `python -m pip install -r python/requirements.txt`; the Day 2 project-specific dependency installation was also attempted with `python -m pip install -r projects/task-manager/requirements.txt -r projects/url-shortener/requirements.txt`. Both attempts were blocked because package-index DNS/network access was unavailable. The following are the actual independent project test commands and outcomes from this environment:

| Project / check | Result | Evidence / limitation |
|---|---|---|
| Task Manager: `cd projects/task-manager && python -m pytest -q tests` | **Blocked** | Three test modules failed collection because `flask` is not installed. |
| URL Shortener: `cd projects/url-shortener && python -m pytest -q tests` | **Blocked** | Test configuration failed to import `django`. |
| Expense Tracker: `cd projects/expense-tracker && python -m pytest tests -q` | **Passed (Day 3)** | 27 passed, including HTTP CRUD/reporting, auth/validation, persistence across app restarts, transaction rollback and worker failure/lifecycle tests. The Day 1 baseline had 16 passing persistence/worker tests. |
| RAG / Agent: `python -m pytest -q projects/rag-agent-prototype` | **Passed** | 33 passed. |
| Rate Limiter: `python -m pytest -q projects/rate-limiter/tests` | **Passed with skip** | 24 passed, 1 skipped. |
| Notification System: `python -m pytest -q projects/notification-service/tests` | **Passed with skip** | 8 passed, 1 skipped. |
| Chat Application: `python -m pytest -q projects/chat-application/tests` | **Blocked** | Test collection failed because `simple_websocket` is not installed. |
| News Feed: `python -m pytest -q projects/news-feed/tests` | **Skipped** | One module skipped because Flask is unavailable; pytest returned exit code 5 (no tests collected). |
| Expense Tracker database + worker demo | **Passed (Day 3)** | `python manage.py init-db` created a temporary SQLite database; `python demo.py` printed `Demo: 24.50` using the real in-process aggregation worker. |
| RAG offline demo | **Passed** | `python projects/rag-agent-prototype/demo.py` loaded local documents and printed attributed retrieval results; it correctly did not claim to generate an answer. |
| Rate Limiter demo | **Passed** | `python projects/rate-limiter/demo.py` showed three allowed requests, a rejected request, and a refill/allow decision. |
| Notification demo | **Passed** | `python projects/notification-service/demo.py` demonstrated duplicate suppression, retry, and final local `sent` status. |
| Python syntax compilation | **Passed** | `compileall` completed over the repository Python sources under Python 3.13.5. |
| Markdown relative-link scan | **Passed** | 202 Markdown files and 66 local relative links scanned; zero missing relative link targets. |
| Phase 1 structure audit | **Passed for presence/navigation** | Root README contains all 90 day headings; DSA, LeetCode, Python, Backend, SQL, System Design and GenAI directories contain learning artifacts. Content correctness remains subject to the roadmap's original day requirements. |
| Ruff: `python -m ruff check . --exclude .git --exclude .pytest_cache` | **Not run locally** | Ruff is not installed and cannot be installed because network access is unavailable. |
| Dependency audit: `python -m pip_audit -r python/requirements.txt` | **Not run locally** | pip-audit is not installed and cannot be installed because network access is unavailable. Hosted CI #90 succeeded. |
| Docker image builds / Compose | **Not run locally** | Docker CLI is not installed in this environment. Hosted CI #90 Docker build job succeeded for the configured Task Manager and Expense Tracker images. |
| Live Redis / OpenAI provider checks | **Not run** | No live service/credentials were supplied; these are optional external integration paths. |

Local test collection failures are environment dependency blockers, not evidence of application test failures. Day 2 Python syntax compilation for the changed backend/project modules and a Markdown fence/local-link scan of the five affected documentation files passed. Application startup and API demos could not be executed because Flask and Django were unavailable; Docker, Ruff, and pip-audit were also unavailable locally. Conversely, hosted CI success does not prove independent project setup or live external integrations.

## Repository hygiene findings

- `.gitignore` excludes Python bytecode, virtual environments, pytest/Ruff caches, coverage output, build artifacts and local IDE files.
- The supplied ZIP contains generated `__pycache__`/`.pyc`, `.pytest_cache` and `.coverage` artifacts (436 bytecode/cache entries, 8 test/lint-cache entries and one coverage file). No `.env` or local SQLite/database files were found in the archive. The archive does not preserve Git's tracked/untracked distinction, so it cannot prove whether any ignored artifact was committed; none of these generated files belongs in a Day 1 deliverable or future commit.
- The workflow includes all eight project test directories, plus Ruff, pip-audit and the configured Docker builds. The latest hosted run is green (see CI #90 above).
- Root and project README status tables describe the implemented Task Manager and URL Shortener functionality accurately while retaining `In progress` until their README-based setup, tests, and demos can be executed in a dependency-complete environment. Chat and News Feed wording no longer incorrectly says their tests have not run; hosted CI #90 executed the suites.
- Phase 1 structure is present: 90 day headings and the expected DSA, LeetCode, Python, Backend, SQL, System Design and GenAI folders were found. The Markdown relative-link scan found no missing local targets.
- The uploaded archive does not contain `.git`; the exact default-branch commit is therefore taken from the public GitHub repository and cannot be cryptographically compared byte-for-byte with the ZIP in this environment.

## Day 3 — Expense Tracker verification

- Added an independently configured FastAPI application and command entry point; the API uses a project-owned `users` table and does not depend on Task Manager's database or model imports.
- Added a project-local dependency manifest and safe `.env.example`; documented SQLite bootstrap, bearer-token configuration, API routes, tests, repeatable demos, architecture, and limitations.
- Verified the documented project-local test command: **27 passed**.
- Verified `python manage.py init-db`, `python demo.py`, and the actual `python manage.py serve` command; the running server returned `200 OK` from `/health` and shut down cleanly.
- Docker/Compose, Ruff, pip-audit, PostgreSQL, and a fresh dependency installation were not run locally because the tools/package access were unavailable.

- The uploaded repository ZIP also contained 439 `.pyc` files, 45 `__pycache__` directories, 14 `.pytest_cache` entries, and four coverage artifacts (`.coverage` plus three XML reports). No local SQLite/database files or real `.env` files were present. The existing `.gitignore` already excludes these generated artifacts; none is included in the Day 3 deliverables. Tracked-artifact cleanup remains part of Day 6.

## Day 5 — Notification, Chat, and News Feed hardening

- Added project-local `requirements.txt` and `requirements-dev.txt` files so each Day 5 application declares its own runtime and test dependencies rather than relying on the root requirements file.
- Replaced the Notification Service's LLD-only README with an implementation-aligned guide covering its Flask API, in-memory queue/store/provider, worker retries, idempotency, demo, tests, and non-durable limitations.
- Expanded Chat and News Feed READMEs with independent installation, configuration, database lifecycle, exact run/test commands, API/WebSocket workflows, repeatable demos, design trade-offs, and limitations.
- Updated Chat and News Feed SQLite connection setup to create parent directories for configured database paths.
- Kept all three project statuses at **MVP implemented — verification pending** rather than marking them complete: package-index network access was unavailable, preventing installation of Flask/Flask-Sock/simple-websocket in the verification environment.
- Verification: Notification worker tests **8 passed**; the Notification API test module was skipped because Flask is unavailable. Notification demo **passed**. News Feed test module was skipped because Flask is unavailable (pytest exit 5/no tests collected). Chat tests could not collect because `simple_websocket` is unavailable. Python compilation of all three project trees **passed**.
- Ruff, pip-audit, Docker, and live external integrations were not run; those are outside the Day 5 project-local verification path or unavailable in this environment.

## Architecture and demo map

- Task Manager — [project README](task-manager/README.md)
- URL Shortener — [design document](url-shortener/design_document.md)
- Expense Tracker — [architecture](expense-tracker/ARCHITECTURE.md)
- RAG / Agent — [project README and component architecture](rag-agent-prototype/README.md)
- Rate Limiter — [design pseudocode](rate-limiter/design_pseudocode.md)
- Notification System — [system design](notification-service/notification_system_design.md)
- Chat Application — [architecture](chat-application/architecture.md)
- News Feed — [architecture](news-feed/architecture.md)

## Acceptance decision

**Day 1 baseline: NOT READY for final portfolio release.** The default-branch CI run is green and the repository contains the expected Phase 1 structure and all eight Phase 2 project directories. However, Day 1 has not established README-only independent install/configure/database/start/test/demo acceptance for all projects. Local execution of three project test suites was blocked by unavailable dependencies and the News Feed suite was skipped because Flask was unavailable; the four runnable suites produced 81 passes and 2 skips combined. Several project READMEs still need targeted completion during their assigned sprint days, and live Redis/OpenAI integrations remain unverified. These are documented follow-up items, not claims that the hosted CI run failed.
