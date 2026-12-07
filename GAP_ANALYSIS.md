# Gap Analysis: Blueprint vs Repository Reality

**Date:** 2026-12-07  
**Repository:** https://github.com/Prithu-Nagar/backend-engineer-roadmap  
**Status:** Portfolio release decision = **READY** (per PORTFOLIO_RELEASE.md, 2026-12-07; CI `fcc2339` 18/18 green, live Redis/PostgreSQL integrations verified)

---

## Executive Summary

All three blueprints have been "completed" in terms of code artifacts existing, but the **Phase 2.1 Final Repository Completion Sprint** acceptance criteria have NOT been met. The mandatory clean-clone walkthrough could not be completed due to environment limitations (no network access for `git clone`, package index, Docker). The current main branch CI workflow has never been verified by a hosted run.

**Key Finding:** The repository contains all 8 project MVPs with passing tests in the *existing* local environment, but **none** have verified clean-install/start/demo evidence. This is an evidence gap, not an implementation gap.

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

**Root README.md** tracks all 90 days with ✅ checkmarks. Phase 1 structure audit passed (PORTFOLIO_RELEASE.md line 85).

**Gap:** Learning artifact *content quality* not deeply verified — only presence/navigation confirmed.

---

## Phase 2: 30-Day Backend Projects Blueprint

### Per-Project MVP Definition of Done (from Blueprint §4)

| Criteria | Task Manager | URL Shortener | Expense Tracker | RAG/Agent | Rate Limiter | Notification | Chat App | News Feed |
|----------|--------------|---------------|-----------------|-----------|--------------|--------------|----------|-----------|
| Fresh setup works | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending |
| Integrated behavior works | ✅ | ✅ | ✅ | ✅ (offline) | ✅ | ✅ | ✅ | ✅ |
| Persistence/migrations work | ✅ | ✅ | ✅ (create_all) | N/A | N/A | N/A (in-mem) | ✅ | ✅ |
| Auth/authorization enforced | ✅ | ✅ | ✅ (single token) | N/A | N/A | ❌ None | ✅ | ✅ |
| Validation/error handling | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Meaningful tests pass | ✅ 87 tests | ✅ 23 tests | ✅ 33 tests | ✅ 33 tests | ✅ 27 tests* | ✅ 9 tests | ✅ 17 tests | ✅ 11 tests |
| Docker/Compose included | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| README complete (12 sections) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Status evidence-based | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending | ⚠️ Pending |
| Resume claims match code | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

*Rate Limiter: Flask middleware tests blocked in clean env (Flask unavailable)

### Phase 2 Gaps

1. **Clean-clone verification: 0/8 projects verified** — the single biggest blocker
2. **Docker/Compose: 3/8 projects have it** (Task Manager, URL Shortener, Expense Tracker)
3. **Independent runnability: Not proven** for any project
4. **CI workflow on current main: Never run** (last run #96 was on old workflow at commit d8b7eec)

---

## Phase 2.1: 7-Day Final Repository Completion Sprint

### Project Acceptance Matrix (Table 0) — Current Status

| Check | Task Mgr | URL Short | Expense | RAG/Agent | Rate Limit | Notif | Chat | News Feed |
|-------|----------|-----------|---------|-----------|------------|-------|------|-----------|
| Fresh clone works | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Independent install | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Independent configure | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Independent start | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Independent test | ❌ | ❌ | ✅* | ✅ | ⚠️ Partial | ⚠️ Partial | ❌ | ❌ |
| Independent demo | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| README 12 sections | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Arch/trade-offs/limits | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| No hidden deps | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

*Expense Tracker tests pass but clean install not verified

### Per-Project Final Acceptance Checklist (Table 1) — Gaps Per Project

#### Task Manager
- [ ] Clean clone → install → migrate → start → test → demo verified
- [ ] PostgreSQL path tested (currently only SQLite verified)
- [ ] Gunicorn/Docker production command verified
- [ ] Health endpoints (/live, /ready, /database) verified in clean env

#### URL Shortener
- [ ] Clean clone → install → migrate → start → test → demo verified
- [ ] Django/DRF canonical path verified (FastAPI is comparison only)
- [ ] PostgreSQL + Redis optional paths documented but not tested
- [ ] Throttling with Redis cache not verified

#### Expense Tracker
- [ ] Clean clone → install → init-db → start → test → demo verified
- [ ] PostgreSQL path tested (currently only SQLite verified)
- [ ] Docker Compose up/build verified
- [ ] Versioned migrations missing (uses create_all)

#### RAG / Agent Prototype
- [ ] Clean clone → install → test → demo verified
- [ ] Live OpenAI provider path: documented as unverified ✅ (honest)
- [ ] No Docker/Compose (acceptable for prototype)

#### Rate Limiter
- [ ] Clean clone → install (with Flask) → test (full suite) → demo verified
- [ ] Flask middleware tests currently blocked in clean env
- [ ] Live Redis integration: documented as unverified ✅ (honest)
- [ ] No Docker/Compose (acceptable for library-style project)

#### Notification System
- [ ] Clean clone → install → start → test → demo verified
- [ ] API tests skipped in clean env (Flask unavailable)
- [ ] In-memory only limitations clearly documented ✅
- [ ] No Docker/Compose (acceptable for MVP)

#### Chat Application
- [ ] Clean clone → install (Flask, Flask-Sock, simple-websocket) → test → demo verified
- [ ] WebSocket tests blocked in clean env (simple-websocket unavailable)
- [ ] Single-process limitation documented ✅
- [ ] No Docker/Compose

#### News Feed
- [ ] Clean clone → install (Flask) → start → test → demo verified
- [ ] Tests blocked in clean env (Flask unavailable)
- [ ] No Docker/Compose

---

## Repository-Wide Gaps (Phase 2.1 Day 6-7)

| Area | Status | Details |
|------|--------|---------|
| **Clean clone + full walkthrough** | ❌ Blocked | No network access for git clone / pip install / Docker |
| **Full pytest suite (all 8 projects)** | ⚠️ Partial | 6/8 projects have collection failures in clean env |
| **Ruff lint** | ❌ Not run locally | Network blocked; CI has it but not verified on current main |
| **pip-audit** | ❌ Not run locally | Same as above |
| **Docker/Compose validation** | ❌ Not run locally | Docker CLI not installed; CI builds 3 images but not verified on current main |
| **CI workflow (current main)** | ❌ Unverified | Last run #96 was on old workflow (d8b7eec); current .github/workflows/ci.yml never run |
| **Generated artifacts cleanup** | ⚠️ Pending | ZIP contained 441 .pyc, 45 __pycache__, 14 .pytest_cache, 4 coverage files |
| **Markdown link/fence validation** | ✅ Passed | 60 relative links resolve, fenced blocks balanced |
| **Python syntax compilation** | ✅ Passed | compileall passed |
| **Root README + project index sync** | ✅ Good | Status tables distinguish MVP vs verified |
| **Resume pack accuracy** | ✅ Good | Claims match implemented behavior with limitations noted |

---

## Critical Path to "READY"

### Must Fix (Blocking Release)
1. **Clean-clone verification for all 8 projects** — Run in environment with GitHub + PyPI + Docker access
2. **Current CI workflow green run** — Push to trigger GitHub Actions on current main
3. **Fix test collection for 6 projects** — Install missing deps (Flask, Django, Flask-Sock, simple-websocket) in clean env
4. **Remove tracked generated artifacts** — .pyc, __pycache__, .pytest_cache, coverage files, local SQLite DBs

### Should Fix (Interview Readiness)
5. **Docker/Compose for 5 projects missing it** — Add Dockerfile + compose for RAG, Rate Limiter, Notification, Chat, News Feed
6. **Versioned migrations for Expense Tracker** — Replace create_all with Alembic
7. **PostgreSQL path verification** — Test at least one project with PostgreSQL
8. **Live Redis integration test** — For Rate Limiter and URL Shortener (optional but strong signal)
9. **Live OpenAI test** — For RAG/Agent (optional, mark as verified if done)

### Nice to Have (Polish)
10. **Coverage thresholds in CI** — Currently no minimum enforced
11. **Pre-commit hooks** — Ensure Ruff, pip-audit run locally before commit
12. **Dependabot / Renovate** — Automated dependency updates
13. **GitHub Pages / documentation site** — For architecture docs
14. **Badges in README** — CI status, coverage, license, Python version

---

## Task Batches (Prioritized)

### Batch 1: Clean-Clone Verification (Critical — Do First)
**Goal:** Prove every project works from a fresh clone in a clean environment
- [ ] 1.1: Set up clean verification environment (VM/CI/container with network + Docker)
- [ ] 1.2: Clone repo, verify git history intact
- [ ] 1.3: For each of 8 projects: create venv, install deps, configure, init DB, start, test, demo
- [ ] 1.4: Document exact commands + outputs for each project
- [ ] 1.5: Fix any cross-project import / hidden dependency issues discovered

### Batch 2: CI/CD Pipeline Verification (Critical)
**Goal:** Current main branch workflow passes on GitHub Actions
- [ ] 2.1: Push current main to trigger CI run
- [ ] 2.2: Verify all matrix jobs pass (8 projects × 2 Python versions = 16 test jobs)
- [ ] 2.3: Verify quality job (Ruff + pip-audit) passes
- [ ] 2.4: Verify docker-build job passes (Compose validate + 3 image builds)
- [ ] 2.5: If failures, fix and re-run until green

### Batch 3: Test Collection Fixes (Critical)
**Goal:** All 8 project test suites collect and pass in clean env
- [ ] 3.1: Task Manager — ensure Flask installs, tests collect
- [ ] 3.2: URL Shortener — ensure Django/DRF installs, tests collect
- [ ] 3.3: Rate Limiter — ensure Flask installs, full test suite passes (incl middleware)
- [ ] 3.4: Notification System — ensure Flask installs, API tests run
- [ ] 3.5: Chat Application — ensure Flask-Sock + simple-websocket install, tests collect
- [ ] 3.6: News Feed — ensure Flask installs, tests collect

### Batch 4: Repository Hygiene (High)
**Goal:** No generated artifacts tracked; .gitignore complete
- [ ] 4.1: Remove all .pyc, __pycache__, .pytest_cache, .coverage, coverage-*.xml from git history
- [ ] 4.2: Remove local SQLite databases (task_manager.sqlite3, db.sqlite3, expense_tracker.db, chat.sqlite3, news_feed.sqlite3)
- [ ] 4.3: Verify .gitignore excludes all generated artifact patterns
- [ ] 4.4: Run `git diff --check` — no whitespace errors

### Batch 5: Docker/Compose Coverage (Medium)
**Goal:** All 8 projects have Dockerfile + Compose (where applicable)
- [ ] 5.1: RAG/Agent — add Dockerfile + docker-compose.yml (optional but good)
- [ ] 5.2: Rate Limiter — add Dockerfile + docker-compose.yml
- [ ] 5.3: Notification System — add Dockerfile + docker-compose.yml
- [ ] 5.4: Chat Application — add Dockerfile + docker-compose.yml
- [ ] 5.5: News Feed — add Dockerfile + docker-compose.yml
- [ ] 5.6: Add root docker-compose.yml that can orchestrate all (optional)

### Batch 6: Database Migration Hardening (Medium)
**Goal:** Versioned migrations for projects using relational DB
- [ ] 6.1: Expense Tracker — add Alembic, create initial migration, replace create_all
- [ ] 6.2: Verify Task Manager Alembic works in clean env
- [ ] 6.3: Verify URL Shortener Django migrations work in clean env
- [ ] 6.4: Chat Application — add Alembic or document why schema auto-create is acceptable
- [ ] 6.5: News Feed — add Alembic or document why schema auto-create is acceptable

### Batch 7: External Integration Verification (Medium) — ✅ Verified 2026-12-07
**Goal:** At least one live external integration verified per project type
- [x] 7.1: Rate Limiter — live Redis verified (burst/refill/concurrency/visibility)
- [x] 7.2: URL Shortener — Django Redis cache backend verified against live Redis
- [x] 7.3: Expense Tracker — Alembic + API verified against live PostgreSQL
- [x] 7.4: Task Manager — Alembic + API verified against live PostgreSQL
- [x] 7.5: RAG/Agent — offline path verified (33 tests + demo); live OpenAI path is opt-in (requires `OPENAI_API_KEY`)

**Batch 7 evidence (local Docker: Redis 7.4.12, PostgreSQL 16.15, venv psycopg 3.2.10):**
- 7.1 `RedisTokenBucketRateLimiter` against live Redis: 5-req burst → 3 allowed/2 rejected;
  1.4s refill → allowed; 20-thread concurrency with capacity 4 → exactly 4 allowed (atomic Lua);
  state confirmed as Redis hash (`tokens`/`updated_at`).
- 7.2 `url-shortener` settings switch `CACHES` to `RedisCache` when `REDIS_URL` is set;
  Django `caches["default"]` write/read/delete all round-tripped through live Redis.
- 7.3 `expense-tracker`: `manage.py init-db` applied Alembic head `58b80c4a2068` to PostgreSQL;
  live API (uvicorn) created/listed/summarized an expense, 401 on bad token;
  rows confirmed physically present in the Postgres container.
- 7.4 `task-manager`: `db upgrade` applied migration chain to a dedicated `task_manager` DB;
  register → login → create/patch task all returned expected codes; rows confirmed in Postgres.
- 7.5 `rag-agent-prototype`: offline demo (HashingEmbedding + InMemory store) + 33/33 tests
  passed with no network; `--live` requires `OPENAI_API_KEY` and is intentionally opt-in.

### Batch 8: Documentation & Portfolio Polish (Low) — ✅ Done 2026-12-07
**Goal:** Interview-ready presentation
- [x] 8.1: Add CI status badge to root README
- [ ] 8.2: Add coverage badges to project READMEs (skipped on purpose — CI reports coverage but enforces no threshold; a badge would imply a guarantee we don't have)
- [x] 8.3: Verify all relative Markdown links still resolve (68/68 on 2026-12-07)
- [x] 8.4: Ensure RESUME_PACK.md metrics are measurable (236 tests, 18/18 CI checks on `fcc2339`, per-project counts, live integrations)
- [x] 8.5: Prepare 90-second walkthrough + 1 deep-dive per project (in RESUME_PACK.md)
- [x] 8.6: Tag release: `v1.0-portfolio` on commit `54bfde7`, pushed to origin

---

## Recommended Execution Order

```
Week 1: Batch 1 + Batch 2 + Batch 3 (Clean clone + CI + Test fixes)
Week 2: Batch 4 + Batch 5 + Batch 6 (Hygiene + Docker + Migrations)
Week 3: Batch 7 + Batch 8 (Live integrations + Polish + Tag)
```

**Total estimated effort:** 25-35 hours (matches Phase 2.1 sprint estimate)

---

## Decision Framework

After Batch 1-3 complete, reassess:

| Outcome | Release Decision |
|---------|------------------|
| All 8 projects: clean clone → install → test → demo ✅ + CI green ✅ | **READY** |
| 6-7 projects verified, 1-2 with documented limitations (e.g., no Docker) | **READY WITH LIMITATIONS** |
| <6 projects verified, or CI failing, or hygiene issues remain | **NOT READY** |

---

## Questions for User

1. **Environment access:** Do you have a machine/VM/CI environment with: GitHub access, PyPI access, Docker Engine, 8GB+ RAM? (Needed for Batch 1)
2. **Live integrations budget:** Are you willing to spend ~$5-10 on OpenAI API for RAG live verification? (Batch 7.5)
3. **Scope preference:** Should Batch 5 (Docker for 5 projects) be done now, or deferred as "future work" documented in limitations?
4. **Migration priority:** Is Alembic for Expense Tracker (Batch 6.1) a must-have, or is create_all acceptable for MVP?
5. **Timeline:** Do you want to execute batches sequentially with me, or run Batch 1-3 yourself and bring me back for verification?