# Blog API MVP

A standalone RESTful API for a simple blogging platform, featuring authors, posts with tags, and comments.

## 1. Overview & Scope
This project demonstrates a standard content-management backend pattern:
- **Authors:** Salted PBKDF2 password authentication with JWT access tokens.
- **Posts:** Rich content with automatic slug generation, uniqueness handling, and draft/publish states.
- **Tags:** Many-to-many relationship allowing posts to be categorized and filtered.
- **Comments:** Public or authenticated comments with ownership awareness.

## 2. Technical Stack
- **Python 3.11+**
- **FastAPI 0.141.1:** Modern web framework for high performance.
- **Uvicorn 0.48.0:** ASGI server.
- **SQLAlchemy 2.0.54:** SQL toolkit and ORM.
- **Pydantic 2.13.5:** Data validation and settings management.
- **PyJWT 2.15.0:** JSON Web Token implementation.
- **pytest 9.1.1 & httpx 0.28.1:** Testing suite.

## 3. Project Structure
```text
projects/blog-api/
├── blog_api.py       # FastAPI application & error handlers
├── blog_models.py    # SQLAlchemy models (Author, Post, Tag, Comment)
├── blog_service.py   # Domain layer (business logic & payloads)
├── blog_security.py  # PBKDF2 hashing & JWT operations
├── manage.py         # CLI for database initialization and server
├── demo.py           # End-to-end lifecycle demonstration script
├── requirements.txt  # Project dependencies
└── tests/            # Automated test suite
```

## 4. Installation
```bash
# From the project root
pip install -r projects/blog-api/requirements.txt
```

## 5. Configuration
The API is configured via environment variables:
- `DATABASE_URL`: SQLAlchemy connection string (defaults to a local SQLite file).
- `JWT_SECRET`: Secret for signing tokens (defaults to a development-only string).

## 6. Database Lifecycle
Initialize the local SQLite database:
```bash
python projects/blog-api/manage.py init-db
```

## 7. Starting the API
Start the development server (default: 127.0.0.1:8000):
```bash
python projects/blog-api/manage.py serve
```

## 8. HTTP Contract
| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/health` | No | System health check |
| POST | `/api/v1/authors` | No | Register a new author |
| POST | `/api/v1/login` | No | Exchange credentials for a JWT |
| GET | `/api/v1/posts` | No | List published posts (optional `?tag=`) |
| POST | `/api/v1/posts` | Yes | Create a new post (published or draft) |
| GET | `/api/v1/posts/{id}`| No* | View a post (drafts require ownership) |
| POST | `/api/v1/posts/{id}`| Yes | Update a post (owner only) |
| DELETE | `/api/v1/posts/{id}`| Yes | Delete a post and its comments (owner only) |
| GET | `/api/v1/posts/{id}/comments` | No | List comments on a post |
| POST | `/api/v1/posts/{id}/comments` | No* | Add a comment (autofills author if logged in) |

## 9. Error Codes
Standardized JSON error responses follow this shape: `{"error": {"code": "...", "message": "..."}}`.
- `VALIDATION_ERROR`: Missing or malformed input (400).
- `AUTHENTICATION_ERROR`: Missing or invalid bearer token (401).
- `INVALID_CREDENTIALS`: Password mismatch (401).
- `FORBIDDEN`: Attempting to modify a post owned by someone else (403).
- `POST_NOT_FOUND`: Post does not exist or is a draft (404).
- `AUTHOR_EXISTS`: Username is already taken (409).

## 10. Automated Tests
Run the suite using pytest:
```bash
python -m pytest projects/blog-api/tests -q
```

## 11. Interactive Demo
Run the end-to-end lifecycle script to see the API in action:
```bash
python projects/blog-api/demo.py
```

## 12. Design Decisions
- **Slug Uniqueness:** Slugs are automatically derived from titles. Collisions are handled by appending an incrementing suffix (e.g., `title-2`).
- **Visibility Rules:** Drafts (`published=False`) are invisible to anonymous users and non-owning authors (404).
- **Public Routes:** Routes like `GET /posts/{id}` use an optional bearer token to determine if the viewer is the owner.
- **SQLite Performance:** Uses `StaticPool` for in-memory SQLite instances to ensure connection persistence across the request-scoped session lifecycle.
- **Security:** Standard PBKDF2-HMAC-SHA256 with 200,000 iterations and a random 32-byte salt.
