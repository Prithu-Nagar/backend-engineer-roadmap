"""Expense Tracker database and development-server commands."""

from __future__ import annotations

import argparse
import os

import uvicorn
from api import DEFAULT_DATABASE_URL, database_engine, initialize_database
from sqlalchemy.engine import make_url


def main() -> None:
    parser = argparse.ArgumentParser(description="Expense Tracker commands")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init-db", help="Create tables and the configured local owner")
    serve = commands.add_parser("serve", help="Run the Expense Tracker API")
    serve.add_argument("--host", default=os.getenv("HOST", "127.0.0.1"))
    serve.add_argument("--port", type=int, default=int(os.getenv("PORT", "8000")))
    args = parser.parse_args()

    database_url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    owner_id = int(os.getenv("EXPENSE_TRACKER_OWNER_ID", "1"))
    owner_name = os.getenv("EXPENSE_TRACKER_OWNER_NAME", "local-owner")

    if args.command == "init-db":
        engine = database_engine(database_url)
        try:
            initialize_database(engine, owner_id=owner_id, owner_name=owner_name)
        finally:
            engine.dispose()
        safe_url = make_url(database_url).render_as_string(hide_password=True)
        print(f"Initialized Expense Tracker database: {safe_url}")
    else:
        uvicorn.run("api:app", host=args.host, port=args.port)


if __name__ == "__main__":
    main()
