from fastapi import FastAPI
from app.api.routes import health, journeys, alerts

app = FastAPI(
    title="Realtime Alert System",
    version="0.1.0",
    description=(
        "Demo API for monitored journeys and safety alerts: create journeys, "
        "raise alerts, and simulate escalation / guardian notification. "
        "In-memory storage for easy local runs."
    ),
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(journeys.router, prefix="/api/v1/journeys", tags=["journeys"])
app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["alerts"])
