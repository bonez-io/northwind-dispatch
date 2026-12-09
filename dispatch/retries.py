"""Carrier webhooks are retried by the carrier. Handling must be idempotent: key every event by its event id."""

_seen: set[str] = set()


def handle_once(event_id: str, apply) -> bool:
    """Apply an event once. Returns False when the event id was already handled."""
    if event_id in _seen:
        return False
    apply()
    _seen.add(event_id)
    return True
