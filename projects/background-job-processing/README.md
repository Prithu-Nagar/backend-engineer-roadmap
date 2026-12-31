# Background Job Processing Engine

Production-grade asynchronous background job processing engine built with FastAPI, SQLAlchemy, and SQLite, featuring bounded exponential backoff with jitter, transient vs. permanent error classification, and full REST API telemetry.

## Features

- **Robust Job State Machine**: States include `pending`, `processing`, `completed`, `failed`, and `retrying`.
- **Exponential Backoff & Jitter**: Automatically computes retry schedules using `base_delay * 2 ** (attempts - 1)` with full jitter to prevent thundering herd problems.
- **Error Classification**: Distinguishes between `PermanentJobError` (immediate failure without retries) and transient exceptions (retried up to maximum configured attempts).
- **FastAPI REST API**: Enqueue jobs, query status by ID, and list jobs with status or type filters.
- **Comprehensive Test Suite**: Automated unit and API integration tests covering worker loops, backoff calculation, retry limits, and status endpoints.

---

## Architecture & Components

```
projects/background-job-processing/
├── job_models.py      # SQLAlchemy background_jobs table model
├── job_worker.py      # Background worker loop, backoff & error handling
├── job_service.py     # Domain services for job creation & querying
├── job_api.py         # FastAPI application factory & endpoints
├── manage.py          # Management CLI (run worker, init DB)
├── demo.py            # Executable workflow demonstration
├── requirements.txt   # Project dependencies
├── README.md          # Documentation
└── tests/
    └── test_job_api.py # Pytest integration test suite
```

---

## Getting Started

### Installation

Navigate to the project directory and install dependencies:

```bash
cd projects/background-job-processing
pip install -r requirements.txt
```

### Running the Demo

Execute the complete end-to-end background job lifecycle demonstration:

```bash
python -I demo.py
```

### Running Tests

Run the test suite using pytest:

```bash
pytest -v
```

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/v1/jobs` | Enqueue a new background job |
| `GET` | `/api/v1/jobs` | List background jobs with optional status/type filters |
| `GET` | `/api/v1/jobs/{job_id}` | Retrieve details and execution status for a specific job |

---

## Example Usage (Python)

```python
from fastapi.testclient import TestClient
from job_api import create_app

app = create_app()
client = TestClient(app)

# Enqueue a job
response = client.post(
    "/api/v1/jobs",
    json={
        "job_type": "send_email",
        "payload": {"to": "user@example.com", "subject": "Welcome"},
    },
)
job = response.json()
print(job["id"], job["status"])
```
