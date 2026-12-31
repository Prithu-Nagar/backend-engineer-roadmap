"""FastAPI application for the Background Job Processing MVP.

This API allows enqueuing tasks and checking their status. In a real system,
the worker would run in a separate process, but for this MVP it can be
triggered manually or via a separate thread.
"""

from __future__ import annotations

import os
from collections.abc import Generator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import JSONResponse
from job_models import Base
from job_service import JobService
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine, make_url
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE_URL = (
    f"sqlite:///{PROJECT_DIR / 'instance' / 'job_processing.sqlite3'}"
)


def database_engine(database_url: str) -> Engine:
    url = make_url(database_url)
    if url.get_backend_name() == "sqlite":
        if url.database and url.database != ":memory:":
            Path(url.database).expanduser().resolve().parent.mkdir(
                parents=True, exist_ok=True
            )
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


class EnqueueRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    job_type: str = Field(min_length=1, max_length=100)
    payload: dict[str, Any] = Field(default_factory=dict)
    max_attempts: int = Field(default=3, ge=1, le=10)


def create_app(
    *,
    database_url: str | None = None,
    initialize: bool = True,
) -> FastAPI:
    if database_url is None:
        database_url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    engine = database_engine(database_url)
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        if initialize:
            Base.metadata.create_all(engine)
        yield
        engine.dispose()

    app = FastAPI(
        title="Background Job Processing API",
        version="1.0.0",
        description="Bounded exponential retry pattern for asynchronous tasks.",
        lifespan=lifespan,
    )

    app.state.engine = engine
    app.state.session_factory = factory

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

    def service(session: Session = Depends(get_session)) -> JobService:
        return JobService(session)

    @app.exception_handler(SQLAlchemyError)
    async def database_error(_request, _exc: SQLAlchemyError):
        return JSONResponse(
            status_code=500,
            content={
                "error": {"code": "DATABASE_ERROR", "message": "Database failure."}
            },
        )

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/api/v1/jobs", status_code=201)
    def enqueue_job(payload: EnqueueRequest, svc: JobService = Depends(service)):
        job = svc.enqueue(
            job_type=payload.job_type,
            payload=payload.payload,
            max_attempts=payload.max_attempts,
        )
        return svc.job_payload(job)

    @app.get("/api/v1/jobs")
    def list_jobs(status: str | None = None, svc: JobService = Depends(service)):
        return {"items": [svc.job_payload(j) for j in svc.list_jobs(status=status)]}

    @app.get("/api/v1/jobs/{job_id}")
    def get_job(job_id: int, svc: JobService = Depends(service)):
        job = svc.get_job(job_id)
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        return svc.job_payload(job)

    return app


app = create_app()
