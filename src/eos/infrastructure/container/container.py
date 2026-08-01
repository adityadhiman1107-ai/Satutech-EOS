"""
Dependency Injection Container for EOS.

This container manages application services and provides
a central place to register and retrieve them.
"""

from __future__ import annotations

from .exceptions import ServiceAlreadyRegisteredError, ServiceNotFoundError
from .service import BaseService


class ServiceContainer:
    """
    Dependency Injection Container.

    Stores and manages singleton service instances.
    """

    def __init__(self) -> None:
        self._services: dict[type[BaseService], BaseService] = {}

    def register(self, service: BaseService) -> None:
        """
        Register a service instance.
        """
        service_type = type(service)

        if service_type in self._services:
            raise ServiceAlreadyRegisteredError(
                f"{service_type.__name__} is already registered."
            )

        self._services[service_type] = service

    def get(self, service_type: type[BaseService]) -> BaseService:
        """
        Retrieve a registered service.
        """
        if service_type not in self._services:
            raise ServiceNotFoundError(f"{service_type.__name__} is not registered.")

        return self._services[service_type]

    def has(self, service_type: type[BaseService]) -> bool:
        """
        Check whether a service is registered.
        """
        return service_type in self._services

    def unregister(self, service_type: type[BaseService]) -> None:
        """
        Remove a registered service.
        """
        if service_type not in self._services:
            raise ServiceNotFoundError(f"{service_type.__name__} is not registered.")

        del self._services[service_type]

    def clear(self) -> None:
        """
        Remove all registered services.
        """
        self._services.clear()

    def list_services(self) -> list[str]:
        """
        Return a list of registered service names.
        """
        return [service.__name__ for service in self._services]
