"""Service layer for the Authentication API.

Keeps password verification, token issuance, refresh rotation, and revocation
out of the HTTP layer. All methods operate on a caller-owned
``sqlalchemy.orm.Session`` and flush without committing — the caller owns the
transaction boundary.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from auth_models import RefreshToken, User
from auth_security import (
    create_access_token,
    create_refresh_token,
    decode_access_token,
    hash_password,
    refresh_token_expiry,
    refresh_token_fingerprint,
    verify_password,
)
from sqlalchemy import select
from sqlalchemy.orm import Session


class UserAlreadyExistsError(ValueError):
    """Raised when a username is already registered."""


class UnknownUserError(LookupError):
    """Raised when a username has no registered identity."""


class InvalidCredentialsError(ValueError):
    """Raised when the supplied password does not match the registered user."""


class InvalidRefreshTokenError(ValueError):
    """Raised when a refresh token is unknown, expired, or revoked."""


REQUIRED_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 80
REQUIRED_PASSWORD_LENGTH = 12
MAX_PASSWORD_LENGTH = 128


def _validate_username(username: str) -> str:
    username = (username or "").strip()
    if not (REQUIRED_USERNAME_LENGTH <= len(username) <= MAX_USERNAME_LENGTH):
        raise ValueError("username must be between 3 and 80 characters")
    if any(ch.isspace() for ch in username):
        raise ValueError("username must not contain whitespace")
    return username.lower()


def _validate_password(password: str) -> None:
    if not (REQUIRED_PASSWORD_LENGTH <= len(password) <= MAX_PASSWORD_LENGTH):
        raise ValueError("password must be between 12 and 128 characters")


class AuthService:
    """Coordinates the user + refresh-token store behind a small API."""

    def __init__(
        self,
        session: Session,
        *,
        jwt_secret: str,
        access_ttl_minutes: int = 15,
        refresh_ttl_days: int = 7,
    ) -> None:
        self.session = session
        self.jwt_secret = jwt_secret
        self.access_ttl_minutes = access_ttl_minutes
        self.refresh_ttl_days = refresh_ttl_days

    # ----- user lifecycle ---------------------------------------------------

    def register_user(self, *, username: str, password: str) -> User:
        username = _validate_username(username)
        _validate_password(password)
        existing = self.get_user_by_username(username)
        if existing is not None:
            raise UserAlreadyExistsError(username)

        password_hash, salt_hex = hash_password(password)
        user = User(username=username, password_hash=password_hash, salt=salt_hex)
        self.session.add(user)
        self.session.flush()
        return user

    def get_user_by_username(self, username: str) -> User | None:
        username = username.strip().lower() if isinstance(username, str) else ""
        if not username:
            return None
        return self.session.execute(
            select(User).where(User.username == username)
        ).scalar_one_or_none()

    def authenticate(self, *, username: str, password: str) -> User:
        user = self.get_user_by_username(username)
        if user is None:
            raise UnknownUserError(username)
        if not verify_password(password, user.password_hash, user.salt):
            raise InvalidCredentialsError(username)
        return user

    # ----- access tokens ----------------------------------------------------

    def issue_access_token(self, user: User) -> str:
        return create_access_token(
            user.id,
            role=user.role,
            secret=self.jwt_secret,
            ttl_minutes=self.access_ttl_minutes,
        )

    def verify_access_token(self, token: str) -> dict[str, Any]:
        return decode_access_token(token, secret=self.jwt_secret)

    def get_user_for_access_token(self, token: str) -> User:
        payload = self.verify_access_token(token)
        sub = payload.get("sub")
        user = self.session.get(User, int(sub)) if sub is not None else None
        if user is None:
            raise UnknownUserError(sub or "")
        return user

    # ----- refresh tokens ---------------------------------------------------

    def create_refresh_token(
        self, user: User, *, rotate_existing: bool = False
    ) -> dict[str, Any]:
        if rotate_existing:
            self.revoke_user_refresh_tokens(user.id)
        jti, secret_value = create_refresh_token()
        now, ttl = refresh_token_expiry(self.refresh_ttl_days)
        record = RefreshToken(
            user_id=user.id,
            jti=jti,
            token_hash=refresh_token_fingerprint(secret_value),
            expires_at=now + ttl,
        )
        self.session.add(record)
        self.session.flush()
        return {
            "refresh_token": secret_value,
            "expires_at": (now + ttl).isoformat().replace("+00:00", "Z"),
            "ttl_days": self.refresh_ttl_days,
        }

    def rotate_refresh_token(self, presented: str) -> dict[str, Any]:
        """Exchange a presented refresh secret for a fresh pair of tokens."""
        record = self._find_active_refresh(presented)
        if record is None:
            raise InvalidRefreshTokenError("unknown, expired, or revoked refresh token")
        user = self.session.get(User, record.user_id)
        if user is None:
            raise InvalidRefreshTokenError("refresh token owner no longer exists")
        record.revoked_at = datetime.now(UTC)
        self.session.flush()

        rotation = self.create_refresh_token(user, rotate_existing=False)
        return {
            "user": self.user_payload(user),
            "access_token": self.issue_access_token(user),
            "refresh_token": rotation["refresh_token"],
            "refresh_expires_at": rotation["expires_at"],
            "ttl_days": rotation["ttl_days"],
        }

    def revoke_refresh_token(self, presented: str) -> bool:
        """Revoke one presented refresh secret. Idempotent: returns whether a
        live record existed."""
        record = self._find_active_refresh(presented)
        if record is None:
            return False
        record.revoked_at = datetime.now(UTC)
        self.session.flush()
        return True

    def revoke_user_refresh_tokens(self, user_id: int) -> int:
        records = (
            self.session.execute(
                select(RefreshToken).where(
                    RefreshToken.user_id == user_id,
                    RefreshToken.revoked_at.is_(None),
                )
            )
            .scalars()
            .all()
        )
        stamp = datetime.now(UTC)
        for record in records:
            record.revoked_at = stamp
        self.session.flush()
        return len(records)

    def _find_active_refresh(self, presented: str) -> RefreshToken | None:
        fingerprint = refresh_token_fingerprint(presented)
        record = self.session.execute(
            select(RefreshToken).where(
                RefreshToken.token_hash == fingerprint,
                RefreshToken.revoked_at.is_(None),
            )
        ).scalar_one_or_none()
        if record is None:
            return None
        expiry = record.expires_at
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=UTC)
        if expiry < datetime.now(UTC):
            return None
        return record

    # ----- user payload -----------------------------------------------------

    @staticmethod
    def user_payload(user: User) -> dict[str, Any]:
        created = user.created_at
        if created is not None and created.tzinfo is None:
            created = created.replace(tzinfo=UTC)
        return {
            "id": user.id,
            "username": user.username,
            "role": user.role,
            "created_at": (
                created.isoformat().replace("+00:00", "Z")
                if created is not None
                else None
            ),
        }
