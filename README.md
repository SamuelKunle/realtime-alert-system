# Realtime Alert System

A small FastAPI backend I built to show how I’d model a **real-time safety and alert** flow: someone starts a monitored journey, raises alerts (SOS, missed check-in, and so on), and the API can **escalate** and simulate **notifying guardians**—all with clear boundaries between HTTP, services, and storage.

It’s intentionally **in-memory** and **demo-friendly** so anyone can clone it without databases or secrets. Good for portfolios and code walkthroughs.

**Repository:** [github.com/SamuelKunle/realtime-alert-system](https://github.com/SamuelKunle/realtime-alert-system)

```bash
git clone https://github.com/SamuelKunle/realtime-alert-system.git
cd realtime-alert-system
```

## What you’ll find here

- **Journeys** — A “session” of live monitoring (who, where they’re going, status).
- **Alerts** — Tied to a journey, with priority, type, lifecycle state, and escalation counts.
- **Escalation** — A simplified rule: higher priority can move to `escalated` and attach placeholder guardian emails (no real email sent).
- **Layering** — Routes stay thin; logic lives in services; Pydantic schemas define the contract.
- **Tests** — Pytest covers health, journeys, and a full create-and-escalate alert path.

## Stack

| Piece        | Choice        |
| ------------ | ------------- |
| API          | FastAPI       |
| Models       | Pydantic v2   |
| Tests        | Pytest + HTTPX |
| Persistence  | In-memory stores (swap later for a real DB) |

## Project layout

```text
realtime-alert-system/
├── app/
│   ├── api/routes/     # HTTP endpoints
│   ├── schemas/      # Request/response models
│   ├── services/     # Domain logic
│   └── store/        # In-memory storage
├── docs/
├── tests/
├── .env.example
├── requirements.txt
└── README.md
```

## Run it locally

From the repo root (after `git clone`):

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs (Swagger UI): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Run tests

```bash
pytest
```

## Quick API tour

After the server is up:

- `GET /health` — Liveness check.
- `GET /api/v1/journeys` — List journeys (one demo journey is seeded on startup).
- `POST /api/v1/journeys` — Create a journey.
- `POST /api/v1/alerts` — Create an alert (needs a valid `journey_id`).
- `POST /api/v1/alerts/{id}/escalate` — Simulate escalation / guardian notification for that alert.

See `docs/architecture.md` for how journeys, alerts, priorities, and states fit together.

## Where it could go next

If this were production-bound, I’d reach for WebSockets or SSE for live updates, real push/SMS providers, PostgreSQL, retries/queues for escalation, geofencing, and an operator dashboard with audit logs. The current code is a **deliberately small** slice so the design stays easy to read.

---

*Public portfolio repo—issues and feedback welcome on [GitHub](https://github.com/SamuelKunle/realtime-alert-system).*
