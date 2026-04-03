from fastapi import APIRouter, HTTPException
from app.schemas.alert import AlertCreate, AlertResponse
from app.services.container import alert_service

router = APIRouter()

@router.post("", response_model=AlertResponse)
async def create_alert(payload: AlertCreate):
    try:
        return alert_service.create_alert(payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@router.get("", response_model=list[AlertResponse])
async def list_alerts():
    return alert_service.list_alerts()

@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(alert_id: str):
    alert = alert_service.get_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@router.post("/{alert_id}/escalate", response_model=AlertResponse)
async def escalate_alert(alert_id: str):
    alert = alert_service.escalate_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert
