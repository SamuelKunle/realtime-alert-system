from fastapi import APIRouter, HTTPException
from app.schemas.journey import JourneyCreate, JourneyResponse
from app.services.container import journey_service

router = APIRouter()

@router.post("", response_model=JourneyResponse)
async def create_journey(payload: JourneyCreate):
    return journey_service.create_journey(payload)

@router.get("", response_model=list[JourneyResponse])
async def list_journeys():
    return journey_service.list_journeys()

@router.get("/{journey_id}", response_model=JourneyResponse)
async def get_journey(journey_id: str):
    journey = journey_service.get_journey(journey_id)
    if not journey:
        raise HTTPException(status_code=404, detail="Journey not found")
    return journey
