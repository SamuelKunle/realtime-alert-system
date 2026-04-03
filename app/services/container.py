from app.store.journey_store import JourneyStore
from app.store.alert_store import AlertStore
from app.services.journey_service import JourneyService
from app.services.alert_service import AlertService
from app.schemas.journey import JourneyCreate

journey_store = JourneyStore()
alert_store = AlertStore()

journey_service = JourneyService(journey_store)
alert_service = AlertService(alert_store, journey_store)

# Seed one journey so GET /journeys and alert demos work out of the box.
if not journey_store.all():
    journey_service.create_journey(
        JourneyCreate(
            user_name="Samuel Demo",
            title="Evening Commute",
            origin="VI Lagos",
            destination="Lekki Phase 1",
        )
    )
