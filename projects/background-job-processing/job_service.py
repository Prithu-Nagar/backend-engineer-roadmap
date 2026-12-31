"""Domain layer for the Background Job Processing MVP."""

from __future__ import annotations

from typing import Any

from job_models import Job
from sqlalchemy.orm import Session


class JobService:
    """Methods to enqueue and inspect jobs."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def enqueue(
        self, job_type: str, payload: dict[str, Any], *, max_attempts: int = 3
    ) -> Job:
        job = Job(
            job_type=job_type,
            max_attempts=max_attempts,
        )
        job.payload = payload
        self.session.add(job)
        self.session.flush()
        return job

    def get_job(self, job_id: int) -> Job | None:
        return self.session.get(Job, job_id)

    def list_jobs(self, *, status: str | None = None) -> list[Job]:
        query = self.session.query(Job)
        if status:
            query = query.filter(Job.status == status)
        return query.order_by(Job.created_at.desc()).all()

    @staticmethod
    def job_payload(job: Job) -> dict[str, Any]:
        return {
            "id": job.id,
            "job_type": job.job_type,
            "payload": job.payload,
            "status": job.status,
            "attempts": job.attempts,
            "max_attempts": job.max_attempts,
            "last_error": job.last_error,
            "next_run_at": job.next_run_at.isoformat(),
            "created_at": job.created_at.isoformat(),
            "finished_at": job.finished_at.isoformat() if job.finished_at else None,
        }
