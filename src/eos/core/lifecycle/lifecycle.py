"""
EOS Lifecycle Component
~~~~~~~~~~~~~~~~~~~~~~~

Base lifecycle contract for all EOS components.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .state import LifecycleState


class LifecycleComponent(ABC):
    """
    Base class for every lifecycle-aware EOS component.

    Every major subsystem (Database, Cache, Scheduler,
    Memory Engine, AI Engine, Plugin Manager, etc.)
    must inherit from this class.
    """

    def __init__(self) -> None:
        self._state = LifecycleState.CREATED

    @property
    def state(self) -> LifecycleState:
        """
        Current lifecycle state.
        """
        return self._state

    @property
    def is_running(self) -> bool:
        """
        Returns True if the component is currently running.
        """
        return self._state is LifecycleState.RUNNING

    @property
    def is_initialized(self) -> bool:
        """
        Returns True if initialization has completed.
        """
        return self._state is not LifecycleState.CREATED

    @abstractmethod
    def initialize(self) -> None:
        """
        Allocate resources and prepare the component.
        """
        raise NotImplementedError

    @abstractmethod
    def start(self) -> None:
        """
        Start the component.
        """
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        """
        Stop the component.
        """
        raise NotImplementedError

    @abstractmethod
    def cleanup(self) -> None:
        """
        Release all resources owned by the component.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}" f"(state={self._state!s})"
