"""Demonstration of Background Job Processing with Retries.

This script enqueues several jobs:
1. A successful job.
2. A job that fails permanently.
3. A job that fails transiently and retries with backoff.
"""

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import time

from fastapi.testclient import TestClient
from job_api import create_app
from job_worker import JobWorker, PermanentJobError
from sqlalchemy.orm import sessionmaker


def _app():
    return create_app(database_url="sqlite://", initialize=True)


def demo_success_handler(payload):
    print(f"  [Worker] Processing success job with data: {payload['data']}")
    return True


def demo_permanent_fail_handler(payload):
    print(f"  [Worker] Processing permanent fail job: {payload['reason']}")
    raise PermanentJobError(f"Critical failure: {payload['reason']}")


class SimulatedTimeoutError(Exception):
    """Simulated network timeout for demo purposes."""


def demo_transient_fail_handler(payload):
    # This state is fake for the demo; in a real app it would be in a DB or cache
    # But here we can use the 'attempts' from the job object if we had it.
    # We'll just simulate it based on some logic.
    print("  [Worker] Processing transient job attempt...")
    raise SimulatedTimeoutError("Simulated network timeout")


def run_demo():
    app = _app()
    with TestClient(app) as client:
        # We need the actual engine and session to run the worker
        engine = app.state.engine
        factory = sessionmaker(bind=engine)

        worker = JobWorker(factory, base_delay=1, max_delay=5)
        worker.register_handler("send_email", demo_success_handler)
        worker.register_handler("generate_report", demo_permanent_fail_handler)
        worker.register_handler("sync_data", demo_transient_fail_handler)

        print("== Enqueuing Jobs ==")

        # 1. Success
        j1 = client.post(
            "/api/v1/jobs",
            json={"job_type": "send_email", "payload": {"data": "Hello World"}},
        ).json()
        print(f"Enqueued Job {j1['id']}: {j1['job_type']}")

        # 2. Permanent Failure
        j2 = client.post(
            "/api/v1/jobs",
            json={
                "job_type": "generate_report",
                "payload": {"reason": "Missing template"},
                "max_attempts": 3,
            },
        ).json()
        print(f"Enqueued Job {j2['id']}: {j2['job_type']}")

        # 3. Transient Failure
        j3 = client.post(
            "/api/v1/jobs",
            json={
                "job_type": "sync_data",
                "payload": {"target": "External CRM"},
                "max_attempts": 2,
            },
        ).json()
        print(f"Enqueued Job {j3['id']}: {j3['job_type']}")

        print("\n== Running Worker (First Pass) ==")
        worker.run_until_empty()

        print("\n== Checking Status After First Pass ==")
        for jid in [j1["id"], j2["id"], j3["id"]]:
            res = client.get(f"/api/v1/jobs/{jid}").json()
            print(
                f"Job {jid} ({res['job_type']}): Status={res['status']}, Attempts={res['attempts']}, Error={res['last_error']}"
            )

        print("\n== Waiting for Retry (Transient Job) ==")
        # We'll wait a bit then run again. The transient job should be ready for attempt 2 soon.
        # Since we used base_delay=1 and jitter, it should be ready after ~1s.
        time.sleep(2)

        print("\n== Running Worker (Second Pass) ==")
        worker.run_until_empty()

        print("\n== Final Status Check ==")
        for jid in [j1["id"], j2["id"], j3["id"]]:
            res = client.get(f"/api/v1/jobs/{jid}").json()
            print(
                f"Job {jid} ({res['job_type']}): Status={res['status']}, Attempts={res['attempts']}, Error={res['last_error']}"
            )


if __name__ == "__main__":
    run_demo()
