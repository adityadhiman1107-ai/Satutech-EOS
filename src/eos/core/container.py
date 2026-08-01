"""
EOS Service Container
~~~~~~~~~~~~~~~~~~~~~

Dependency Injection (DI) container for EOS.
"""

from __future__ import annotations

from collections.abc import Callable
from threading import Lock
from typing import Any


class ServiceNotFoundError(Exception):
    """Raised when a service is not registered."""


class DuplicateServiceError(Exception):
    """Raised when a service is already registered."""


class ServiceContainer:
    """
    Thread-safe Dependency Injection container.
    """

    def __init__(self) -> None:
        self._singletons: dict[type[Any], Any] = {}
        self._factories: dict[type[Any], Callable[[], Any]] = {}
        self._lock = Lock()

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    def register_singleton(
        self,
        interface: type[Any],
        instance: Any,
    ) -> None:
        with self._lock:
            if interface in self:
                raise DuplicateServiceError(f"{interface.__name__} already registered.")

            self._singletons[interface] = instance

    def register_factory(
        self,
        interface: type[Any],
        factory: Callable[[], Any],
    ) -> None:
        with self._lock:
            if interface in self:
                raise DuplicateServiceError(f"{interface.__name__} already registered.")

            self._factories[interface] = factory

    # ---------------------------------------------------------
    # Resolve
    # ---------------------------------------------------------

    def resolve(self, interface: type[Any]) -> Any:
        if interface in self._singletons:
            return self._singletons[interface]

        if interface in self._factories:
            return self._factories[interface]()

        raise ServiceNotFoundError(f"{interface.__name__} is not registered.")

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def is_registered(self, interface: type[Any]) -> bool:
        return interface in self

    def remove(self, interface: type[Any]) -> None:
        self._singletons.pop(interface, None)
        self._factories.pop(interface, None)

    def clear(self) -> None:
        self._singletons.clear()
        self._factories.clear()

    # ---------------------------------------------------------
    # Magic Methods
    # ---------------------------------------------------------

    def __contains__(self, interface: object) -> bool:
        return interface in self._singletons or interface in self._factories

    def __len__(self) -> int:
        return len(self._singletons) + len(self._factories)
