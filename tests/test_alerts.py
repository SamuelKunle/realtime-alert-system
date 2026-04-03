from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_escalate_alert():
    journeys = client.get("/api/v1/journeys").json()
    payload = {
        "journey_id": journeys[0]["id"],
        "alert_type": "sos",
        "priority": "critical",
        "message": "Emergency assistance needed"
    }
    create_response = client.post("/api/v1/alerts", json=payload)
    assert create_response.status_code == 200
    alert = create_response.json()
    assert alert["status"] == "open"

    escalate_response = client.post(f"/api/v1/alerts/{alert['id']}/escalate")
    assert escalate_response.status_code == 200
    updated = escalate_response.json()
    assert updated["status"] == "escalated"
    assert updated["escalation_count"] == 1
    assert len(updated["notified_guardians"]) >= 1
