"""Standalone FastAPI application for the Expense Tracker MVP."""

from __future__ import annotations

import hmac
import os
from collections.abc import Generator
from contextlib import asynccontextmanager
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Annotated

from crud import (
    Base,
    Expense,
    User,
    create_expense,
    delete_expense,
    get_expense,
    list_expenses,
    update_expense,
)
from fastapi import Depends, FastAPI, HTTPException, Query, Request, Response, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field, field_validator
from reporting import summarize_expenses
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, make_url
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE_URL = (
    f"sqlite:///{PROJECT_DIR / 'instance' / 'expense_tracker.sqlite3'}"
)
DEFAULT_TOKEN = "local-development-token"


def database_engine(database_url: str) -> Engine:
    """Build an independent engine and enforce SQLite foreign keys."""
    url = make_url(database_url)
    if url.get_backend_name() == "sqlite":
        if url.database and url.database != ":memory:":
            Path(url.database).expanduser().resolve().parent.mkdir(
                parents=True, exist_ok=True
            )
        engine = create_engine(
            database_url,
            connect_args={"check_same_thread": False},
        )
        from sqlalchemy import event

        @event.listens_for(engine, "connect")
        def enable_sqlite_foreign_keys(connection, _record):
            cursor = connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

        return engine
    return create_engine(database_url, pool_pre_ping=True)


def initialize_database(engine: Engine, *, owner_id: int, owner_name: str) -> None:
    """Create the project-owned schema and its configured local owner."""
    if owner_id < 1:
        raise ValueError("EXPENSE_TRACKER_OWNER_ID must be positive")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine)
    with factory.begin() as session:
        owner = session.get(User, owner_id)
        if owner is None:
            session.add(User(id=owner_id, username=owner_name))


class ExpenseInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str = Field(min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    expense_date: date

    @field_validator("category")
    @classmethod
    def clean_category(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Category must not be empty.")
        return value

    @field_validator("description")
    @classmethod
    def clean_description(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = value.strip()
        return value or None


class ExpensePatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amount: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    category: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    expense_date: date | None = None

    @field_validator("category")
    @classmethod
    def clean_category(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Category must not be empty.")
        return value

    @field_validator("description")
    @classmethod
    def clean_description(cls, value: str | None) -> str | None:
        return value.strip() or None if value is not None else None


def _utc_timestamp(value: datetime | None) -> str | None:
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    else:
        value = value.astimezone(UTC)
    return value.isoformat().replace("+00:00", "Z")


def expense_payload(expense: Expense) -> dict[str, object]:
    return {
        "id": expense.id,
        "amount": f"{expense.amount:.2f}",
        "category": expense.category,
        "description": expense.description,
        "expense_date": expense.expense_date.isoformat(),
        "created_at": _utc_timestamp(expense.created_at),
        "updated_at": _utc_timestamp(expense.updated_at),
    }


def create_app(
    *,
    database_url: str | None = None,
    api_token: str | None = None,
    owner_id: int | None = None,
    owner_name: str | None = None,
    initialize: bool = True,
) -> FastAPI:
    """Create an independently configured Expense Tracker API instance."""
    database_url = database_url or os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    api_token = api_token or os.getenv("EXPENSE_TRACKER_API_TOKEN", DEFAULT_TOKEN)
    owner_id = (
        owner_id
        if owner_id is not None
        else int(os.getenv("EXPENSE_TRACKER_OWNER_ID", "1"))
    )
    owner_name = owner_name or os.getenv("EXPENSE_TRACKER_OWNER_NAME", "local-owner")
    if not api_token.strip():
        raise ValueError("EXPENSE_TRACKER_API_TOKEN must not be empty")
    engine = database_engine(database_url)
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        if initialize:
            initialize_database(engine, owner_id=owner_id, owner_name=owner_name)
        yield
        engine.dispose()

    app = FastAPI(
        title="Expense Tracker API",
        version="1.0.0",
        description="Single-configured-owner expense tracking MVP.",
        lifespan=lifespan,
    )
    app.state.engine = engine
    app.state.session_factory = factory
    app.state.owner_id = owner_id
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

    def authenticated_owner(
        credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    ) -> int:
        if credentials is None or credentials.scheme.lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="A valid bearer token is required.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        if not hmac.compare_digest(credentials.credentials, api_token):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="A valid bearer token is required.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return owner_id

    @app.exception_handler(HTTPException)
    async def http_error(_request: Request, exc: HTTPException):
        code = (
            "NOT_FOUND"
            if exc.status_code == 404
            else ("AUTHENTICATION_ERROR" if exc.status_code == 401 else "REQUEST_ERROR")
        )
        message = (
            exc.detail
            if isinstance(exc.detail, str)
            else "The request could not be completed."
        )
        headers = exc.headers or {}
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": code, "message": message}},
            headers=headers,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error(_request: Request, exc: RequestValidationError):
        details = {
            ".".join(str(part) for part in error["loc"] if part != "body"): error["msg"]
            for error in exc.errors()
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
    async def integrity_error(_request: Request, _exc: IntegrityError):
        return JSONResponse(
            status_code=409,
            content={
                "error": {
                    "code": "CONFLICT",
                    "message": "The operation conflicts with stored data.",
                }
            },
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error(_request: Request, _exc: SQLAlchemyError):
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": "DATABASE_ERROR",
                    "message": "The operation could not be completed.",
                }
            },
        )

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/api/v1/expenses", status_code=201)
    def create_expense_route(
        payload: ExpenseInput,
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
    ):
        expense = create_expense(session, owner_id=owner, **payload.model_dump())
        session.flush()
        return expense_payload(expense)

    @app.get("/api/v1/expenses")
    def list_expenses_route(
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
        category: str | None = None,
        start_date: date | None = None,
        end_date: date | None = None,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
    ):
        if start_date and end_date and start_date > end_date:
            raise HTTPException(400, detail="start_date must be on or before end_date")
        rows = list_expenses(
            session,
            owner_id=owner,
            category=category,
            start_date=start_date,
            end_date=end_date,
            limit=limit,
            offset=offset,
        )
        return {
            "items": [expense_payload(row) for row in rows],
            "limit": limit,
            "offset": offset,
        }

    @app.get("/api/v1/expenses/summary")
    def expense_summary(
        start_date: date,
        end_date: date,
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
        category: str | None = None,
    ):
        if start_date > end_date:
            raise HTTPException(400, detail="start_date must be on or before end_date")
        result = summarize_expenses(
            session,
            owner_id=owner,
            start_date=start_date,
            end_date=end_date,
            category=category,
        )
        return {
            "total": f"{result['total']:.2f}",
            "expense_count": result["expense_count"],
            "by_category": [
                {
                    "category": row["category"],
                    "total": f"{row['total']:.2f}",
                    "expense_count": row["expense_count"],
                }
                for row in result["by_category"]
            ],
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
        }

    @app.get("/api/v1/expenses/{expense_id}")
    def get_expense_route(
        expense_id: int,
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
    ):
        expense = get_expense(session, expense_id, owner_id=owner)
        if expense is None:
            raise HTTPException(404, detail="Expense not found.")
        return expense_payload(expense)

    @app.patch("/api/v1/expenses/{expense_id}")
    def update_expense_route(
        expense_id: int,
        payload: ExpensePatch,
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
    ):
        values = payload.model_dump(exclude_unset=True)
        if not values:
            raise HTTPException(400, detail="At least one field must be supplied.")
        if any(value is None for key, value in values.items() if key != "description"):
            raise HTTPException(400, detail="Updated fields cannot be null.")
        expense = update_expense(session, expense_id, owner_id=owner, **values)
        if expense is None:
            raise HTTPException(404, detail="Expense not found.")
        session.flush()
        return expense_payload(expense)

    @app.delete("/api/v1/expenses/{expense_id}", status_code=204)
    def delete_expense_route(
        expense_id: int,
        session: Session = Depends(get_session),
        owner: int = Depends(authenticated_owner),
    ):
        if not delete_expense(session, expense_id, owner_id=owner):
            raise HTTPException(404, detail="Expense not found.")
        return Response(status_code=204)

    return app


app = create_app()
