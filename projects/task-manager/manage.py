"""Independent Task Manager Flask application and CLI entry point."""

from __future__ import annotations

import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
REPOSITORY_ROOT = PROJECT_DIR.parents[1]
INSTANCE_DIR = PROJECT_DIR / "instance"
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

# The application modules are shared learning/backend modules in this
# repository, not another project's runtime or database.
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from backend.app import create_app
from backend.config import Config, ProductionConfig, TestingConfig


class TaskManagerConfig(Config):
    """Development config with a project-local database and migrations."""

    MIGRATIONS_DIRECTORY = str(PROJECT_DIR / "migrations")
    if not Config.DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{INSTANCE_DIR / 'task_manager.sqlite3'}"


class TaskManagerProductionConfig(ProductionConfig):
    """Production config retaining the Task Manager's migration history."""

    MIGRATIONS_DIRECTORY = str(PROJECT_DIR / "migrations")


class TaskManagerTestingConfig(TestingConfig):
    """Isolated in-memory config using only Task Manager migrations."""

    MIGRATIONS_DIRECTORY = str(PROJECT_DIR / "migrations")


def create_task_manager_app(config_object=None):
    """Create the Task Manager app without Expense Tracker DB coupling."""
    if config_object is None:
        environment = os.getenv("APP_ENV", "development").strip().lower()
        config_object = (
            TaskManagerProductionConfig
            if environment == "production"
            else TaskManagerConfig
        )
    return create_app(config_object)


app = create_task_manager_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")))
