"""CLI entry point for the Background Job Processing MVP."""

import argparse

import uvicorn
from job_api import DEFAULT_DATABASE_URL, app
from job_models import Base
from sqlalchemy import create_engine


def init_db(url: str):
    engine = create_engine(url)
    Base.metadata.create_all(engine)
    print(f"Initialized database at {url}")


def main():
    parser = argparse.ArgumentParser(description="Background Job Processing CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("init-db", help="Create database tables")

    serve = subparsers.add_parser("serve", help="Start the FastAPI server")
    serve.add_argument("--port", type=int, default=8000)
    serve.add_argument("--host", default="127.0.0.1")

    args = parser.parse_args()

    if args.command == "init-db":
        init_db(DEFAULT_DATABASE_URL)
    elif args.command == "serve":
        uvicorn.run(app, host=args.host, port=args.port)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
