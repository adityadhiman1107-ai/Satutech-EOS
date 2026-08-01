from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable
from threading import RLock
from typing import Any

from .event import Event
from .exceptions import EventHandlerError

EventHandler = Callable[[Event], Any]


class EventBus:
    """
    Thread-safe in-memory event bus.

    Supports:
    - Subscribe / Unsubscribe
    - Publish events
    - Multiple handlers
    - Thread-safe operations
    """

    def __init__(self) -> None:
        self._subscribers: dict[str, list[EventHandler]] = defaultdict(list)
        self._lock = RLock()

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        """
        Register a handler for an event.

        Duplicate handlers are ignored.
        """
        with self._lock:
            handlers = self._subscribers[event_name]

            if handler not in handlers:
                handlers.append(handler)

    def unsubscribe(self, event_name: str, handler: EventHandler) -> None:
        """
        Remove a handler from an event.

        If the handler or event does not exist,
        this method silently returns.
        """
        with self._lock:
            handlers = self._subscribers.get(event_name)

            if handlers is None:
                return

            if handler in handlers:
                handlers.remove(handler)

            if not handlers:
                self._subscribers.pop(event_name, None)

    def publish(self, event: Event) -> None:
        """
        Publish an event to all subscribed handlers.

        A snapshot of subscribers is taken before invoking
        handlers to avoid race conditions.
        """
        with self._lock:
            handlers = tuple(self._subscribers.get(event.name, ()))

        for handler in handlers:
            try:
                handler(event)
            except Exception as exc:
                raise EventHandlerError(
                    f"Handler failed while processing event '{event.name}'."
                ) from exc

    def has_subscribers(self, event_name: str) -> bool:
        """
        Return True if the event has at least one subscriber.
        """
        with self._lock:
            return bool(self._subscribers.get(event_name))

    def subscriber_count(self, event_name: str) -> int:
        """
        Return the number of subscribers for an event.
        """
        with self._lock:
            return len(self._subscribers.get(event_name, ()))

    def clear(self) -> None:
        """
        Remove all registered subscribers.
        """
        with self._lock:
            self._subscribers.clear()
