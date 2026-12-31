"""Password hashing and JWT helpers for the Authentication API.

Password storage uses the standard library (PBKDF2-HMAC-SHA256 with a random
salt) so the MVP needs no native password library. Access tokens are signed
JWTs via PyJWT, the same library used by the Task Manager project.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from datetime import UTC, datetime, timedelta
from typing import Any

import jwt

PBKDF2_ITERATIONS = 200_000

DEFAULT_JWT_SECRET = "local-development-secret-change-me-in-deployment"
DEFAULT_JWT_ALGORITHM = "HS256"
DEFAULT_ACCESS_TOKEN_TTL_MINUTES = 15
DEFAULT_REFRESH_TOKEN_TTL_DAYS = 7


def _generate_salt() -> bytes:
    return secrets.token_bytes(32)


def hash_password(password: str, *, salt: bytes | None = None) -> tuple[str, str]:
    """Return a ``(password_hash, salt)`` pair, both base64-ish hex strings."""
    if not password:
        raise ValueError("password is required")
    salt = salt if salt is not None else _generate_salt()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return digest.hex(), salt.hex()


def verify_password(password: str, password_hash: str, salt_hex: str) -> bool:
    """Constant-time comparison of a candidate password against a stored hash."""
    if not password:
        return False
    salt = bytes.fromhex(salt_hex)
    candidate, _ = hash_password(password, salt=salt)
    return hmac.compare_digest(candidate, password_hash)


def create_access_token(
    user: int,
    *,
    role: str,
    secret: str = DEFAULT_JWT_SECRET,
    algorithm: str = DEFAULT_JWT_ALGORITHM,
    ttl_minutes: int = DEFAULT_ACCESS_TOKEN_TTL_MINUTES,
) -> str:
    """Sign a short-lived access token carrying the user's id and role."""
    now = datetime.now(UTC)
    payload: dict[str, Any] = {
        "sub": str(user),
        "role": role,
        "iat": now,
        "exp": now + timedelta(minutes=ttl_minutes),
    }
    return jwt.encode(payload, secret, algorithm=algorithm)


def decode_access_token(
    token: str,
    *,
    secret: str = DEFAULT_JWT_SECRET,
    algorithm: str = DEFAULT_JWT_ALGORITHM,
) -> dict[str, Any]:
    """Decode and verify an access token, raising ``jwt.InvalidTokenError`` on failure."""
    return jwt.decode(token, secret, algorithms=[algorithm])


def create_refresh_token() -> tuple[str, str]:
    """Create an opaque refresh credential; return ``(jti, secret)``.

    Only the SHA-256 of the secret is persisted (see ``RefreshToken``); the raw
    value is returned once so the client can hold it as a bearer credential.
    """
    jti = secrets.token_hex(16)
    secret_value = secrets.token_urlsafe(32)
    return jti, secret_value


def refresh_token_fingerprint(secret_value: str) -> str:
    """Deterministic SHA-256 fingerprint used to look up a refresh record."""
    return hashlib.sha256(secret_value.encode("utf-8")).hexdigest()


def refresh_token_expiry(
    ttl_days: int = DEFAULT_REFRESH_TOKEN_TTL_DAYS,
) -> tuple[datetime, timedelta]:
    """Return ``(now, ttl)`` so callers and tests share one clock."""
    now = datetime.now(UTC)
    return now, timedelta(days=ttl_days)


def configured_jwt_secret() -> str:
    """Read the signing secret from the environment, with a local fallback."""
    return os.getenv("AUTH_API_JWT_SECRET", DEFAULT_JWT_SECRET)
