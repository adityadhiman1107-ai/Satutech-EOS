"""
EOS Lifecycle Manager
~~~~~~~~~~~~~~~~~~~~~

Coordinates the lifecycle of EOS components.
"""

from __future__ import annotations

from threading import RLock

from .exceptions import (
    LifecycleCleanupError,
    LifecycleInitializationError,
    LifecycleStartError,
    LifecycleStopError,
)
from .lifecycle import LifecycleComponent
from .state import LifecycleState


class LifecycleManager:
    """
    Coordinates lifecycle-aware EOS components.

    Components are initialized and started in
    registration order.

    Components are stopped in reverse order.
    """

    def __init__(self) -> None:
        self._components: dict[str, LifecycleComponent] = {}
        self._lock = RLock()

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    def register(
        self,
        name: str,
        component: LifecycleComponent,
    ) -> None:
        """
        Register a lifecycle component.
        """
        with self._lock:
            if name in self._components:
                raise ValueError(f"Component '{name}' is already registered.")

            self._components[name] = component

    def unregister(self, name: str) -> None:
        """
        Remove a registered component.
        """
        with self._lock:
            self._components.pop(name, None)

    # ---------------------------------------------------------
    # Lifecycle
    # ---------------------------------------------------------

    def start(self) -> None:
        """
        Initialize and start every registered component.

        If startup fails, already-started components
        are rolled back.
        """
        with self._lock:
            components = tuple(self._components.values())

        started: list[LifecycleComponent] = []

        for component in components:
            try:
                component._state = LifecycleState.INITIALIZED
                component.initialize()

            except Exception as exc:
                raise LifecycleInitializationError(
                    f"Failed to initialize " f"{component.__class__.__name__}."
                ) from exc

            try:
                component._state = LifecycleState.STARTING
                component.start()

                component._state = LifecycleState.RUNNING

                started.append(component)

            except Exception as exc:
                self._rollback(started)

                raise LifecycleStartError(
                    f"Failed to start " f"{component.__class__.__name__}."
                ) from exc

    def stop(self) -> None:
        """
        Stop all registered components in reverse order.
        """
        with self._lock:
            components = tuple(reversed(self._components.values()))

        for component in components:
            try:
                component._state = LifecycleState.STOPPING

                component.stop()

                component.cleanup()

                component._state = LifecycleState.STOPPED

            except Exception as exc:
                raise LifecycleStopError(
                    f"Failed to stop " f"{component.__class__.__name__}."
                ) from exc

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def has_component(self, name: str) -> bool:
        """
        Returns True if a component is registered.
        """
        with self._lock:
            return name in self._components

    def component_count(self) -> int:
        """
        Returns the number of registered components.
        """
        with self._lock:
            return len(self._components)

    def clear(self) -> None:
        """
        Remove all registered components.
        """
        with self._lock:
            self._components.clear()

    # ---------------------------------------------------------
    # Internal
    # ---------------------------------------------------------

    def _rollback(
        self,
        started: list[LifecycleComponent],
    ) -> None:
        """
        Roll back already-started components.
        """
        for component in reversed(started):
            try:
                component._state = LifecycleState.STOPPING

                component.stop()

                component.cleanup()

                component._state = LifecycleState.STOPPED

            except Exception as exc:
                raise LifecycleCleanupError(
                    f"Rollback failed for " f"{component.__class__.__name__}."
                ) from exc
