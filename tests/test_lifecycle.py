from __future__ import annotations

import pytest

from eos.core.lifecycle.exceptions import (
    LifecycleInitializationError,
    LifecycleStartError,
)
from eos.core.lifecycle.lifecycle import LifecycleComponent
from eos.core.lifecycle.manager import LifecycleManager
from eos.core.lifecycle.state import LifecycleState


class DummyComponent(LifecycleComponent):
    def __init__(self) -> None:
        super().__init__()

        self.initialized = False
        self.started = False
        self.stopped = False
        self.cleaned = False

    def initialize(self) -> None:
        self.initialized = True

    def start(self) -> None:
        self.started = True

    def stop(self) -> None:
        self.stopped = True

    def cleanup(self) -> None:
        self.cleaned = True


class InitializationFailureComponent(DummyComponent):
    def initialize(self) -> None:
        raise RuntimeError("Initialization failed")


class StartupFailureComponent(DummyComponent):
    def start(self) -> None:
        raise RuntimeError("Startup failed")


# ---------------------------------------------------------
# LifecycleComponent
# ---------------------------------------------------------


def test_initial_state() -> None:
    component = DummyComponent()

    assert component.state is LifecycleState.CREATED
    assert component.is_running is False
    assert component.is_initialized is False


def test_repr() -> None:
    component = DummyComponent()

    assert "DummyComponent" in repr(component)


# ---------------------------------------------------------
# Registration
# ---------------------------------------------------------


def test_register_component() -> None:
    manager = LifecycleManager()

    manager.register("database", DummyComponent())

    assert manager.has_component("database")
    assert manager.component_count() == 1


def test_duplicate_registration() -> None:
    manager = LifecycleManager()

    manager.register("database", DummyComponent())

    with pytest.raises(ValueError):
        manager.register("database", DummyComponent())


def test_unregister_component() -> None:
    manager = LifecycleManager()

    manager.register("database", DummyComponent())

    manager.unregister("database")

    assert manager.component_count() == 0
    assert not manager.has_component("database")


def test_unregister_unknown_component() -> None:
    manager = LifecycleManager()

    manager.unregister("unknown")

    assert manager.component_count() == 0


def test_clear() -> None:
    manager = LifecycleManager()

    manager.register("one", DummyComponent())
    manager.register("two", DummyComponent())

    manager.clear()

    assert manager.component_count() == 0


# ---------------------------------------------------------
# Startup / Shutdown
# ---------------------------------------------------------


def test_start_component() -> None:
    manager = LifecycleManager()

    component = DummyComponent()

    manager.register("database", component)

    manager.start()

    assert component.initialized
    assert component.started
    assert component.state is LifecycleState.RUNNING


def test_stop_component() -> None:
    manager = LifecycleManager()

    component = DummyComponent()

    manager.register("database", component)

    manager.start()
    manager.stop()

    assert component.stopped
    assert component.cleaned
    assert component.state is LifecycleState.STOPPED


# ---------------------------------------------------------
# Failure
# ---------------------------------------------------------


def test_initialization_failure() -> None:
    manager = LifecycleManager()

    manager.register(
        "database",
        InitializationFailureComponent(),
    )

    with pytest.raises(LifecycleInitializationError):
        manager.start()


def test_startup_failure() -> None:
    manager = LifecycleManager()

    manager.register(
        "database",
        StartupFailureComponent(),
    )

    with pytest.raises(LifecycleStartError):
        manager.start()


# ---------------------------------------------------------
# Multiple Components
# ---------------------------------------------------------


def test_multiple_components() -> None:
    manager = LifecycleManager()

    first = DummyComponent()
    second = DummyComponent()

    manager.register("one", first)
    manager.register("two", second)

    manager.start()

    assert first.started
    assert second.started

    manager.stop()

    assert first.cleaned
    assert second.cleaned


def test_has_component() -> None:
    manager = LifecycleManager()

    assert not manager.has_component("cache")

    manager.register("cache", DummyComponent())

    assert manager.has_component("cache")


def test_component_count() -> None:
    manager = LifecycleManager()

    manager.register("one", DummyComponent())
    manager.register("two", DummyComponent())
    manager.register("three", DummyComponent())

    assert manager.component_count() == 3
