"""Password hashing and token helpers for the Blog API MVP.

Uses only the standard library: PBKDF2-HMAC-SHA256 with a random per-user salt
and HS256 JWTs via PyJWT (the one external dependency shared with the sibling
authentication project).
"""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from datetime import UTC, datetime, timedelta

import jwt as pyjwt

PBKDF2_ITERATIONS = 200_000
SALT_BYTES = 32
DEFAULT_JWT_SECRET = "blog-local-development-secret-change-me"
ACCESS_TTL_MINUTES = 60


def hash_password(password: str, *, salt: bytes | None = None) -> tuple[str, str]:
    """Return ``(digest_hex, salt_hex)`` for a password.

    ``salt`` may be provided to make the result deterministic (tests); a fresh
    random salt is generated otherwise.
    """
    if salt is None:
        salt = secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return digest.hex(), salt.hex()


def verify_password(password: str, digest_hex: str, salt_hex: str) -> bool:
    """Constant-time check of a password against a stored digest and salt."""
    expected, _ = hash_password(password, salt=bytes.fromhex(salt_hex))
    return hmac.compare_digest(expected, digest_hex)


def create_access_token(
    user_id: int,
    *,
    username: str,
    secret: str,
    ttl_minutes: int = ACCESS_TTL_MINUTES,
) -> str:
    """Sign a short-lived HS256 access token for an author."""
    now = datetime.now(UTC)
    payload = {
        "sub": str(user_id),
        "username": username,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=ttl_minutes)).timestamp()),
    }
    return pyjwt.encode(payload, secret, algorithm="HS256")


def decode_access_token(token: str, *, secret: str) -> dict:
    """Decode and validate an access token, raising ``pyjwt.PyJWTError``."""
    return pyjwt.decode(
        token, secret, algorithms=["HS256"], options={"require": ["exp", "sub"]}
    )


def configured_jwt_secret() -> str:
    """Return the configured HS256 secret, defaulting to a local value."""
    return os.getenv("JWT_SECRET", DEFAULT_JWT_SECRET)
