"""Standalone FastAPI application for the Blog API MVP.

Mirrors the sibling Authentication API project: an independently-configured
``create_app`` factory, a request-scoped session, centralized error handlers,
and a bearer-token dependency for author-scoped routes.
"""

from __future__ import annotations

import os
from collections.abc import Generator
from contextlib import asynccontextmanager
from pathlib import Path

import jwt as pyjwt
from blog_models import Author, Base
from blog_security import configured_jwt_secret
from blog_service import (
    AuthorAlreadyExistsError,
    BlogService,
    ForbiddenError,
    InvalidCredentialsError,
    PostNotFoundError,
    UnknownUserError,
    UnpublishedPostError,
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
DEFAULT_DATABASE_URL = f"sqlite:///{PROJECT_DIR / 'instance' / 'blog_api.sqlite3'}"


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


# ----- request/response models -------------------------------------------


class AuthorRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=12, max_length=128)


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=80)
    password: str = Field(min_length=1, max_length=256)


class PostRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=3, max_length=200)
    body: str = Field(min_length=10)
    tags: list[str] = Field(default_factory=list, max_length=10)
    published: bool = True


class PostUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=3, max_length=200)
    body: str | None = Field(default=None, min_length=10)
    tags: list[str] | None = Field(default=None, max_length=10)
    published: bool | None = None


class CommentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    body: str = Field(min_length=1, max_length=2000)
    display_name: str = Field(default="", max_length=80)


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
        title="Blog API",
        version="1.0.0",
        description="Authors, posts, tags, and comments with bearer-token author scoping.",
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
    ) -> BlogService:
        return BlogService(session, jwt_secret=jwt_secret)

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

    def authenticated_author(
        svc: BlogService = Depends(service),
        token: str = Depends(bearer_credentials),
    ) -> Author:
        try:
            return svc.author_for_access_token(token)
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

    def optional_author(
        svc: BlogService = Depends(service),
        credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    ) -> Author | None:
        """An author when a bearer token is supplied and valid, else ``None``.

        Public routes (list, view, comment) need the caller only to see
        drafts they own; a missing token simply means "anonymous".
        """
        if credentials is None or credentials.scheme.lower() != "bearer":
            return None
        try:
            return svc.author_for_access_token(credentials.credentials)
        except (
            InvalidCredentialsError,
            UnknownUserError,
            ValueError,
            pyjwt.PyJWTError,
        ):
            return None

    # ----- error handlers --------------------------------------------------

    @app.exception_handler(HTTPException)
    async def http_error(_request, exc: HTTPException):
        code_map = {
            400: "VALIDATION_ERROR",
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

    @app.exception_handler(ValueError)
    async def value_error(_request, exc: ValueError):
        return JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": str(exc) or "The request contains invalid fields.",
                }
            },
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
            content={
                "error": {
                    "code": "CONFLICT",
                    "message": "A database conflict occurred.",
                }
            },
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error(_request, _exc: SQLAlchemyError):
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": "DATABASE_ERROR",
                    "message": "Database failure.",
                }
            },
        )

    @app.exception_handler(AuthorAlreadyExistsError)
    async def author_exists(_request, _exc: AuthorAlreadyExistsError):
        return JSONResponse(
            status_code=409,
            content={
                "error": {
                    "code": "AUTHOR_EXISTS",
                    "message": "An author with this username already exists.",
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
                    "message": "No author matches the supplied identifier.",
                }
            },
        )

    @app.exception_handler(PostNotFoundError)
    async def post_not_found(_request, _exc: PostNotFoundError):
        return JSONResponse(
            status_code=404,
            content={
                "error": {
                    "code": "POST_NOT_FOUND",
                    "message": "No published post matches the supplied identifier.",
                }
            },
        )

    @app.exception_handler(UnpublishedPostError)
    async def unpublished(_request, _exc: UnpublishedPostError):
        return JSONResponse(
            status_code=404,
            content={
                "error": {
                    "code": "POST_NOT_FOUND",
                    "message": "The post is not available for public comments.",
                }
            },
        )

    @app.exception_handler(ForbiddenError)
    async def forbidden(_request, _exc: ForbiddenError):
        return JSONResponse(
            status_code=403,
            content={
                "error": {
                    "code": "FORBIDDEN",
                    "message": "You do not own this post.",
                }
            },
        )

    # ----- routes ----------------------------------------------------------

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/api/v1/authors", status_code=201)
    def create_author(
        payload: AuthorRequest,
        svc: BlogService = Depends(service),
    ):
        author = svc.create_author(username=payload.username, password=payload.password)
        return svc.author_payload(author)

    @app.post("/api/v1/login")
    def login(
        payload: LoginRequest,
        svc: BlogService = Depends(service),
    ):
        author = svc.authenticate(username=payload.username, password=payload.password)
        return {
            "author": svc.author_payload(author),
            "access_token": svc.issue_access_token(author),
            "token_type": "bearer",
        }

    @app.post("/api/v1/posts", status_code=201)
    def create_post(
        payload: PostRequest,
        author: Author = Depends(authenticated_author),
        svc: BlogService = Depends(service),
    ):
        post = svc.create_post(
            author,
            title=payload.title,
            body=payload.body,
            tags=payload.tags,
            published=payload.published,
        )
        return svc.post_payload(post)

    @app.get("/api/v1/posts")
    def list_posts(
        tag: str | None = None,
        svc: BlogService = Depends(service),
    ):
        return {"items": [svc.post_payload(p) for p in svc.list_posts(tag_name=tag)]}

    @app.get("/api/v1/posts/{post_id}")
    def get_post(
        post_id: int,
        svc: BlogService = Depends(service),
        viewer: Author | None = Depends(optional_author),
    ):
        return svc.post_payload(svc.get_post(post_id, viewer=viewer))

    @app.post("/api/v1/posts/{post_id}", status_code=200)
    def update_post(
        post_id: int,
        payload: PostUpdateRequest,
        author: Author = Depends(authenticated_author),
        svc: BlogService = Depends(service),
    ):
        post = svc.update_post(
            author,
            post_id,
            title=payload.title,
            body=payload.body,
            tags=payload.tags,
            published=payload.published,
        )
        return svc.post_payload(post)

    @app.delete("/api/v1/posts/{post_id}", status_code=204)
    def delete_post(
        post_id: int,
        author: Author = Depends(authenticated_author),
        svc: BlogService = Depends(service),
    ):
        svc.delete_post(author, post_id)

    @app.get("/api/v1/posts/{post_id}/comments")
    def list_comments(
        post_id: int,
        svc: BlogService = Depends(service),
    ):
        return {"items": [svc.comment_payload(c) for c in svc.list_comments(post_id)]}

    @app.post("/api/v1/posts/{post_id}/comments", status_code=201)
    def add_comment(
        post_id: int,
        payload: CommentRequest,
        svc: BlogService = Depends(service),
        commenter: Author | None = Depends(optional_author),
    ):
        comment = svc.add_comment(
            post_id,
            body=payload.body,
            display_name=payload.display_name,
            author=commenter,
        )
        return svc.comment_payload(comment)

    return app


app = create_app()
