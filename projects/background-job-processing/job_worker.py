"""Worker logic for the Background Job Processing MVP.

Implements bounded exponential backoff and transient/permanent failure handling.
"""

from __future__ import annotations

import logging
import random
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from typing import Any

from job_models import Job, JobStatus
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)


class PermanentJobError(Exception):
    """Errors that should never be retried."""


class TransientJobError(Exception):
    """Errors that should be retried with backoff."""


class JobWorker:
    """Processes jobs from the database with retry logic."""

    def __init__(
        self,
        session_factory: Callable[[], Session],
        *,
        base_delay: int = 1,
        max_delay: int = 60,
    ) -> None:
        self.session_factory = session_factory
        self.base_delay = base_delay
        self.max_delay = max_delay
        self._handlers: dict[str, Callable[[dict[str, Any]], None]] = {}

    def register_handler(
        self, job_type: str, handler: Callable[[dict[str, Any]], None]
    ) -> None:
        self._handlers[job_type] = handler

    def process_one(self) -> bool:
        """Find and process one due job. Returns True if a job was found."""
        session = self.session_factory()
        try:
            job = (
                session.query(Job)
                .filter(
                    Job.status.in_([JobStatus.PENDING, JobStatus.RETRYING]),
                    Job.next_run_at <= datetime.now(UTC),
                )
                .order_by(Job.next_run_at.asc())
                .with_for_update(skip_locked=True)
                .first()
            )

            if not job:
                return False

            job.status = JobStatus.PROCESSING
            job.attempts += 1
            session.commit()

            handler = self._handlers.get(job.job_type)
            try:
                if not handler:
                    raise PermanentJobError(f"No handler for job type: {job.job_type}")

                handler(job.payload)

                # Success
                job.status = JobStatus.COMPLETED
                job.finished_at = datetime.now(UTC)
                job.last_error = None
            except PermanentJobError as e:
                job.status = JobStatus.FAILED
                job.last_error = f"{type(e).__name__}: {e!s}"
                job.finished_at = datetime.now(UTC)
            except TransientJobError as e:
                # Explicit transient error - retry with backoff
                if job.attempts >= job.max_attempts:
                    job.status = JobStatus.FAILED
                    job.finished_at = datetime.now(UTC)
                else:
                    job.status = JobStatus.RETRYING
                    # Bounded exponential backoff: base * 2^(attempts-1)
                    delay = min(
                        self.max_delay, self.base_delay * (2 ** (job.attempts - 1))
                    )
                    # Add jitter
                    delay = delay * (0.5 + random.random())
                    job.next_run_at = datetime.now(UTC) + timedelta(seconds=delay)

                job.last_error = f"{type(e).__name__}: {e!s}"
            except Exception as e:  # noqa: BLE001 - catch any exception to treat as transient (MVP design)
                # Treat any other exception as transient for the sake of the MVP,
                # unless it has reached max attempts.
                if job.attempts >= job.max_attempts:
                    job.status = JobStatus.FAILED
                    job.finished_at = datetime.now(UTC)
                else:
                    job.status = JobStatus.RETRYING
                    # Bounded exponential backoff: base * 2^(attempts-1)
                    delay = min(
                        self.max_delay, self.base_delay * (2 ** (job.attempts - 1))
                    )
                    # Add jitter
                    delay = delay * (0.5 + random.random())
                    job.next_run_at = datetime.now(UTC) + timedelta(seconds=delay)

                job.last_error = f"{type(e).__name__}: {e!s}"
                if job.attempts >= job.max_attempts:
                    job.status = JobStatus.FAILED
                    job.finished_at = datetime.now(UTC)
                else:
                    job.status = JobStatus.RETRYING
                    # Bounded exponential backoff: base * 2^(attempts-1)
                    delay = min(
                        self.max_delay, self.base_delay * (2 ** (job.attempts - 1))
                    )
                    # Add jitter
                    delay = delay * (0.5 + random.random())
                    job.next_run_at = datetime.now(UTC) + timedelta(seconds=delay)

                job.last_error = f"{type(e).__name__}: {e!s}"

            session.commit()
            return True
        finally:
            session.close()

    def run_until_empty(self, idle_sleep: float = 0.5) -> None:
        """Poll until no more jobs are due."""
        while self.process_one():
            pass
