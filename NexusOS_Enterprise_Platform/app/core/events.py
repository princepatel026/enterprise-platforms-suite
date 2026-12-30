"""In-process publish/subscribe event bus for cross-module reactions."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class DomainEvent:
    """Immutable event emitted whenever domain state changes."""

    event_name: str
    module: str
    entity_id: int | None
    payload: dict[str, Any] = field(default_factory=dict)
    occurred_at: str = field(default_factory=utc_now_iso)


Handler = Callable[[DomainEvent], None]


class EventBus:
    """Lightweight synchronous event dispatcher."""

    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = defaultdict(list)
        self._history: list[DomainEvent] = []
        self._max_history = 500

    def subscribe(self, event_name: str, handler: Handler) -> None:
        self._handlers[event_name].append(handler)

    def publish(self, event: DomainEvent) -> None:
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history :]
        for handler in self._handlers.get(event.event_name, []):
            handler(event)
        for handler in self._handlers.get("*", []):
            handler(event)

    def recent(self, limit: int = 25) -> list[DomainEvent]:
        return list(reversed(self._history[-limit:]))

    def clear(self) -> None:
        self._handlers.clear()
        self._history.clear()
