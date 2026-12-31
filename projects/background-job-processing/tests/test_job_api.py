"""Tests for the Background Job Processing API."""

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from job_api import create_app
from job_models import JobStatus
from job_worker import JobWorker, PermanentJobError, TransientJobError


@pytest.fixture
def app():
    return create_app(database_url="sqlite://", initialize=True)


@pytest.fixture
def client(app):
    with TestClient(app) as c:
        yield c


@pytest.fixture
def worker(app):
    engine = app.state.engine
    factory = sessionmaker(bind=engine)
    return JobWorker(factory, base_delay=0.1, max_delay=1)


def test_health(client):
    assert client.get("/health").status_code == 200


def test_enqueue_and_get_job(client):
    response = client.post(
        "/api/v1/jobs",
        json={"job_type": "test_job", "payload": {"key": "value"}, "max_attempts": 5},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["job_type"] == "test_job"
    assert data["payload"] == {"key": "value"}
    assert data["max_attempts"] == 5
    assert data["status"] == JobStatus.PENDING

    jid = data["id"]
    get_res = client.get(f"/api/v1/jobs/{jid}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == jid


def test_worker_success(client, worker):
    client.post("/api/v1/jobs", json={"job_type": "success_job"})

    processed = []
    worker.register_handler("success_job", lambda p: processed.append(True))

    assert worker.process_one() is True

    jobs = client.get("/api/v1/jobs").json()["items"]
    assert jobs[0]["status"] == JobStatus.COMPLETED
    assert jobs[0]["attempts"] == 1
    assert len(processed) == 1


def test_worker_permanent_failure(client, worker):
    client.post("/api/v1/jobs", json={"job_type": "fail_job"})

    def fail_handler(p):
        raise PermanentJobError("Never retry this")

    worker.register_handler("fail_job", fail_handler)
    worker.process_one()

    jobs = client.get("/api/v1/jobs").json()["items"]
    assert jobs[0]["status"] == JobStatus.FAILED
    assert "PermanentJobError" in jobs[0]["last_error"]


def test_worker_transient_failure_and_retry(client, worker):
    client.post("/api/v1/jobs", json={"job_type": "retry_job", "max_attempts": 2})

    def retry_handler(p):
        raise TransientJobError("Transient error")

    worker.register_handler("retry_job", retry_handler)

    # First attempt
    worker.process_one()
    job = client.get("/api/v1/jobs").json()["items"][0]
    assert job["status"] == JobStatus.RETRYING
    assert job["attempts"] == 1

    # Should not be ready immediately (next_run_at is in the future)
    assert worker.process_one() is False

    # Second attempt (max reached)
    import time

    # We'll just cheat and update the DB or wait if the delay is small
    # Since base_delay is 0.1, we can wait.
    time.sleep(0.5)

    worker.process_one()
    job = client.get("/api/v1/jobs").json()["items"][0]
    assert job["status"] == JobStatus.FAILED
    assert job["attempts"] == 2


def test_list_jobs_filtering(client):
    client.post("/api/v1/jobs", json={"job_type": "type_a"})
    client.post("/api/v1/jobs", json={"job_type": "type_b"})

    res = client.get("/api/v1/jobs").json()
    assert len(res["items"]) == 2

    res = client.get("/api/v1/jobs", params={"status": "pending"}).json()
    assert len(res["items"]) == 2

    res = client.get("/api/v1/jobs", params={"status": "completed"}).json()
    assert len(res["items"]) == 0
