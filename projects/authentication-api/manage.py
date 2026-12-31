"""Database initialization and development server commands."""

from __future__ import annotations

import argparse
import os
import sys

import uvicorn


def init_db(_args: argparse.Namespace) -> int:
    from auth_api import DEFAULT_DATABASE_URL, database_engine
    from auth_models import Base

    database_url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    engine = database_engine(database_url)
    Base.metadata.create_all(engine)
    engine.dispose()
    print(f"Authentication API schema initialized at {database_url}")
    return 0


def serve(args: argparse.Namespace) -> int:
    uvicorn.run(
        "auth_api:app",
        host=args.host,
        port=args.port,
        reload=False,
        workers=1,
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Authentication API utilities")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init-db", help="Create tables if missing")

    serve_parser = sub.add_parser("serve", help="Run the development server")
    serve_parser.add_argument(
        "--host", default=os.getenv("HOST", "127.0.0.1"), help="Bind host"
    )
    serve_parser.add_argument(
        "--port", type=int, default=int(os.getenv("PORT", "8000")), help="Bind port"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "init-db":
        return init_db(args)
    if args.command == "serve":
        return serve(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
