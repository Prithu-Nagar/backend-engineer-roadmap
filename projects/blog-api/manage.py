"""Command-line wrapper for the Blog API MVP.

Subcommands:
  init-db  create all tables in the configured database
  serve    run the FastAPI app under Uvicorn with a single worker
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from blog_api import DEFAULT_DATABASE_URL, Base, database_engine


def resolve_database_url() -> str:
    return os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)


def cmd_init_db(_args: argparse.Namespace) -> int:
    engine = database_engine(resolve_database_url())
    Base.metadata.create_all(engine)
    engine.dispose()
    print(f"Created tables in {resolve_database_url()}")
    return 0


def cmd_serve(args: argparse.Namespace) -> int:
    import uvicorn

    uvicorn.run(
        "blog_api:app",
        host=args.host,
        port=args.port,
        workers=1,
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init-db", help="create all tables")

    serve = sub.add_parser("serve", help="run the API with Uvicorn")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "init-db":
        return cmd_init_db(args)
    if args.command == "serve":
        return cmd_serve(args)
    raise AssertionError(f"unhandled command: {args.command}")


if __name__ == "__main__":
    sys.exit(main())
