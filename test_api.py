
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_ticket():
    response = client.post(
        "/predict",
        json={"text": "I was charged twice"}
    )

    assert response.status_code == 200

    result = response.json()

    assert "category" in result
    assert "priority" in result
    assert "confidence" in result


def test_empty_text():
    response = client.post(
        "/predict",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_missing_text():
    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 422
