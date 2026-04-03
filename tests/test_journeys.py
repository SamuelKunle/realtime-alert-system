from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_list_journeys():
    response = client.get("/api/v1/journeys")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

def test_create_journey():
    payload = {
        "user_name": "Test User",
        "title": "Night Ride Home",
        "origin": "Airport",
        "destination": "City Center"
    }
    response = client.post("/api/v1/journeys", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["status"] == "active"
