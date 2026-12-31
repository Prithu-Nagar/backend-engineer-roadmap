"""Repeatable offline end-to-end demonstration for the Authentication API.

Runs the full register/login/refresh/revoke flow against an in-memory SQLite
database (or a ``DATABASE_URL`` override) and prints each step's result. No
server, no network, no external services.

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

from auth_api import create_app
from fastapi import FastAPI
from fastapi.testclient import TestClient

USERNAME = "demo-user"
PASSWORD = "super-secret-12345"
ADMIN_USERNAME = "demo-admin"
PLAIN_USERNAME = "demo-plain"


def _app() -> FastAPI:
    database_url = os.getenv("DATABASE_URL", "sqlite://")
    return create_app(
        database_url=database_url, jwt_secret="demo-secret-0123456789abcdef0123456789"
    )


def _promote_admin_out_of_band(client, username: str) -> None:
    """Promote a user to admin directly in the database.

    The API has no self-promotion route, so the demo promotes the admin user
    out-of-band to exercise the RBAC-gated endpoint.
    """
    from auth_models import User
    from sqlalchemy.orm import sessionmaker

    engine = client.app.state.engine
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        user = session.query(User).filter_by(username=username).one()
        user.role = "admin"
        session.commit()


def main() -> int:
    client = TestClient(_app())
    with client:
        _run(client)
    return 0


def _run(client: TestClient) -> None:

    print("== health ==")
    print(client.get("/health").json())

    print("\n== register ==")
    register = client.post(
        "/api/v1/auth/register",
        json={"username": USERNAME, "password": PASSWORD},
    )
    print(register.status_code, register.json())

    print("\n== register admin ==")
    print(
        client.post(
            "/api/v1/auth/register",
            json={"username": ADMIN_USERNAME, "password": PASSWORD},
        ).status_code
    )

    print("\n== register plain user ==")
    print(
        client.post(
            "/api/v1/auth/register",
            json={"username": PLAIN_USERNAME, "password": PASSWORD},
        ).status_code
    )

    print("\n== login ==")
    login = client.post(
        "/api/v1/auth/login", json={"username": USERNAME, "password": PASSWORD}
    )
    print(login.status_code)
    body = login.json()
    access = body["access_token"]
    refresh = body["refresh_token"]
    print("access_token:", access[:28] + "...")
    print("refresh_token:", refresh[:28] + "...")

    print("\n== /users/me with access token ==")
    me = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {access}"})
    print(me.status_code, me.json())

    print("\n== rotate refresh token ==")
    rotated = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh})
    print(
        rotated.status_code,
        "new refresh present:",
        bool(rotated.json().get("refresh_token")),
    )
    new_refresh = rotated.json()["refresh_token"]

    print("\n== old refresh token is now revoked ==")
    reused = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh})
    print(reused.status_code, reused.json().get("error"))

    print("\n== revoke the new refresh token ==")
    revoke = client.post("/api/v1/auth/revoke", json={"refresh_token": new_refresh})
    print(revoke.status_code, revoke.text)

    print("\n== after revocation, new refresh cannot be used ==")
    expired = client.post("/api/v1/auth/refresh", json={"refresh_token": new_refresh})
    print(expired.status_code, expired.json().get("error"))

    print("\n== admin role update (RBAC) ==")
    _promote_admin_out_of_band(client, ADMIN_USERNAME)
    admin_login = client.post(
        "/api/v1/auth/login",
        json={"username": ADMIN_USERNAME, "password": PASSWORD},
    )
    admin_access = admin_login.json()["access_token"]

    # Look up demo-user id from /users/me
    user_id = me.json()["id"]
    promote = client.post(
        f"/api/v1/admin/users/{user_id}/role",
        headers={"Authorization": f"Bearer {admin_access}"},
        json={"role": "admin"},
    )
    print("admin promote ->", promote.status_code, promote.json())

    # A plain user (not the just-promoted demo-user) cannot call the admin
    # endpoint.
    plain_login = client.post(
        "/api/v1/auth/login", json={"username": PLAIN_USERNAME, "password": PASSWORD}
    )
    plain_access = plain_login.json()["access_token"]
    not_admin = client.post(
        f"/api/v1/admin/users/{user_id}/role",
        headers={"Authorization": f"Bearer {plain_access}"},
        json={"role": "user"},
    )
    print("non-admin attempt ->", not_admin.status_code, not_admin.json().get("error"))

    print("\nAll steps completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
