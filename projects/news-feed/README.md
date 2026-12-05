# News Feed

## 1. Overview and MVP scope

An authenticated social-feed API built with Flask and SQLite. It supports registration/login, profile reads and bio updates, follow/unfollow relationships, post creation/retrieval, and a newest-first feed containing the caller's posts and posts from accounts they follow. Feed results use an opaque cursor with deterministic timestamp/ID ordering.

## 2. Technology stack and prerequisites

- Python 3.10+.
- Flask 3.1.3.
- pytest 9.1.1 for tests.
- SQLite is included with Python; no external database, cache, or broker is required.

## 3. Architecture and project structure

- `app.py`: Flask application factory, schema initialization, token authentication, SQL transactions, profile/follow/post/feed routes, and entry point.
- `architecture.md`: schema, request flow, consistency/security notes, and limitations.
- `tests/test_news_feed.py`: API integration tests using isolated temporary databases.
- `requirements.txt` and `requirements-dev.txt`: project-local runtime and test dependencies.

SQLite stores users, directed follow edges, and posts. Feed retrieval uses one query over the caller and followed authors, ordered by `created_at DESC, id DESC`; a versioned cursor resumes strictly after the last pair.

## 4. Installation

Run from `projects/news-feed` (not the repository root):

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

For runtime-only use, install `requirements.txt`. No sibling project or root dependency file is needed.

## 5. Configuration

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `NEWS_FEED_DATABASE` | No | `news_feed.sqlite3` beside `app.py` | SQLite file path; parent directories are created automatically. |
| `NEWS_FEED_SECRET_KEY` | Required outside local development | `local-news-feed-secret-change-before-deployment` | HMAC signing key for one-hour bearer tokens. |

Export a long random secret before starting outside a local demo. The fallback key is not suitable for deployment. No `.env` loader is included; keep secrets in the environment or a secret manager.

## 6. Database lifecycle

The application creates tables and indexes when `create_app()` runs; there is no separate migration or seed command. The default database is stored beside `app.py`. A custom database path is created with its parent directories. To reset, stop the server and delete the configured SQLite file and any `-wal`/`-shm` sidecars. Each test uses a separate temporary database, so tests do not mutate a developer database.

## 7. Start and stop

From this directory with the virtual environment active:

```bash
python app.py
```

The service listens on `http://127.0.0.1:5002`. Stop with Ctrl+C. Health check: `curl http://127.0.0.1:5002/health`.

## 8. API usage

Register and log in using JSON bodies; send the returned token as `Authorization: Bearer <access_token>` for user, follow, post, and feed routes. Passwords are stored as salted scrypt hashes. Tokens are HMAC-signed and expire after one hour.

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/auth/register` | Create user (`username`, `password`). |
| `POST` | `/auth/login` | Verify credentials and return access token. |
| `GET` | `/users`, `/users/<id>` | List users or read a profile. |
| `PATCH` | `/users/me` | Update caller's `bio`. |
| `POST` / `DELETE` | `/users/<id>/follow` | Follow or unfollow as the authenticated caller. |
| `GET` | `/users/<id>/followers`, `/following` | Read relationship lists. |
| `POST` | `/posts` | Create a post as the authenticated caller (`body`). |
| `GET` | `/posts/<id>` | Retrieve a post. |
| `GET` | `/feed?limit=20&cursor=<cursor>` | Read cursor-paginated feed. |
| `GET` | `/health` | Process health. |

Usernames must be 3–40 characters; passwords at least 8 characters; bios at most 280 characters; post bodies at most 2,000 characters. Feed limit defaults to 20 and is capped at 100. Missing/invalid auth returns `401`; invalid input/pagination returns `400`; duplicate usernames return `409`; unknown resources return `404`. Users cannot follow themselves or create posts for another user.

## 9. Tests

From this directory:

```bash
python -m pytest tests -q
```

Integration coverage includes registration/login, duplicate accounts, authentication, profile validation, follow/unfollow and self-follow rules, post validation/retrieval/persistence, feed visibility, stable cursor pagination without duplicates, and malformed pagination. Tests are offline and use isolated temporary SQLite files.

## 10. Repeatable end-to-end demo

1. Start the service and check `/health`.
2. Register Alice and Bob, then log in as Alice and Bob. Keep the returned IDs and access tokens.

   ```bash
   curl -s http://127.0.0.1:5002/auth/register -H 'Content-Type: application/json' -d '{"username":"alice","password":"correct-horse"}'
   curl -s http://127.0.0.1:5002/auth/register -H 'Content-Type: application/json' -d '{"username":"bob","password":"correct-horse"}'
   curl -s http://127.0.0.1:5002/auth/login -H 'Content-Type: application/json' -d '{"username":"alice","password":"correct-horse"}'
   curl -s http://127.0.0.1:5002/auth/login -H 'Content-Type: application/json' -d '{"username":"bob","password":"correct-horse"}'
   ```

3. Export Alice's and Bob's token and Bob's user ID. Alice follows Bob; the response confirms the relationship.

   ```bash
   export ALICE_TOKEN='<alice-access-token>' BOB_TOKEN='<bob-access-token>' BOB_ID='<bob-user-id>'
   curl -s "http://127.0.0.1:5002/users/$BOB_ID/follow" -X POST -H "Authorization: Bearer $ALICE_TOKEN"
   ```

4. Create posts as Bob and Alice. The server derives each author from the bearer token, not from a caller-supplied author ID.

   ```bash
   curl -s http://127.0.0.1:5002/posts -X POST -H "Authorization: Bearer $BOB_TOKEN" -H 'Content-Type: application/json' -d '{"body":"A post from Bob"}'
   curl -s http://127.0.0.1:5002/posts -X POST -H "Authorization: Bearer $ALICE_TOKEN" -H 'Content-Type: application/json' -d '{"body":"A post from Alice"}'
   ```

5. Request `/feed?limit=1` as Alice. The response contains the newest visible post, `has_more: true` when another row exists, and a non-null `next_cursor`.

   ```bash
   curl -s "http://127.0.0.1:5002/feed?limit=1" -H "Authorization: Bearer $ALICE_TOKEN"
   ```

6. Pass the returned cursor to the next request: `curl -s "http://127.0.0.1:5002/feed?limit=1&cursor=<next_cursor>" -H "Authorization: Bearer $ALICE_TOKEN"`. Confirm pages continue newest-first without duplicate IDs and contain no posts from accounts Alice does not follow. Invalid limits/cursors return `400`; missing authentication returns `401`.

The API test suite exercises the complete flow, including pagination and visibility. To repeat with clean data, stop the service and delete the configured database file.

## 11. Design decisions and trade-offs

SQLite and parameterized SQL keep the MVP self-contained; explicit transactions and foreign-key/unique constraints protect writes and graph integrity. Passwords use salted scrypt; bearer tokens are signed with HMAC. Feed assembly is fan-out-on-read in one query and ordered newest-first with post ID as a tie-breaker. The cursor encodes the last `(created_at, id)` pair and fetches one extra row to determine `has_more`. This avoids offset drift for ordinary inserts but does not create a cross-request snapshot.

## 12. Limitations and external integrations

- This is a single-process Flask/SQLite MVP; no cache, message broker, or external service is used.
- Ranking is chronological, not relevance/engagement based.
- Cursor pages are deterministic but not a snapshot if new posts or follow-graph changes occur between requests.
- No post edits/deletes, likes, comments, media, search, moderation, block lists, token refresh, or revocation.
- The local Flask server and fallback secret are development-only; production use needs managed secrets, TLS, a production database, migrations, monitoring, and a deliberate feed scaling strategy.
