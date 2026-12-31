"""HTTP acceptance tests for the Blog API."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from blog_api import create_app

SECRET = "0123456789abcdef0123456789abcdef"
AUTHOR = "writer-01"
PASSWORD = "writer-secret-123"


@pytest.fixture()
def client(tmp_path):
    database = tmp_path / "blog-api.sqlite3"
    app = create_app(database_url=f"sqlite:///{database}", jwt_secret=SECRET)
    with TestClient(app) as test_client:
        yield test_client


def bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def register_author(client, username=AUTHOR, password=PASSWORD) -> dict:
    response = client.post(
        "/api/v1/authors", json={"username": username, "password": password}
    )
    assert response.status_code == 201
    return response.json()


def login(client, username=AUTHOR, password=PASSWORD) -> str:
    response = client.post(
        "/api/v1/login", json={"username": username, "password": password}
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def make_post(client, access: str, **overrides) -> dict:
    payload = {
        "title": "Hello, World",
        "body": "A small post about getting started with the blog API.",
        "tags": ["intro", "api"],
        "published": True,
    }
    payload.update(overrides)
    response = client.post("/api/v1/posts", json=payload, headers=bearer(access))
    assert response.status_code == 201, response.text
    return response.json()


def test_health_is_public(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_author_lifecycle(client):
    created = register_author(client)
    assert created["username"] == AUTHOR
    assert created["id"] is not None

    duplicate = client.post(
        "/api/v1/authors", json={"username": AUTHOR, "password": PASSWORD}
    )
    assert duplicate.status_code == 409
    assert duplicate.json()["error"]["code"] == "AUTHOR_EXISTS"


def test_author_rejects_short_password(client):
    response = client.post(
        "/api/v1/authors", json={"username": "shortpass", "password": "short"}
    )
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_login_issues_token_and_rejects_wrong_credentials(client):
    register_author(client)
    token = login(client)
    assert token  # non-empty access token

    wrong = client.post(
        "/api/v1/login", json={"username": AUTHOR, "password": "wrong-password-1"}
    )
    assert wrong.status_code == 401
    assert wrong.json()["error"]["code"] == "INVALID_CREDENTIALS"

    unknown = client.post(
        "/api/v1/login", json={"username": "ghost", "password": PASSWORD}
    )
    assert unknown.status_code == 404


def test_post_requires_bearer(client):
    register_author(client)
    response = client.post(
        "/api/v1/posts",
        json={"title": "No token", "body": "This should be rejected."},
    )
    assert response.status_code == 401


def test_post_creates_and_lists(client):
    register_author(client)
    access = login(client)
    post = make_post(client, access)
    assert post["title"] == "Hello, World"
    assert post["slug"] == "hello-world"
    assert post["tags"] == ["api", "intro"]
    assert post["published"] is True

    listing = client.get("/api/v1/posts").json()["items"]
    assert len(listing) == 1
    assert listing[0]["id"] == post["id"]


def test_duplicate_titles_get_unique_slugs(client):
    register_author(client)
    access = login(client)
    first = make_post(client, access, title="Same Title")
    second = make_post(client, access, title="Same Title")
    assert first["slug"] == "same-title"
    assert second["slug"] == "same-title-2"

    by_tag = client.get("/api/v1/posts", params={"tag": "intro"}).json()["items"]
    assert {p["id"] for p in by_tag} == {first["id"], second["id"]}


def test_draft_visibility_and_update(client):
    register_author(client)
    access = login(client)
    draft = make_post(client, access, title="Draft Post", published=False, tags=[])

    anonymous = client.get(f"/api/v1/posts/{draft['id']}")
    assert anonymous.status_code == 404

    owner = client.get(f"/api/v1/posts/{draft['id']}", headers=bearer(access))
    assert owner.status_code == 200
    assert owner.json()["published"] is False

    updated = client.post(
        f"/api/v1/posts/{draft['id']}", json={"published": True}, headers=bearer(access)
    )
    assert updated.status_code == 200
    assert updated.json()["published"] is True
    assert updated.json()["updated_at"] is not None


def test_owner_only_may_edit_or_delete(client):
    register_author(client)
    owner_access = login(client)
    post = make_post(client, owner_access)

    register_author(client, username="other-02")
    other_access = login(client, "other-02")

    deny_update = client.post(
        f"/api/v1/posts/{post['id']}",
        json={"body": "Hijack attempt."},
        headers=bearer(other_access),
    )
    assert deny_update.status_code == 403
    assert deny_update.json()["error"]["code"] == "FORBIDDEN"

    deny_delete = client.delete(
        f"/api/v1/posts/{post['id']}", headers=bearer(other_access)
    )
    assert deny_delete.status_code == 403

    delete = client.delete(f"/api/v1/posts/{post['id']}", headers=bearer(owner_access))
    assert delete.status_code == 204
    gone = client.get(f"/api/v1/posts/{post['id']}")
    assert gone.status_code == 404


def test_comments_on_published_post(client):
    register_author(client)
    access = login(client)
    post = make_post(client, access)

    comment = client.post(
        f"/api/v1/posts/{post['id']}/comments",
        json={"body": "Nice write-up!", "display_name": "reader"},
    )
    assert comment.status_code == 201
    assert comment.json()["display_name"] == "reader"

    listed = client.get(f"/api/v1/posts/{post['id']}/comments").json()["items"]
    assert len(listed) == 1
    assert listed[0]["body"] == "Nice write-up!"


def test_comments_rejected_on_draft(client):
    register_author(client)
    access = login(client)
    draft = make_post(client, access, title="Draft", published=False, tags=[])
    response = client.post(
        f"/api/v1/posts/{draft['id']}/comments", json={"body": "Too early."}
    )
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "POST_NOT_FOUND"


def test_comments_use_bearer_identity_when_present(client):
    register_author(client)
    access = login(client)
    post = make_post(client, access)
    comment = client.post(
        f"/api/v1/posts/{post['id']}/comments",
        json={"body": "Signed comment."},
        headers=bearer(access),
    )
    assert comment.status_code == 201
    assert comment.json()["display_name"] == AUTHOR


def test_invalid_token_on_public_route_means_anonymous(client):
    register_author(client)
    # A malformed bearer on a public route is treated as "anonymous", so a
    # missing post surfaces as 404 rather than 401.
    response = client.get("/api/v1/posts/1", headers=bearer("garbage.token.value"))
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "POST_NOT_FOUND"


def test_tampered_bearer_on_owner_route(client):
    register_author(client)
    response = client.post(
        "/api/v1/posts",
        json={"title": "Tampered", "body": "Should fail authentication."},
        headers=bearer("tampered.token.value"),
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTHENTICATION_ERROR"
