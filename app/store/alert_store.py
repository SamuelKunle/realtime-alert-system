from app.schemas.alert import AlertResponse

class AlertStore:
    def __init__(self):
        self._items: dict[str, AlertResponse] = {}

    def save(self, alert: AlertResponse) -> AlertResponse:
        self._items[alert.id] = alert
        return alert

    def get(self, alert_id: str) -> AlertResponse | None:
        return self._items.get(alert_id)

    def all(self) -> list[AlertResponse]:
        return list(self._items.values())
