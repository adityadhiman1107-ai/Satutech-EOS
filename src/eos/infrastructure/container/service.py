"""
Base service class for all EOS services.

Every core service (Database, AI, Memory, Voice, etc.)
should inherit from this class.
"""

from __future__ import annotations

from typing import Final


class BaseService:
    """
    Base class for all EOS services.

    Provides a common lifecycle interface that every
    service in the application follows.
    """

    SERVICE_NAME: Final[str] = "BaseService"

    def start(self) -> None:
        """
        Start the service.

        Override in child classes if startup logic is required.
        """
        return

    def stop(self) -> None:
        """
        Stop the service.

        Override in child classes if cleanup logic is required.
        """
        return

    @property
    def service_name(self) -> str:
        """
        Returns the service name.
        """
        return self.SERVICE_NAME
