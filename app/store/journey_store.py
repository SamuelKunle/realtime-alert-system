from app.schemas.journey import JourneyResponse

class JourneyStore:
    def __init__(self):
        self._items: dict[str, JourneyResponse] = {}

    def save(self, journey: JourneyResponse) -> JourneyResponse:
        self._items[journey.id] = journey
        return journey

    def get(self, journey_id: str) -> JourneyResponse | None:
        return self._items.get(journey_id)

    def all(self) -> list[JourneyResponse]:
        return list(self._items.values())
