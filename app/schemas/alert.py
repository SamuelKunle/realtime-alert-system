from datetime import datetime
from pydantic import BaseModel, Field
from typing import Literal

AlertPriority = Literal["low", "medium", "high", "critical"]
AlertStatus = Literal["open", "acknowledged", "escalated", "resolved"]
AlertType = Literal["sos", "anomaly", "check_in_missed", "manual_alert"]

class AlertCreate(BaseModel):
    journey_id: str
    alert_type: AlertType
    priority: AlertPriority
    message: str = Field(..., min_length=3, max_length=300)

class AlertResponse(BaseModel):
    id: str
    journey_id: str
    alert_type: AlertType
    priority: AlertPriority
    status: AlertStatus
    message: str
    escalation_count: int
    notified_guardians: list[str]
    created_at: datetime
