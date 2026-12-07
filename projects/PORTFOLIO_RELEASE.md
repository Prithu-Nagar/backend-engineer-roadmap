# Portfolio Release Audit

## Release scope

This audit reviews the eight project areas against the Phase 2 completion criteria: runnable MVP behavior, persistence where required, authorization, validation/failure handling, meaningful tests, reproducible setup, architecture, demo instructions, limitations, and honest status.

## Final project assessment

| Project | Evidence present in repository | Current assessment / honest status |
|---|---|---|
| Task Manager | Flask application factory and shared backend modules, SQLAlchemy models, Task Manager-only Alembic migrations and SQLite database path, JWT authentication, owner-aware CRUD, filtering/sorting/pagination routes, project tests and Dockerfile | Current local run: **87 passed** (77% coverage) with no ResourceWarnings after fixture cleanup. Clean install and independent startup/demo remain unverified. **MVP implemented — clean-clone acceptance pending** |
| URL Shortener | Project-local Django settings, `manage.py`, WSGI entry point, DRF serializers/ViewSet/router, migrations, persistent creation, redirect lifecycle, click analytics, scoped throttling, Docker files and tests | Current local run: **23 passed** (84% coverage). Clean install and independent startup/demo remain unverified. **MVP implemented — clean-clone acceptance pending** |
| Expense Tracker | Standalone FastAPI CRUD/reporting API, project-owned SQLAlchemy identity and expense schema, configured bearer-token owner scope, date/category filtering, pagination, isolated API/persistence/worker tests, SQLite demo, Dockerfile and Compose | Current local run: **33 tests passed**. Clean dependency installation, Docker/Compose, and PostgreSQL were not verified locally. **Local MVP verified — clean-install acceptance pending** |
| RAG / Agent | Ingestion/chunking, deterministic local feature-hashing retrieval, OpenAI adapters, grounded citation checks, abstention, bounded tool registry, evaluation cases, offline demo and tests | Current local run: **33 tests passed**. Grounded generation/abstention use deterministic provider doubles in tests; live embeddings/generation require credentials and remain unverified. **Offline MVP verified — clean-clone install/live provider unverified** |
| Rate Limiter | Injectable-clock in-process token bucket, atomic Redis Lua adapter, Flask middleware, API/demo entry points and deterministic adapter/concurrency tests | Current local run: **27 tests passed**, including Flask middleware. Redis tests use an in-memory test double; clean installation and live Redis remain unverified. **Core limiter verified — clean-clone install/live Redis pending** |
| Notification System | Flask API, enqueue/worker abstraction, local provider, retry/backoff, idempotency, delivery status, deterministic demo and tests | Current local run: **9 tests passed**. Queue, notification state and provider are in-memory; no durable broker or external delivery provider is implemented. **MVP implemented — clean-clone install/API walkthrough pending** |
| Chat Application | Authenticated room membership, SQLite-persisted messages/history, room-scoped WebSocket delivery, reconnect-safe client message IDs, integration tests and demo | Current local run: **17 tests passed**. Independent clean install and WebSocket startup/demo remain unverified; the single-process socket registry is intentional. **MVP implemented — clean-clone install/WebSocket walkthrough pending** |
| News Feed | Authenticated registration/login, follow graph, post creation/retrieval, SQLite persistence, deterministic newest-first cursor pagination, integration tests and demo | Current local run: **11 tests passed** (95% coverage). Clean installation and independent API startup/demo remain unverified. **MVP implemented — clean-clone install/API walkthrough pending** |

These eight test suites ran under the existing shared Python 3.14.6 environment; project-by-project clean dependency installation and README walkthroughs remain unverified. The current workflow also targets Python 3.12, which was not available locally.

## Latest local CI-equivalent verification — 2026-12-07

| Check | Result |
|---|---|
| Eight project pytest suites | **Passed**; per-project counts are listed above. |
| Coverage reports | **Passed**; Task Manager 77%, URL Shortener 84%, News Feed 95%. The workflow reports coverage but sets no minimum threshold. |
| Ruff: `ruff check . --exclude .git --exclude .pytest_cache` | **Passed**. |
| Pre-commit: `pre-commit run --all-files` | **Passed**. |
| Dependency consistency: `python -m pip check` | **Passed**; no broken requirements. The local virtual environment emitted a non-blocking invalid `~uff` distribution warning. |
| Dependency audit: all 10 CI requirement manifests | **Passed**; pip-audit reported no known vulnerabilities. |
| Python syntax: `python -m compileall -q backend dsa genai leetcode migrations projects python` | **Passed**. |
| Edited Markdown files | **Passed**; 60 relative links resolve and all fenced code blocks are balanced. |
| Whitespace: `git diff --check` | **Passed**. |

The test and coverage results use already-installed dependencies and do not substitute for clean installs. Docker was intentionally excluded from this requested verification; Python 3.12 and hosted GitHub Actions were unavailable locally.

At the Day 1 baseline, the eight projects were intentionally not promoted to `Completed`: source and test presence, plus a green CI run, do not establish that every project can be independently installed, configured, started, tested, and demonstrated using only its README. The project-specific README completion work is sequenced across Days 2–5. The historical checks below preserve earlier environment-specific results; use the latest verification section above for current test and lint results.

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

The public repository default branch is `main`. The latest visible hosted run is [CI #96](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/runs/47478670635), triggered by commit `d8b7eec`. GitHub reports the run as **Success**; its run page shows the Docker build job succeeded in 26 seconds. The run page also reports Node.js 20 deprecation warnings for the action versions used by that run.

Important scope distinction: the workflow file at commit `d8b7eec` is not the same as the current `main` workflow file in the uploaded snapshot. At `d8b7eec`, the workflow used `actions/checkout@v4` / `actions/setup-python@v5`, a shared dependency installation, a consolidated test job, and a Task Manager/Expense Tracker image build. The current `main` workflow uses `actions/checkout@v7` / `actions/setup-python@v7`, installs each project's declared requirements in its own matrix entry, adds a separate Ruff/pip-audit job, validates Compose, and builds three project images. I could not verify a hosted run of this newer workflow from the available run history. Therefore CI #96 is genuine historical green evidence, but it is **not proof that the current workflow or current uploaded snapshot passed all its newly configured gates**.

The latest workflow source is available at [`.github/workflows/ci.yml`](https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/.github/workflows/ci.yml). A new default-branch run is required to verify the current matrix, quality, audit, Compose, and build steps.

## Historical local checks attempted

The uploaded snapshot was inspected in a Python 3.13.5 environment. A fresh `git clone --depth 1 https://github.com/Prithu-Nagar/backend-engineer-roadmap.git` attempt failed because this environment could not resolve `github.com`. Separate project virtual environments were created where possible, but dependency installation was blocked because the package index could not be resolved. The following independent project test commands were executed against the extracted snapshot:

| Project / check | Result | Evidence / limitation |
|---|---|---|
| Task Manager: `cd projects/task-manager && python -m pytest -q tests` | **Blocked** | Three test modules failed collection because `flask` is not installed. |
| URL Shortener: `cd projects/url-shortener && python -m pytest -q tests` | **Blocked** | Test configuration failed to import `django`. |
| Expense Tracker: `cd projects/expense-tracker && python -m pytest tests -q` | **Passed (Day 3)** | 27 passed, including HTTP CRUD/reporting, auth/validation, persistence across app restarts, transaction rollback and worker failure/lifecycle tests. The Day 1 baseline had 16 passing persistence/worker tests. |
| RAG / Agent: `python -m pytest -q projects/rag-agent-prototype` | **Passed** | 33 passed. |
| Rate Limiter: `python -m pytest -q tests` from `projects/rate-limiter` | **Blocked at collection** | Flask is unavailable. The isolated core command `python -m pytest -q tests/test_token_bucket.py tests/test_redis_token_bucket.py` passed **24 tests**. |
| Notification System: `python -m pytest -q projects/notification-service/tests` | **Passed with skip** | 8 passed, 1 skipped. |
| Chat Application: `python -m pytest -q projects/chat-application/tests` | **Blocked** | Test collection failed because `simple_websocket` is not installed. |
| News Feed: `python -m pytest -q` from `projects/news-feed` | **Skipped / no tests collected** | One module skipped because Flask is unavailable; pytest returned exit code 5. |
| Expense Tracker database + worker demo | **Passed (Day 3)** | `python manage.py init-db` created a temporary SQLite database; `python demo.py` printed `Demo: 24.50` using the real in-process aggregation worker. |
| RAG offline demo | **Passed** | `python projects/rag-agent-prototype/demo.py` loaded local documents and printed attributed retrieval results; it correctly did not claim to generate an answer. |
| Rate Limiter demo | **Passed** | `python projects/rate-limiter/demo.py` showed three allowed requests, a rejected request, and a refill/allow decision. |
| Notification demo | **Passed** | `python projects/notification-service/demo.py` demonstrated duplicate suppression, retry, and final local `sent` status. |
| Python syntax compilation | **Passed** | `compileall` completed over the repository Python sources under Python 3.13.5. |
| Markdown relative-link scan | **Passed** | 202 Markdown files and 68 local relative links scanned after the Day 7 documentation updates; zero missing relative link targets. |
| Phase 1 structure audit | **Passed for presence/navigation** | Root README contains all 90 day headings; DSA, LeetCode, Python, Backend, SQL, System Design and GenAI directories contain learning artifacts. Content correctness remains subject to the roadmap's original day requirements. |
| Ruff: `python -m ruff check . --exclude .git --exclude .pytest_cache` | **Not run locally** | Ruff is not installed and cannot be installed because network access is unavailable. |
| Dependency audit: `python -m pip_audit -r python/requirements.txt` | **Not run locally** | pip-audit is not installed and cannot be installed because network access is unavailable. The historical hosted CI #96 succeeded on commit `d8b7eec`; the current-main workflow version remains unverified. |
| Docker image builds / Compose | **Not run locally** | Docker CLI is not installed in this environment. Historical hosted CI #96 Docker build job succeeded for the Task Manager and Expense Tracker images; it predates the current Compose/build workflow. |
| Live Redis / OpenAI provider checks | **Not run** | No live service/credentials were supplied; these are optional external integration paths. |

Local test collection failures are environment dependency blockers, not evidence of application test failures. Day 2 Python syntax compilation for the changed backend/project modules and a Markdown fence/local-link scan of the five affected documentation files passed. Application startup and API demos could not be executed because Flask and Django were unavailable; Docker, Ruff, and pip-audit were also unavailable locally. Conversely, hosted CI success does not prove independent project setup or live external integrations.

## Repository hygiene findings

- `.gitignore` excludes Python bytecode, virtual environments, pytest/Ruff caches, coverage output, build artifacts and local IDE files.
- The supplied ZIP contains 441 `.pyc` files, 45 `__pycache__` directories, 14 `.pytest_cache` entries, and four coverage artifacts (`.coverage` plus three XML reports). No real `.env` or local database file was found in the ZIP. The archive does not preserve Git's tracked/untracked distinction, so it cannot prove whether any ignored artifact was committed; these generated files are excluded from the Day 7 deliverables.
- The current workflow source contains all eight project test directories, a per-project dependency matrix, Ruff, pip-audit, Compose validation, and configured Docker builds. The latest visible run #96 is green on earlier commit `d8b7eec`; its workflow is older than the current `main` workflow, which remains unverified.
- Root and project-index status tables now distinguish implemented MVP scope from verified local acceptance. Task Manager, URL Shortener, Rate Limiter middleware, Notification API, Chat WebSocket, and News Feed remain explicitly pending local dependency-complete walkthroughs.
- Phase 1 structure is present: the root README contains the 90-day sequence and the expected DSA, LeetCode, Python, Backend, SQL, System Design and GenAI folders were found. The Markdown relative-link scan found no missing local targets.
- The uploaded archive does not contain `.git`; the exact source commit represented by the ZIP cannot be cryptographically compared with the current default branch in this environment.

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
- Kept all three project statuses at **MVP implemented — clean-clone install/API walkthrough pending** rather than marking them complete: package-index network access was unavailable, preventing installation of Flask/Flask-Sock/simple-websocket in the verification environment.
- Verification: Notification worker tests **8 passed**; the Notification API test module was skipped because Flask is unavailable. Notification demo **passed**. News Feed test module was skipped because Flask is unavailable (pytest exit 5/no tests collected). Chat tests could not collect because `simple_websocket` is unavailable. Python compilation of all three project trees **passed**.
- Ruff, pip-audit, Docker, and live external integrations were not run; those are outside the Day 5 project-local verification path or unavailable in this environment.

## Day 7 — Final acceptance

The acceptance results in this section are the original snapshot audit and predate the latest local CI-equivalent test run above. They remain valid historical evidence about the failed clean-clone/network attempt, but their test-collection, Ruff, and pip-audit status has since been superseded.

### Clean-clone and independent-project walkthrough

| Acceptance check | Result | Evidence / blocker |
|---|---|---|
| Clone default branch into a clean directory | **Blocked** | `git clone --depth 1 https://github.com/Prithu-Nagar/backend-engineer-roadmap.git` failed: `Could not resolve host: github.com`. The uploaded ZIP was used for source inspection, but it is not a Git clone and contains no `.git` metadata. |
| Install Task Manager dependencies and run tests | **Blocked** | `pip install -r requirements.txt` could not resolve the package index; `python -m pytest -q` then failed collection because Flask was unavailable. |
| Install URL Shortener dependencies and run tests | **Blocked** | Package-index DNS failure prevented Django installation; test collection failed importing Django. |
| Expense Tracker tests and worker demo | **Passed** | `python -m pytest -q`: **27 passed**; `python demo.py`: passed and printed the persisted category total. |
| RAG / Agent offline tests and demo | **Passed** | `python -m pytest -q`: **33 passed**; `python demo.py`: passed and printed locally retrieved source-attributed passages. |
| Rate Limiter core tests and deterministic demo | **Passed** | Core token-bucket/Redis-adapter command: **24 passed**; `python demo.py`: passed. Full suite and Flask API startup were blocked by missing Flask. |
| Notification worker tests and demo | **Passed with skip** | `python -m pytest -q`: **8 passed, 1 skipped**; `python demo.py`: passed. The skipped API test requires Flask. |
| Chat Application tests and WebSocket demo | **Blocked** | Test collection failed importing `simple_websocket`; API/WebSocket startup and walkthrough were not run. |
| News Feed tests and API demo | **Blocked** | The test module was skipped because Flask is unavailable; pytest returned exit code 5 with no tests collected. API startup/demo were not run. |
| Repository Python syntax compilation | **Passed** | `python -m compileall -q backend dsa genai leetcode migrations projects python` completed successfully. |
| Ruff and pip-audit | **Not run locally** | Neither executable is installed; network restrictions prevented installing them. |
| Docker/Compose | **Not run locally** | Docker CLI is not installed. CI #96's historical Docker job succeeded, but it predates the current Compose/build workflow. |
| Current-main GitHub Actions workflow | **Unverified** | The latest visible run #96 used the earlier workflow at `d8b7eec`; the current `main` workflow has since changed and no run of that version was verified. |
| Live Redis and OpenAI provider integrations | **Not run** | No live service or credentials were available; local deterministic substitutes were used where documented. |

### README and repository consistency

- All eight project directories contain a project README with purpose/scope, prerequisites, architecture, installation, configuration, database or state lifecycle, startup, usage, tests, repeatable demo, design trade-offs, and limitations. The commands are documented, but the full install/start/demo sequence could not be executed for all eight projects because dependency installation was blocked.
- Task Manager explicitly documents its intentional use of the repository-level `backend/` modules; it does not import another Phase 2 project's runtime or database. The other projects use their own local dependency manifests and project-owned data paths.
- The root README now explains that this is a monorepo with no root-wide application install and directs reviewers to each project's independent README. Root and project-index status tables distinguish implemented MVP scope from completed acceptance.
- Phase 1 structure/navigation remains present: the root README contains the 90-day sequence and the DSA, LeetCode, Python, Backend, SQL, System Design, and GenAI areas. Existing topic checkmarks describe repository learning artifacts, not production deployment.
- The ZIP contains generated local artifacts, including Python bytecode/cache directories, pytest cache entries, coverage output, and `projects/expense-tracker/expense-tracker.db`. `.gitignore` excludes these categories; they are not source deliverables and must not be committed. The archive does not preserve Git's tracked/untracked distinction, so their tracked status cannot be established from the ZIP alone.
- The existing project READMEs are already structured around the required 12-section acceptance standard; no duplicate README or new project scaffolding was necessary.

### Remaining blockers

1. Re-run clean clone and project-local dependency installation in an environment with GitHub and package-index network access.
2. Execute each of the eight READMEs end to end: configure, initialize/migrate, start, run tests, and complete the main demo. Task Manager, URL Shortener, Rate Limiter middleware, Notification API, Chat WebSocket, and News Feed require dependency-complete execution evidence.
3. Run the current default-branch workflow and inspect its test matrix, Ruff, pip-audit, Compose validation, and Docker build jobs.
4. Keep live Redis and OpenAI integrations marked unverified until tested against real services.

### Final release decision

**NOT READY.** The repository has all eight scoped MVP project directories and detailed project READMEs, and several offline suites/demos pass. However, the mandatory clean-clone walkthrough could not be completed, so clean dependency-install acceptance remains unverified for all eight projects. Local startup/demo evidence is also missing for Task Manager, URL Shortener, Rate Limiter middleware, Notification API, Chat WebSocket, and News Feed; and the current-main CI workflow has not been verified by a run matching its current contents. This decision reflects concrete verification blockers, not a claim that the implementations or documentation are absent. Reassess after the four blockers above are resolved.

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

**Day 7 final decision: NOT READY.** See the Day 7 section above for the clean-clone failure, per-project test/demo evidence, current-workflow CI mismatch, and concrete remaining blockers. The Day 1 baseline and Day 2–5 entries above are retained as historical sprint evidence; they are not the final release decision.
