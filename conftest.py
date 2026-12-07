"""Root pytest bootstrap for the multi-project monorepo.

Each project keeps its modules at its own top level (``projects/<name>/app.py``,
``projects/<name>/models.py`` ...) and the individual test files insert their
project directory at ``sys.path[0]`` before doing flat imports such as
``from app import create_app``.

That works in isolation, but when the whole suite runs, an earlier test file
can cache a same-named module in ``sys.modules`` (for example news-feed's
``app``); a later project's ``from app import ...`` would then import the
wrong, already-cached module. This hook clears those project-local top-level
modules just before each test module is imported so the freshly-inserted
project directory always wins.
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
PROJECTS_DIR = REPO_ROOT / "projects"


def pytest_collectstart(collector) -> None:
    """Purge cached project-local top-level modules before a test module imports."""
    # Only a concrete test Module triggers the import that needs fresh names.
    if type(collector).__name__ != "Module":
        return

    stale = []
    for name, module in list(sys.modules.items()):
        if "." in name:  # leave submodules / packages (e.g. "flask.cli") alone
            continue
        module_file = getattr(module, "__file__", None)
        if not module_file:
            continue
        try:
            Path(module_file).resolve().relative_to(PROJECTS_DIR)
        except ValueError:
            continue  # not one of our projects' modules
        stale.append(name)

    for name in stale:
        del sys.modules[name]
