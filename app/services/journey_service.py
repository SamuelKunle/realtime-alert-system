from uuid import uuid4
from datetime import datetime, UTC
from app.schemas.journey import JourneyCreate, JourneyResponse
from app.store.journey_store import JourneyStore

class JourneyService:
    def __init__(self, store: JourneyStore):
        self.store = store

    def create_journey(self, payload: JourneyCreate) -> JourneyResponse:
        journey = JourneyResponse(
            id=str(uuid4()),
            user_name=payload.user_name,
            title=payload.title,
            origin=payload.origin,
            destination=payload.destination,
            status="active",
            created_at=datetime.now(UTC),
        )
        return self.store.save(journey)

    def get_journey(self, journey_id: str) -> JourneyResponse | None:
        return self.store.get(journey_id)

    def list_journeys(self) -> list[JourneyResponse]:
        return self.store.all()
