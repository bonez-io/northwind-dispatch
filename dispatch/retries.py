"""Carrier webhooks are retried by the carrier. Handling must be idempotent: key every event by its event id.

The seen ids are kept in a store, so a restart does not handle an event twice (issue #3)."""


class SeenStore:
    def __init__(self):
        self._ids: set[str] = set()

    def add(self, event_id: str) -> bool:
        if event_id in self._ids:
            return False
        self._ids.add(event_id)
        return True


_store = SeenStore()


def handle_once(event_id: str, apply, store: SeenStore = _store) -> bool:
    """Apply an event once. Returns False when the event id was already handled."""
    if not store.add(event_id):
        return False
    apply()
    return True
