# Architecture notes

## Why this shape

I wanted a layout that reads like a real product backend: **routes** handle HTTP, **services** own behavior, **stores** hide persistence. For a portfolio repo, the stores are in-memory dicts so there’s no setup friction; the same interfaces could back PostgreSQL or another store later.

## Core ideas

### Journeys

A journey is a monitored period—think “I’m heading from A to B and someone should care if things go wrong.” It holds a user label, a title, origin/destination strings, status, and a creation time. Nothing fancy; enough to hang alerts on.

### Alerts

Alerts belong to a journey. They carry type (e.g. SOS, missed check-in), priority, status in a small lifecycle, a human-readable message, how many times escalation ran, and who was “notified” (simulated email addresses in v1).

### Priority

Four levels: `low`, `medium`, `high`, `critical`. Escalation behavior keys off this in the demo service.

### Alert lifecycle

States modeled in v1: `open`, `acknowledged`, `escalated`, `resolved`. The escalation endpoint moves an alert along a simplified path based on priority.

## What this is meant to show

- Domain modeling for safety and real-time workflows without over-engineering the first cut.
- Clear API surface and typed schemas so contracts stay obvious.
- A place to grow: swap stores, add streams, plug in real notifications—without rewriting the whole app.

If you’re reading this for a review or interview, the interesting bits are **`app/services/`** and **`app/schemas/`**; routes should stay boring on purpose.
