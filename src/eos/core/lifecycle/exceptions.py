"""
EOS Lifecycle Exceptions
~~~~~~~~~~~~~~~~~~~~~~~~

Exceptions used by the EOS lifecycle system.
"""

from __future__ import annotations


class LifecycleError(Exception):
    """
    Base exception for all lifecycle-related errors.
    """


class LifecycleStateError(LifecycleError):
    """
    Raised when an invalid lifecycle state transition occurs.
    """


class LifecycleInitializationError(LifecycleError):
    """
    Raised when component initialization fails.
    """


class LifecycleStartError(LifecycleError):
    """
    Raised when a component fails to start.
    """


class LifecycleStopError(LifecycleError):
    """
    Raised when a component fails to stop.
    """


class LifecycleCleanupError(LifecycleError):
    """
    Raised when component cleanup fails.
    """
