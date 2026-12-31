"""Expense Tracker database and development-server commands."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

import uvicorn
from api import DEFAULT_DATABASE_URL, database_engine
from crud import User
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session


def run_migrations(database_url: str) -> None:
    """Run alembic migrations."""
    env = os.environ.copy()
    env["DATABASE_URL"] = database_url
    result = subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        cwd=Path(__file__).resolve().parent,
        env=env,
        capture_output=True,
        check=False,
        text=True,
    )
    if result.returncode != 0:
        print(f"Migration failed: {result.stderr}", file=sys.stderr)
        sys.exit(result.returncode)
    print("Migrations applied successfully")


def ensure_owner(engine, owner_id: int, owner_name: str) -> None:
    """Ensure the configured owner exists."""
    factory = Session(bind=engine)
    try:
        owner = factory.get(User, owner_id)
        if owner is None:
            factory.add(User(id=owner_id, username=owner_name))
            factory.commit()
    finally:
        factory.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Expense Tracker commands")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "init-db", help="Run migrations and create the configured local owner"
    )
    commands.add_parser(
        "migrate",
        help="Run database migrations (alias for init-db without owner creation)",
    )
    serve = commands.add_parser("serve", help="Run the Expense Tracker API")
    serve.add_argument("--host", default=os.getenv("HOST", "127.0.0.1"))
    serve.add_argument("--port", type=int, default=int(os.getenv("PORT", "8000")))
    args = parser.parse_args()

    database_url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    owner_id = int(os.getenv("EXPENSE_TRACKER_OWNER_ID", "1"))
    owner_name = os.getenv("EXPENSE_TRACKER_OWNER_NAME", "local-owner")

    if args.command in ("init-db", "migrate"):
        run_migrations(database_url)
        if args.command == "init-db":
            engine = database_engine(database_url)
            try:
                ensure_owner(engine, owner_id=owner_id, owner_name=owner_name)
            finally:
                engine.dispose()
            safe_url = make_url(database_url).render_as_string(hide_password=True)
            print(f"Initialized Expense Tracker database: {safe_url}")
    else:
        uvicorn.run("api:app", host=args.host, port=args.port)


if __name__ == "__main__":
    main()
