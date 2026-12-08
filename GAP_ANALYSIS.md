# Gap Analysis: Blueprint vs Repository Reality

**Last updated:** 2026-12-08 (consolidated current assessment)
**Repository:** https://github.com/Prithu-Nagar/backend-engineer-roadmap
**Status:** Portfolio release decision = **READY WITH DOCUMENTED LIMITATIONS** (per PORTFOLIO_RELEASE.md, 2026-12-07; latest CI `b1edc4b` 18/18 green, live Redis/PostgreSQL integrations verified)

> This document is the **single current assessment**. Findings recorded during the Phase 2.1 sprint were either resolved on 2026-12-07 (marked **[RESOLVED]** below) or remain as documented limitations. Historical audit detail — the Day 7 "NOT READY" decision, the blocked clean-clone attempt, and per-day verification logs — is preserved in [`projects/PORTFOLIO_RELEASE.md`](projects/PORTFOLIO_RELEASE.md) and is no longer treated as open work.

---

## Executive Summary (current)

All three blueprints are complete in both code and verified acceptance:

- **Clean-clone acceptance, all 8 projects — [RESOLVED].** Proven by hosted GitHub Actions on the *current* `main` workflow: CI #106 (run [47833069318](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/runs/47833069318), commit `b1edc4b`, 2026-12-07) completed **18/18 jobs** — the 16-job test matrix (8 projects × Python 3.12/3.14), "Lint and dependency security" (Ruff + pip-audit), and "Validate Compose and build project images". The earlier CI #99 (run [47775745934](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/runs/47775745934), commit `fcc2339`) is likewise 18/18 green. Both runs were re-verified against the public GitHub Actions API on 2026-12-08.
- **Live external integrations — [RESOLVED].** Verified on 2026-12-07 against local Docker (Redis 7.4.12, PostgreSQL 16.15, psycopg 3.2.10): Rate Limiter Redis Lua script (burst, refill, 20-thread atomic concurrency, cross-process key visibility), URL Shortener `REDIS_URL`-driven Django `RedisCache`, Expense Tracker Alembic head `58b80c4a2068` + API over live PostgreSQL, Task Manager migration chain + register/login/CRUD over live PostgreSQL. RAG offline path verified; live OpenAI remains an intentional opt-in.
- **Local test counts (Python 3.14, repo venv, 2026-12-08):** Task Manager 87, URL Shortener 23, Expense Tracker 27, RAG/Agent 33, Rate Limiter 29, Notification 17, Chat 9, News Feed 11 — **236 passed** total.
- **Repository hygiene — [RESOLVED].** Generated artifacts (`.pyc`, `__pycache__`, `.pytest_cache`, `.ruff_cache`, `.coverage`, `coverage*.xml`, local SQLite databases) are present only as untracked working-tree files and are all covered by `.gitignore`; none is Git-tracked. The root `instance/` directory is empty and tracked as nothing.
- **Remaining items are documented limitations, not blockers** — see [Remaining Documented Limitations](#remaining-documented-limitations).

---

## Phase 1: 90-Day Python Backend Engineer Blueprint

### Status: ✅ Largely Complete (Structure & Navigation)

| Track | Blueprint Days | Repository Evidence | Gap |
|-------|---------------|---------------------|-----|
| DSA | 1-90 | `dsa/` directory with all topics ✅ | Content depth not verified |
| LeetCode | 1-90 | `leetcode/` directory ✅ | Solutions not validated |
| Python | 1-90 | `python/` directory ✅ | Content depth not verified |
| Backend | 1-90 | `backend/` directory ✅ | Content depth not verified |
| SQL | 1-90 | `sql/` directory ✅ | Content depth not verified |
| System Design | 1-90 | `system-design/` directory ✅ | Content depth not verified |
| GenAI | 1-90 | `genai/` directory ✅ | Content depth not verified |

**Root README.md** tracks all 90 days with ✅ checkmarks. Phase 1 structure audit passed (PORTFOLIO_RELEASE.md). Content *quality* of learning artifacts was intentionally not deeply audited — only presence/navigation. This is a known scope boundary, not an open defect.

---

## Phase 2: 30-Day Backend Projects Blueprint — Current Status

All eight project MVPs are implemented, tested, and clean-clone-verified on hosted CI. Per-project counts below are local (Python 3.14, repo venv, re-confirmed 2026-12-08); the CI matrix re-runs the same suites from a clean install on Python 3.12 and 3.14.

| Criteria | Task Manager | URL Shortener | Expense Tracker | RAG/Agent | Rate Limiter | Notification | Chat App | News Feed |
|----------|--------------|---------------|-----------------|-----------|--------------|--------------|----------|-----------|
| Fresh setup works (clean install) | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` | ✅ CI `b1edc4b` |
| Integrated behavior works | ✅ | ✅ | ✅ | ✅ (offline) | ✅ | ✅ | ✅ | ✅ |
| Persistence/migrations work | ✅ Alembic | ✅ Django | ✅ Alembic + `create_all` bootstrap | N/A | N/A | N/A (in-mem) | ✅ SQLite | ✅ SQLite |
| Auth/authorization enforced | ✅ | ✅ | ✅ (single token) | N/A | N/A | ❌ None (by design) | ✅ | ✅ |
| Validation/error handling | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Meaningful tests pass | ✅ 87 tests | ✅ 23 tests | ✅ 27 tests | ✅ 33 tests | ✅ 29 tests | ✅ 17 tests | ✅ 9 tests | ✅ 11 tests |
| Docker included | ✅ Dockerfile + root compose | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| README complete (12 sections) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Status evidence-based | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Resume claims match code | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

CI `b1edc4b` also validates the root, Expense Tracker, and URL Shortener Compose files and builds the Task Manager, URL Shortener, and Expense Tracker images.

### Phase 2 Gaps (historical — all resolved)

1. ~~Clean-clone verification: 0/8 projects verified~~ — **[RESOLVED]** by hosted CI runs of the current workflow (#99 on `fcc2339`, #106 on `b1edc4b`; both 18/18).
2. ~~Docker/Compose: 3/8 projects~~ — **[RESOLVED]**: all 8 projects now have a Dockerfile; 7 have project Compose files, and the root `docker-compose.yml` additionally orchestrates the Task Manager image with PostgreSQL + Redis.
3. ~~Independent runnability: not proven~~ — **[RESOLVED]**: the CI matrix performs a fresh per-project dependency install and full suite run; live-Redis/live-PostgreSQL runs additionally exercised real services.
4. ~~CI workflow on current main: never run~~ — **[RESOLVED]**: the current workflow has green default-branch runs (#99, #106).

### Expense Tracker — documented scope deviation

The original Phase 2 blueprint listed category and budget management among the Expense Tracker requirements. The shipped MVP exposes **expense CRUD and reporting only** through the public API. Category/budget persistence helpers and `monthly_budget_progress` exist internally (`crud.py`, `reporting.py`, `tests/`) but are deliberately not exposed as endpoints; this is recorded as an intentional scope deviation in the [Expense Tracker README](projects/expense-tracker/README.md#scope-deviation-from-the-original-phase-2-blueprint) and in `MVP_CONTRACT.md`, not claimed as full blueprint compliance.

---

## Phase 2.1: 7-Day Final Repository Completion Sprint — Current Status

### Project Acceptance Matrix — current

| Check | Task Mgr | URL Short | Expense | RAG/Agent | Rate Limit | Notif | Chat | News Feed |
|-------|----------|-----------|---------|-----------|------------|-------|------|-----------|
| Fresh clone works | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI |
| Independent install | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI |
| Independent configure | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI |
| Independent start | ✅ evidence¹ | ✅ evidence¹ | ✅ live demo | ✅ demo | ✅ demo/API | ✅ evidence¹ | ✅ evidence¹ | ✅ evidence¹ |
| Independent test | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI | ✅ CI |
| Independent demo | ✅ evidence¹ | ✅ evidence¹ | ✅ live | ✅ offline | ✅ live Redis | ✅ demo | ✅ evidence¹ | ✅ evidence¹ |
| README 12 sections | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Arch/trade-offs/limits | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| No hidden deps | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

¹ *Clean-environment start/demo is evidenced by the CI fresh-install test runs plus the 2026-12-07 live-integration batch (Redis/PostgreSQL/SQLite exercises recorded in PORTFOLIO_RELEASE.md). Not every project's manual README walkthrough was re-reproduced in a fully clean local sandbox on 2026-12-08 — see limitation 5 below.*

### Per-project open checklist items

- **Task Manager** — PostgreSQL path tested ✅ (2026-12-07 live); Gunicorn/Docker production command ✅ (CI image build); health endpoints ✅ (covered by tests/CI).
- **URL Shortener** — Django/DRF canonical path ✅; PostgreSQL ✅; Redis cache ✅ (2026-12-07 live round-trip).
- **Expense Tracker** — Alembic versioned migrations ✅ (head `58b80c4a2068`, live PostgreSQL verified); public API scope intentionally limited (see deviation note).
- **RAG / Agent** — offline path ✅; live OpenAI remains opt-in (documented, not a blocker).
- **Rate Limiter** — full 29-test suite ✅ (including Flask middleware); live Redis integration ✅ (2026-12-07).
- **Notification System** — full 17-test suite ✅; in-memory-only design documented as intentional.
- **Chat Application** — 9/9 tests ✅ in dependency-complete environment (repo venv / CI); single-process limitation documented as intentional.
- **News Feed** — 11/11 tests ✅.

---

## Repository-Wide Gaps — Current Status

| Area | Status | Details |
|------|--------|---------|
| **Clean clone + full walkthrough** | ✅ Resolved | Hosted CI runs the current workflow on fresh runners; live batch exercised real Redis/PostgreSQL |
| **Full pytest suite (all 8 projects)** | ✅ 236 passed locally; 18/18 in CI | Python 3.14 local / 3.12+3.14 in CI |
| **Ruff lint** | ✅ Passed in CI (`b1edc4b`) | Not re-run locally on 2026-12-08; CI evidence is current |
| **pip-audit** | ✅ Passed in CI (`b1edc4b`) | Not re-run locally; CI evidence is current |
| **Docker/Compose validation** | ✅ Passed in CI (`b1edc4b`); skipped locally | Docker daemon unavailable in the 2026-12-08 local environment |
| **CI workflow (current main)** | ✅ Verified | CI #106 `b1edc4b` 18/18; CI #99 `fcc2339` 18/18 (API-verified 2026-12-08) |
| **Generated artifacts** | ✅ Not Git-tracked | `.gitignore` covers bytecode, caches, coverage, local SQLite; tracked-artifact audit returned zero matches |
| **Root `migrations/` directory** | ✅ Preserved (referenced) | Default fallback location in `backend/app.py` (`MIGRATIONS_DIRECTORY`); carries Expense Tracker Alembic versions `0002`/`0003`. Not orphaned — do not delete |
| **Markdown link/fence validation** | ✅ Passed | 60+ relative links resolve, fenced blocks balanced |
| **Root README + project index sync** | ✅ Good | Status tables distinguish MVP vs verified |
| **Resume pack accuracy** | ✅ Good | Claims match implemented behavior with limitations noted |

---

## Task Batches (final state)

### Batch 1: Clean-Clone Verification — ✅ Resolved (hosted CI, see above)
### Batch 2: CI/CD Pipeline Verification — ✅ Resolved (runs #99/#106, 18/18)
### Batch 3: Test Collection Fixes — ✅ Resolved (per-project requirement manifests; CI matrix installs each project's declared deps; all 8 suites collect and pass)
### Batch 4: Repository Hygiene — ✅ Resolved (.gitignore complete; generated artifacts untracked; ZIP-deliverable exclusions recorded in PORTFOLIO_RELEASE.md)
### Batch 5: Docker/Compose Coverage — ✅ Resolved (all 8 projects have Dockerfiles; 7 project Compose files + root compose)
### Batch 6: Database Migration Hardening — ✅ Resolved where applicable (Task Manager Alembic, URL Shortener Django migrations, Expense Tracker Alembic; Chat/News Feed use SQLite auto-create, documented as acceptable)
### Batch 7: External Integration Verification — ✅ Verified 2026-12-07 (evidence retained below)
### Batch 8: Documentation & Portfolio Polish — ✅ Done 2026-12-07 (8.2 coverage badges intentionally skipped; tagged `v1.0-portfolio`)

**Batch 7 evidence (local Docker: Redis 7.4.12, PostgreSQL 16.15, venv psycopg 3.2.10):**
- 7.1 `RedisTokenBucketRateLimiter` against live Redis: 5-req burst → 3 allowed/2 rejected; 1.4s refill → allowed; 20-thread concurrency with capacity 4 → exactly 4 allowed (atomic Lua); state confirmed as Redis hash (`tokens`/`updated_at`).
- 7.2 `url-shortener` settings switch `CACHES` to `RedisCache` when `REDIS_URL` is set; Django `caches["default"]` write/read/delete all round-tripped through live Redis.
- 7.3 `expense-tracker`: `manage.py init-db` applied Alembic head `58b80c4a2068` to PostgreSQL; live API (uvicorn) created/listed/summarized an expense, 401 on bad token; rows confirmed physically present in the Postgres container.
- 7.4 `task-manager`: `db upgrade` applied migration chain to a dedicated `task_manager` DB; register → login → create/patch task all returned expected codes; rows confirmed in Postgres.
- 7.5 `rag-agent-prototype`: offline demo (HashingEmbedding + InMemory store) + 33/33 tests passed with no network; `--live` requires `OPENAI_API_KEY` and is intentionally opt-in.

**Optional polish, intentionally not done (not release-blocking):** minimum coverage thresholds in CI; Dependabot/Renovate; GitHub Pages documentation site; README status/coverage badges (a coverage badge would imply a threshold we do not enforce).

---

## Remaining Documented Limitations

These are honest, intentional scope boundaries of the portfolio. None is a release blocker:

1. **RAG / Agent live OpenAI integration is opt-in.** The offline deterministic path (hashing embeddings + in-memory store) is verified; `demo.py --live` requires `OPENAI_API_KEY` and was not executed to avoid provider charges.
2. **Notification System uses in-memory infrastructure** (queue, provider state, delivery log). It is a design-intent MVP, not a durable-broker system.
3. **Chat Application is single-process by design** (one socket registry; the documented limitation). Not horizontally scalable as implemented.
4. **Expense Tracker public API scope is deliberately restricted** to expense CRUD + reporting; category/budget management exists only as internal persistence helpers (documented scope deviation from the original blueprint).
5. **Not every manual per-project README walkthrough was independently re-reproduced in the 2026-12-08 local sandbox** (no Docker daemon; several global-environment dependency gaps). The clean-install acceptance itself is proven by hosted CI #106; the live-service exercises are from the 2026-12-07 batch.

The repository must be read as **portfolio-ready MVPs with documented limitations**, not as production-ready systems.

---

## Decision Framework

| Outcome | Release Decision |
|---------|------------------|
| All 8 projects: clean clone → install → test → demo ✅ + CI green ✅ | **READY** |
| 6-7 projects verified, 1-2 with documented limitations | **READY WITH LIMITATIONS** |
| <6 projects verified, or CI failing, or hygiene issues remain | **NOT READY** |

**Current result:** all 8 projects are clean-clone/test/demo-verified (CI + live batch), the current workflow is green on `b1edc4b`, and hygiene is clean — with the five documented limitations above retained by design. Final classification: **READY WITH DOCUMENTED LIMITATIONS** (the "with limitations" label is kept deliberately; the limitations are honest scope boundaries rather than unresolved defects).
