import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

from career_ops_api.database import SessionLocal
from career_ops_api.main import app
from career_ops_api.models import Application


@pytest.fixture(autouse=True)
def clean_applications() -> None:
    with SessionLocal() as session:
        session.execute(delete(Application))
        session.commit()

    yield

    with SessionLocal() as session:
        session.execute(delete(Application))
        session.commit()


def test_create_application() -> None:
    client = TestClient(app)

    response = client.post(
        "/applications",
        json={
            "company": "Stripe",
            "role": "Backend Engineer",
            "url": "https://example.com/jobs/stripe-backend",
            "status": "saved",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["company"] == "Stripe"
    assert body["role"] == "Backend Engineer"
    assert body["url"] == "https://example.com/jobs/stripe-backend"
    assert body["status"] == "saved"
    assert body["created_at"]
    assert body["updated_at"]


def test_list_applications_returns_created_applications() -> None:
    client = TestClient(app)

    first = client.post(
        "/applications",
        json={
            "company": "Stripe",
            "role": "Backend Engineer",
            "url": None,
            "status": "saved",
        },
    ).json()
    second = client.post(
        "/applications",
        json={
            "company": "GitHub",
            "role": "Platform Engineer",
            "url": "https://example.com/jobs/github-platform",
            "status": "applied",
        },
    ).json()

    response = client.get("/applications")

    assert response.status_code == 200
    assert response.json() == [first, second]


def test_create_application_rejects_blank_required_fields() -> None:
    client = TestClient(app)

    response = client.post(
        "/applications",
        json={
            "company": " ",
            "role": "Backend Engineer",
            "url": None,
            "status": "saved",
        },
    )

    assert response.status_code == 422


def test_create_application_rejects_missing_required_fields() -> None:
    client = TestClient(app)

    response = client.post(
        "/applications",
        json={
            "company": "Stripe",
            "url": None,
            "status": "saved",
        },
    )

    assert response.status_code == 422
