"""
EOS Lifecycle States
~~~~~~~~~~~~~~~~~~~~

Defines the lifecycle states used throughout EOS.
"""

from __future__ import annotations

from enum import StrEnum, auto


class LifecycleState(StrEnum):
    """
    Represents the lifecycle state of an EOS component.
    """

    CREATED = auto()
    INITIALIZED = auto()
    STARTING = auto()
    RUNNING = auto()
    STOPPING = auto()
    STOPPED = auto()

    @property
    def is_active(self) -> bool:
        """
        Returns True if the component is considered active.
        """
        return self in {
            LifecycleState.STARTING,
            LifecycleState.RUNNING,
        }

    @property
    def is_terminal(self) -> bool:
        """
        Returns True if the lifecycle has reached a terminal state.
        """
        return self is LifecycleState.STOPPED
