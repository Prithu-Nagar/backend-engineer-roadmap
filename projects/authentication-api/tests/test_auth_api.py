"""HTTP acceptance tests for the Authentication API."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from auth_api import create_app

SECRET = "0123456789abcdef0123456789abcdef"


@pytest.fixture()
def client(tmp_path):
    database = tmp_path / "auth-api.sqlite3"
    app = create_app(database_url=f"sqlite:///{database}", jwt_secret=SECRET)
    with TestClient(app) as test_client:
        yield test_client


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def register(client, username="alice", password="password-one-123"):
    return client.post(
        "/api/v1/auth/register", json={"username": username, "password": password}
    )


def login(client, username="alice", password="password-one-123"):
    return client.post(
        "/api/v1/auth/login", json={"username": username, "password": password}
    )


def test_health_is_public(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_register_creates_user_and_rejects_duplicates(client):
    first = register(client)
    assert first.status_code == 201
    body = first.json()
    assert body["username"] == "alice"
    assert body["role"] == "user"
    assert body["id"] is not None

    duplicate = register(client)
    assert duplicate.status_code == 409
    assert duplicate.json()["error"]["code"] == "USER_ALREADY_EXISTS"


def test_register_rejects_short_password(client):
    response = register(client, username="bob", password="short")
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_login_issues_tokens_and_rotates_refresh(client):
    register(client)
    response = login(client)
    assert response.status_code == 200
    body = response.json()
    assert body["access_token"]
    assert body["refresh_token"]
    assert body["user"]["username"] == "alice"
    assert body["token_type"] == "bearer"


def test_login_rejects_wrong_password(client):
    register(client)
    response = login(client, password="wrong-password-1234")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_CREDENTIALS"


def test_login_rejects_unknown_user(client):
    response = login(client, username="ghost")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "UNKNOWN_USER"


def test_me_requires_a_valid_token(client):
    register(client)
    unauthenticated = client.get("/api/v1/users/me")
    assert unauthenticated.status_code == 401

    access = login(client).json()["access_token"]
    me = client.get("/api/v1/users/me", headers=auth_headers(access))
    assert me.status_code == 200
    assert me.json()["username"] == "alice"


def test_me_rejects_tampered_token(client):
    register(client)
    access = login(client).json()["access_token"]
    tampered = access[:-2] + "xx"
    response = client.get("/api/v1/users/me", headers=auth_headers(tampered))
    assert response.status_code == 401


def test_refresh_rotation_invalidates_old_secret(client):
    register(client)
    original = login(client).json()["refresh_token"]

    rotated = client.post("/api/v1/auth/refresh", json={"refresh_token": original})
    assert rotated.status_code == 200
    new_secret = rotated.json()["refresh_token"]
    assert new_secret != original

    reuse = client.post("/api/v1/auth/refresh", json={"refresh_token": original})
    assert reuse.status_code == 401
    assert reuse.json()["error"]["code"] == "INVALID_REFRESH_TOKEN"


def test_revoke_refresh_token_is_idempotent(client):
    register(client)
    secret = login(client).json()["refresh_token"]

    first = client.post("/api/v1/auth/revoke", json={"refresh_token": secret})
    assert first.status_code == 204

    second = client.post("/api/v1/auth/revoke", json={"refresh_token": secret})
    assert second.status_code == 204

    cannot_refresh = client.post("/api/v1/auth/refresh", json={"refresh_token": secret})
    assert cannot_refresh.status_code == 401


def test_refresh_rejects_unknown_secret(client):
    register(client)
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": "0" * 64},
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_REFRESH_TOKEN"


def test_admin_role_update_enforces_rbac(client):
    register(client, username="bob", password="password-two-456")
    register(client, username="carol", password="password-three-789")
    register(client, username="dave", password="password-four-012")

    # Promote bob to admin out-of-band so we can exercise the RBAC gate.
    engine = client.app.state.engine
    from auth_models import User
    from sqlalchemy.orm import sessionmaker

    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        bob = session.query(User).filter_by(username="bob").one()
        bob.role = "admin"
        session.commit()

    bob_access = login(client, username="bob", password="password-two-456").json()[
        "access_token"
    ]
    target_id = login(client, username="dave", password="password-four-012").json()[
        "user"
    ]["id"]

    promote = client.post(
        f"/api/v1/admin/users/{target_id}/role",
        headers=auth_headers(bob_access),
        json={"role": "admin"},
    )
    assert promote.status_code == 200
    assert promote.json()["role"] == "admin"

    # A plain user cannot reach the admin endpoint.
    carol_access = login(
        client, username="carol", password="password-three-789"
    ).json()["access_token"]
    denied = client.post(
        f"/api/v1/admin/users/{target_id}/role",
        headers=auth_headers(carol_access),
        json={"role": "user"},
    )
    assert denied.status_code == 403
    assert denied.json()["error"]["code"] == "FORBIDDEN"
