from __future__ import annotations

from collections import defaultdict

from .event import Event
from .exceptions import SubscriberAlreadyRegistered, SubscriberNotFound
from .subscriber import EventSubscriber


class EventBus:
    """
    Synchronous Event Bus.
    """

    def __init__(self) -> None:
        self._subscribers: dict[type[Event], list[EventSubscriber]] = defaultdict(list)

    def subscribe(
        self,
        event_type: type[Event],
        subscriber: EventSubscriber,
    ) -> None:

        subscribers = self._subscribers[event_type]

        if subscriber in subscribers:
            raise SubscriberAlreadyRegistered(
                f"{subscriber.__class__.__name__} already subscribed."
            )

        subscribers.append(subscriber)

    def unsubscribe(
        self,
        event_type: type[Event],
        subscriber: EventSubscriber,
    ) -> None:

        subscribers = self._subscribers[event_type]

        if subscriber not in subscribers:
            raise SubscriberNotFound(f"{subscriber.__class__.__name__} not subscribed.")

        subscribers.remove(subscriber)

    def publish(self, event: Event) -> None:

        for subscriber in self._subscribers[type(event)]:
            subscriber.handle(event)

    def clear(self) -> None:
        self._subscribers.clear()

    def has_subscribers(
        self,
        event_type: type[Event],
    ) -> bool:

        return bool(self._subscribers[event_type])

    def subscriber_count(
        self,
        event_type: type[Event],
    ) -> int:

        return len(self._subscribers[event_type])
