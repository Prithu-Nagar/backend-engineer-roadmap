import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from api import create_app


@pytest.fixture
def client(tmp_path):
    database = tmp_path / "expense-api.sqlite3"
    app = create_app(
        database_url=f"sqlite:///{database}",
        api_token="test-secret",
        owner_id=7,
        owner_name="test-owner",
    )
    with TestClient(app) as test_client:
        yield test_client


def auth():
    return {"Authorization": "Bearer test-secret"}


def test_authentication_is_required(client):
    response = client.get("/api/v1/expenses")
    assert response.status_code == 401


def test_expense_end_to_end_crud_and_reporting(client):
    created = client.post(
        "/api/v1/expenses",
        headers=auth(),
        json={
            "amount": "125.50",
            "category": " Food ",
            "description": " Lunch ",
            "expense_date": "2025-01-15",
        },
    )
    assert created.status_code == 201
    expense = created.json()
    assert expense["amount"] == "125.50"
    assert expense["category"] == "Food"
    assert expense["description"] == "Lunch"
    assert expense["created_at"].endswith("Z")
    assert expense["updated_at"].endswith("Z")
    expense_id = expense["id"]

    listed = client.get(
        "/api/v1/expenses?start_date=2025-01-01&end_date=2025-01-31", headers=auth()
    )
    assert listed.status_code == 200
    assert listed.json()["items"][0]["id"] == expense_id

    updated = client.patch(
        f"/api/v1/expenses/{expense_id}",
        headers=auth(),
        json={"amount": "130.25", "description": None},
    )
    assert updated.status_code == 200
    assert updated.json()["amount"] == "130.25"
    assert updated.json()["description"] is None

    summary = client.get(
        "/api/v1/expenses/summary?start_date=2025-01-01&end_date=2025-01-31",
        headers=auth(),
    )
    assert summary.status_code == 200
    assert summary.json()["total"] == "130.25"
    assert summary.json()["by_category"] == [
        {"category": "Food", "total": "130.25", "expense_count": 1}
    ]

    fetched = client.get(f"/api/v1/expenses/{expense_id}", headers=auth())
    assert fetched.status_code == 200
    assert fetched.json()["amount"] == "130.25"

    deleted = client.delete(f"/api/v1/expenses/{expense_id}", headers=auth())
    assert deleted.status_code == 204
    assert (
        client.get(f"/api/v1/expenses/{expense_id}", headers=auth()).status_code == 404
    )


@pytest.mark.parametrize(
    "payload",
    [
        {"amount": "0", "category": "Food", "expense_date": "2025-01-01"},
        {"amount": "-1.00", "category": "Food", "expense_date": "2025-01-01"},
        {"amount": "1.001", "category": "Food", "expense_date": "2025-01-01"},
        {"amount": "1.00", "category": "  ", "expense_date": "2025-01-01"},
        {"amount": "1.00", "category": "Food", "expense_date": "not-a-date"},
    ],
)
def test_invalid_expense_input_returns_validation_error(client, payload):
    response = client.post("/api/v1/expenses", headers=auth(), json=payload)
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_owner_is_derived_from_server_configuration(client):
    response = client.post(
        "/api/v1/expenses",
        headers=auth(),
        json={
            "amount": "1.00",
            "category": "Food",
            "expense_date": "2025-01-01",
            "owner_id": 999,
        },
    )
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_invalid_date_range_is_rejected(client):
    response = client.get(
        "/api/v1/expenses?start_date=2025-02-01&end_date=2025-01-01",
        headers=auth(),
    )
    assert response.status_code == 400


def test_invalid_token_is_rejected(client):
    response = client.get(
        "/api/v1/expenses",
        headers={"Authorization": "Bearer wrong-token"},
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTHENTICATION_ERROR"


def test_data_persists_across_application_restarts(tmp_path):
    database_url = f"sqlite:///{tmp_path / 'persistent.sqlite3'}"
    first_app = create_app(
        database_url=database_url,
        api_token="test-secret",
        owner_id=7,
        owner_name="test-owner",
    )
    with TestClient(first_app) as first_client:
        response = first_client.post(
            "/api/v1/expenses",
            headers=auth(),
            json={
                "amount": "42.00",
                "category": "Travel",
                "expense_date": "2025-02-10",
            },
        )
        assert response.status_code == 201
        expense_id = response.json()["id"]

    second_app = create_app(
        database_url=database_url,
        api_token="test-secret",
        owner_id=7,
        owner_name="test-owner",
    )
    with TestClient(second_app) as second_client:
        response = second_client.get(
            f"/api/v1/expenses/{expense_id}",
            headers=auth(),
        )
        assert response.status_code == 200
        assert response.json()["amount"] == "42.00"
