from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_enterprise_outage_is_critical():
    response = client.post("/score", json={
        "ticket_id": "test-001",
        "customer_tier": "enterprise",
        "subject": "System is down",
        "message": "We have a critical outage affecting all users."
    })
    assert response.status_code == 200
    data = response.json()
    assert data["priority_level"] == "critical"
    assert data["score"] >= 0.8


def test_free_tier_no_keywords_is_low():
    response = client.post("/score", json={
        "ticket_id": "test-002",
        "customer_tier": "free",
        "subject": "Question about billing",
        "message": "I have a general question about my invoice this month."
    })
    assert response.status_code == 200
    data = response.json()
    assert data["priority_level"] == "low"
    assert data["score"] < 0.4


def test_invalid_tier_rejected():
    response = client.post("/score", json={
        "ticket_id": "test-003",
        "customer_tier": "vip",
        "subject": "Help needed",
        "message": "Please help me with something urgent."
    })
    assert response.status_code == 422


def test_empty_subject_rejected():
    response = client.post("/score", json={
        "ticket_id": "test-004",
        "customer_tier": "pro",
        "subject": "Hi",
        "message": "I need help."
    })
    assert response.status_code == 422