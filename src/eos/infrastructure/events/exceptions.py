"""
Event Bus Exceptions
"""


class EventBusError(Exception):
    """Base Event Bus exception."""


class SubscriberAlreadyRegistered(EventBusError):
    """Raised when subscriber already exists."""


class SubscriberNotFound(EventBusError):
    """Raised when subscriber is not registered."""
