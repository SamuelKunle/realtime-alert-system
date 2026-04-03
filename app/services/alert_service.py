from uuid import uuid4
from datetime import datetime, UTC
from app.schemas.alert import AlertCreate, AlertResponse
from app.store.alert_store import AlertStore
from app.store.journey_store import JourneyStore

# Placeholder contacts for the escalation demo—no real email is sent.
DEFAULT_GUARDIANS = ["guardian.one@example.com", "guardian.two@example.com"]

class AlertService:
    def __init__(self, alert_store: AlertStore, journey_store: JourneyStore):
        self.alert_store = alert_store
        self.journey_store = journey_store

    def create_alert(self, payload: AlertCreate) -> AlertResponse:
        if not self.journey_store.get(payload.journey_id):
            raise ValueError("Journey not found")

        alert = AlertResponse(
            id=str(uuid4()),
            journey_id=payload.journey_id,
            alert_type=payload.alert_type,
            priority=payload.priority,
            status="open",
            message=payload.message,
            escalation_count=0,
            notified_guardians=[],
            created_at=datetime.now(UTC),
        )
        return self.alert_store.save(alert)

    def get_alert(self, alert_id: str) -> AlertResponse | None:
        return self.alert_store.get(alert_id)

    def list_alerts(self) -> list[AlertResponse]:
        return self.alert_store.all()

    def escalate_alert(self, alert_id: str) -> AlertResponse | None:
        alert = self.alert_store.get(alert_id)
        if not alert:
            return None

        status = "escalated" if alert.priority in {"high", "critical"} else "acknowledged"
        notified = DEFAULT_GUARDIANS if alert.priority in {"high", "critical"} else []

        updated = AlertResponse(
            id=alert.id,
            journey_id=alert.journey_id,
            alert_type=alert.alert_type,
            priority=alert.priority,
            status=status,
            message=alert.message,
            escalation_count=alert.escalation_count + 1,
            notified_guardians=notified,
            created_at=alert.created_at,
        )
        return self.alert_store.save(updated)
