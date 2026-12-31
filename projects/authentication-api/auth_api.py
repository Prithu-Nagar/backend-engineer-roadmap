"""Standalone FastAPI application for the Authentication API MVP.

Mirrors the structural conventions of the sibling Expense Tracker project:
an independently-configured ``create_app`` factory, a request-scoped session,
centralized error handlers, and a bearer-token + RBAC dependency chain.
"""

from __future__ import annotations

import os
from collections.abc import Generator
from contextlib import asynccontextmanager
from pathlib import Path

import jwt as pyjwt
from auth_models import Base, User
from auth_roles import ROLE_ADMIN, assign_role_to_user, has_required_role
from auth_security import configured_jwt_secret
from auth_service import (
    AuthService,
    InvalidCredentialsError,
    InvalidRefreshTokenError,
    UnknownUserError,
    UserAlreadyExistsError,
)
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine, make_url
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE_URL = f"sqlite:///{PROJECT_DIR / 'instance' / 'auth_api.sqlite3'}"


def database_engine(database_url: str) -> Engine:
    """Build an independent engine; enforce SQLite foreign keys."""
    url = make_url(database_url)
    if url.get_backend_name() == "sqlite":
        if url.database and url.database != ":memory:":
            Path(url.database).expanduser().resolve().parent.mkdir(
                parents=True, exist_ok=True
            )
        # A private in-memory database must be shared by every connection in
        # the pool; StaticPool keeps a single connection alive for that.
        kwargs: dict = {"connect_args": {"check_same_thread": False}}
        if not url.database or url.database == ":memory:":
            kwargs["poolclass"] = StaticPool
        engine = create_engine(database_url, **kwargs)

        @event.listens_for(engine, "connect")
        def _enable_sqlite_foreign_keys(connection, _record):
            cursor = connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

        return engine
    return create_engine(database_url, pool_pre_ping=True)


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=12, max_length=128)
    email: str | None = Field(default=None, max_length=255)


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=80)
    password: str = Field(min_length=1, max_length=256)


class RefreshRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    refresh_token: str = Field(min_length=32, max_length=256)


class RevokeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    refresh_token: str = Field(min_length=32, max_length=256)


class RoleUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: str = Field(pattern="^(admin|user)$")


def create_app(
    *,
    database_url: str | None = None,
    jwt_secret: str | None = None,
    initialize: bool = True,
) -> FastAPI:
    database_url = database_url or os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    jwt_secret = jwt_secret or configured_jwt_secret()

    engine = database_engine(database_url)
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        if initialize:
            Base.metadata.create_all(engine)
        yield
        engine.dispose()

    app = FastAPI(
        title="Authentication API",
        version="1.0.0",
        description="User registration, JWT access/refresh rotation, and RBAC MVP.",
        lifespan=lifespan,
    )
    app.state.engine = engine
    app.state.session_factory = factory
    app.state.jwt_secret = jwt_secret

    bearer = HTTPBearer(auto_error=False)

    def get_session() -> Generator[Session, None, None]:
        session = factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def service(
        session: Session = Depends(get_session),
    ) -> AuthService:
        return AuthService(session, jwt_secret=jwt_secret)

    def bearer_credentials(
        credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    ) -> str:
        if credentials is None or credentials.scheme.lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="A bearer token is required.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return credentials.credentials

    def authenticated_user(
        svc: AuthService = Depends(service),
        token: str = Depends(bearer_credentials),
    ) -> User:
        try:
            return svc.get_user_for_access_token(token)
        except (InvalidCredentialsError, UnknownUserError, ValueError) as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired access token.",
                headers={"WWW-Authenticate": "Bearer"},
            ) from exc
        except pyjwt.PyJWTError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired access token.",
                headers={"WWW-Authenticate": "Bearer"},
            ) from exc

    @app.exception_handler(HTTPException)
    async def http_error(_request, exc: HTTPException):
        code_map = {
            401: "AUTHENTICATION_ERROR",
            403: "FORBIDDEN",
            404: "NOT_FOUND",
            409: "CONFLICT",
        }
        code = code_map.get(exc.status_code, "REQUEST_ERROR")
        message = exc.detail if isinstance(exc.detail, str) else "Request failed."
        headers = exc.headers or {}
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": code, "message": message}},
            headers=headers,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error(_request, exc: RequestValidationError):
        details = {
            ".".join(str(p) for p in err["loc"] if p != "body"): err["msg"]
            for err in exc.errors()
        }
        return JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "The request contains invalid fields.",
                    "details": details,
                }
            },
        )

    @app.exception_handler(IntegrityError)
    async def integrity_error(_request, _exc: IntegrityError):
        return JSONResponse(
            status_code=409,
            content={"error": {"code": "CONFLICT", "message": "Database conflict."}},
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error(_request, _exc: SQLAlchemyError):
        return JSONResponse(
            status_code=500,
            content={
                "error": {"code": "DATABASE_ERROR", "message": "Database failure."}
            },
        )

    @app.exception_handler(UserAlreadyExistsError)
    async def user_exists(_request, _exc: UserAlreadyExistsError):
        return JSONResponse(
            status_code=409,
            content={
                "error": {
                    "code": "USER_ALREADY_EXISTS",
                    "message": "A user with this username already exists.",
                }
            },
        )

    @app.exception_handler(InvalidCredentialsError)
    async def invalid_credentials(_request, _exc: InvalidCredentialsError):
        return JSONResponse(
            status_code=401,
            content={
                "error": {
                    "code": "INVALID_CREDENTIALS",
                    "message": "The supplied credentials were not accepted.",
                }
            },
        )

    @app.exception_handler(UnknownUserError)
    async def unknown_user(_request, _exc: UnknownUserError):
        return JSONResponse(
            status_code=404,
            content={
                "error": {
                    "code": "UNKNOWN_USER",
                    "message": "No registered user matches the supplied username.",
                }
            },
        )

    @app.exception_handler(InvalidRefreshTokenError)
    async def invalid_refresh(_request, _exc: InvalidRefreshTokenError):
        return JSONResponse(
            status_code=401,
            content={
                "error": {
                    "code": "INVALID_REFRESH_TOKEN",
                    "message": "The refresh token is unknown, expired, or revoked.",
                }
            },
        )

    # ----- routes -----------------------------------------------------------

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/api/v1/auth/register", status_code=201)
    def register(
        payload: RegisterRequest,
        svc: AuthService = Depends(service),
    ):
        user = svc.register_user(username=payload.username, password=payload.password)
        return svc.user_payload(user)

    @app.post("/api/v1/auth/login")
    def login(
        payload: LoginRequest,
        svc: AuthService = Depends(service),
    ):
        user = svc.authenticate(username=payload.username, password=payload.password)
        rotation = svc.create_refresh_token(user, rotate_existing=True)
        return {
            "user": svc.user_payload(user),
            "access_token": svc.issue_access_token(user),
            "token_type": "bearer",
            "refresh_token": rotation["refresh_token"],
            "refresh_expires_at": rotation["expires_at"],
            "ttl_days": rotation["ttl_days"],
        }

    @app.post("/api/v1/auth/refresh")
    def refresh(
        payload: RefreshRequest,
        svc: AuthService = Depends(service),
    ):
        return svc.rotate_refresh_token(payload.refresh_token)

    @app.post("/api/v1/auth/revoke", status_code=204)
    def revoke(
        payload: RevokeRequest,
        svc: AuthService = Depends(service),
    ):
        svc.revoke_refresh_token(payload.refresh_token)

    @app.get("/api/v1/users/me")
    def me(
        user: User = Depends(authenticated_user),
        svc: AuthService = Depends(service),
    ):
        return svc.user_payload(user)

    @app.post("/api/v1/admin/users/{user_id}/role", status_code=200)
    def set_role(
        user_id: int,
        payload: RoleUpdateRequest,
        admin: User = Depends(authenticated_user),
        svc: AuthService = Depends(service),
        session: Session = Depends(get_session),
    ):
        if not has_required_role({"role": admin.role}, ROLE_ADMIN):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Administrator role required.",
            )
        target = session.get(User, user_id)
        if target is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )
        assign_role_to_user(target, payload.role)
        return {"id": target.id, "username": target.username, "role": target.role}

    return app


app = create_app()
