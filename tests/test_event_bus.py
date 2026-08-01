from __future__ import annotations

import pytest

from eos.core.events.event import Event
from eos.core.events.event_bus import EventBus
from eos.core.events.exceptions import EventHandlerError


def test_subscribe_registers_handler() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        pass

    bus.subscribe("user.created", handler)

    assert bus.has_subscribers("user.created")
    assert bus.subscriber_count("user.created") == 1


def test_duplicate_subscription_is_ignored() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        pass

    bus.subscribe("user.created", handler)
    bus.subscribe("user.created", handler)

    assert bus.subscriber_count("user.created") == 1


def test_unsubscribe_removes_handler() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        pass

    bus.subscribe("user.created", handler)
    bus.unsubscribe("user.created", handler)

    assert not bus.has_subscribers("user.created")
    assert bus.subscriber_count("user.created") == 0


def test_unsubscribe_unknown_handler_does_not_fail() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        pass

    bus.unsubscribe("unknown", handler)

    assert not bus.has_subscribers("unknown")


def test_publish_calls_handler() -> None:
    bus = EventBus()
    received: list[Event] = []

    def handler(event: Event) -> None:
        received.append(event)

    bus.subscribe("user.created", handler)

    event = Event(name="user.created")

    bus.publish(event)

    assert received == [event]


def test_publish_calls_multiple_handlers() -> None:
    bus = EventBus()

    counter = {"count": 0}

    def handler_one(event: Event) -> None:
        counter["count"] += 1

    def handler_two(event: Event) -> None:
        counter["count"] += 1

    bus.subscribe("user.created", handler_one)
    bus.subscribe("user.created", handler_two)

    bus.publish(Event(name="user.created"))

    assert counter["count"] == 2


def test_publish_without_subscribers_does_not_fail() -> None:
    bus = EventBus()

    bus.publish(Event(name="unknown.event"))

    assert True


def test_handler_exception_is_wrapped() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        raise RuntimeError("boom")

    bus.subscribe("user.created", handler)

    with pytest.raises(EventHandlerError):
        bus.publish(Event(name="user.created"))


def test_clear_removes_all_subscribers() -> None:
    bus = EventBus()

    def handler(event: Event) -> None:
        pass

    bus.subscribe("event.one", handler)
    bus.subscribe("event.two", handler)

    bus.clear()

    assert not bus.has_subscribers("event.one")
    assert not bus.has_subscribers("event.two")


def test_subscriber_count_for_unknown_event() -> None:
    bus = EventBus()

    assert bus.subscriber_count("unknown") == 0
