"""Repeatable offline end-to-end demonstration for the Blog API.

Runs the author -> post -> comment -> publish/unpublish flow against an
in-memory SQLite database and prints each step's result. No server, no
network, no external services.

Run it from this directory::

    python demo.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from blog_api import create_app
from fastapi.testclient import TestClient

AUTHOR = "writer-01"
PASSWORD = "writer-secret-123"


def _app() -> TestClient:
    database_url = os.getenv("DATABASE_URL", "sqlite://")
    app = create_app(
        database_url=database_url,
        jwt_secret="demo-secret-0123456789abcdef0123456789",
    )
    return TestClient(app)


def _bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def _print(label: str, response) -> None:
    print(f"\n== {label} ==")
    print(
        response.status_code,
        response.json() if response.status_code != 204 else "(no body)",
    )


def main() -> int:
    client = _app()
    with client:
        _run(client)
    return 0


def _run(client: TestClient) -> None:
    _print("health", client.get("/health"))

    _print(
        "create author",
        client.post(
            "/api/v1/authors",
            json={
                "username": AUTHOR,
                "password": PASSWORD,
            },
        ),
    )

    login = client.post(
        "/api/v1/login",
        json={
            "username": AUTHOR,
            "password": PASSWORD,
        },
    )
    _print("login", login)
    access = login.json()["access_token"]
    headers = _bearer(access)

    post = client.post(
        "/api/v1/posts",
        json={
            "title": "Hello, World",
            "body": "A small post about getting started with the blog API.",
            "tags": ["intro", "api"],
            "published": True,
        },
        headers=headers,
    )
    _print("create post", post)
    post_id = post.json()["id"]

    _print("list posts", client.get("/api/v1/posts"))
    _print(
        "list posts by tag 'intro'",
        client.get("/api/v1/posts", params={"tag": "intro"}),
    )
    _print("get post", client.get(f"/api/v1/posts/{post_id}"))

    comment = client.post(
        f"/api/v1/posts/{post_id}/comments",
        json={
            "body": "Nice write-up!",
            "display_name": "reader",
        },
    )
    _print("add comment", comment)
    _print("list comments", client.get(f"/api/v1/posts/{post_id}/comments"))

    update = client.post(
        f"/api/v1/posts/{post_id}",
        json={
            "published": False,
        },
        headers=headers,
    )
    _print("unpublish post", update)

    _print("anonymous user cannot see draft", client.get(f"/api/v1/posts/{post_id}"))
    _print(
        "owner can still see draft",
        client.get(f"/api/v1/posts/{post_id}", headers=headers),
    )

    delete = client.delete(f"/api/v1/posts/{post_id}", headers=headers)
    _print("delete post", delete)

    print("\nAll steps completed.")


if __name__ == "__main__":
    sys.exit(main())
