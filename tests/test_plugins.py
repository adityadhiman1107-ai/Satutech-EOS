from __future__ import annotations

import pytest

from eos.core.plugins.exceptions import (
    PluginAlreadyRegisteredError,
    PluginDependencyError,
    PluginNotFoundError,
)
from eos.core.plugins.manager import PluginManager
from eos.core.plugins.metadata import PluginMetadata
from eos.core.plugins.plugin import Plugin


class DummyPlugin(Plugin):
    def __init__(self, metadata: PluginMetadata) -> None:
        super().__init__(metadata)
        self.loaded_called = False
        self.unloaded_called = False

    def on_load(self) -> None:
        self.loaded_called = True

    def on_unload(self) -> None:
        self.unloaded_called = True


# ---------------------------------------------------------
# Metadata
# ---------------------------------------------------------


def test_metadata() -> None:
    metadata = PluginMetadata(
        name="plugin",
        version="1.0.0",
    )

    assert metadata.name == "plugin"
    assert metadata.version == "1.0.0"


def test_empty_name() -> None:
    with pytest.raises(ValueError):
        PluginMetadata(
            name="",
            version="1.0.0",
        )


def test_empty_version() -> None:
    with pytest.raises(ValueError):
        PluginMetadata(
            name="plugin",
            version="",
        )


# ---------------------------------------------------------
# Plugin
# ---------------------------------------------------------


def test_plugin_initial_state() -> None:
    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    assert not plugin.loaded
    assert plugin.enabled


def test_plugin_load() -> None:
    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    plugin.load()

    assert plugin.loaded
    assert plugin.loaded_called


def test_plugin_unload() -> None:
    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    plugin.load()
    plugin.unload()

    assert not plugin.loaded
    assert plugin.unloaded_called


# ---------------------------------------------------------
# Manager
# ---------------------------------------------------------


def test_register_plugin() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    manager.register(plugin)

    assert manager.plugin_count() == 1
    assert manager.has_plugin("plugin")


def test_duplicate_plugin() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    manager.register(plugin)

    with pytest.raises(
        PluginAlreadyRegisteredError,
    ):
        manager.register(plugin)


def test_unregister_plugin() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    manager.register(plugin)
    manager.unregister("plugin")

    assert manager.plugin_count() == 0


def test_unregister_unknown_plugin() -> None:
    manager = PluginManager()

    with pytest.raises(
        PluginNotFoundError,
    ):
        manager.unregister("unknown")


def test_load_plugin() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    manager.register(plugin)

    manager.load("plugin")

    assert plugin.loaded


def test_unload_plugin() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            "plugin",
            "1.0.0",
        )
    )

    manager.register(plugin)

    manager.load("plugin")
    manager.unload("plugin")

    assert not plugin.loaded


def test_dependency_validation() -> None:
    manager = PluginManager()

    plugin = DummyPlugin(
        PluginMetadata(
            name="plugin",
            version="1.0.0",
            dependencies=("database",),
        )
    )

    manager.register(plugin)

    with pytest.raises(
        PluginDependencyError,
    ):
        manager.load("plugin")


def test_clear() -> None:
    manager = PluginManager()

    manager.register(
        DummyPlugin(
            PluginMetadata(
                "a",
                "1.0.0",
            )
        )
    )

    manager.register(
        DummyPlugin(
            PluginMetadata(
                "b",
                "1.0.0",
            )
        )
    )

    manager.clear()

    assert manager.plugin_count() == 0


def test_iter() -> None:
    manager = PluginManager()

    manager.register(
        DummyPlugin(
            PluginMetadata(
                "plugin",
                "1.0.0",
            )
        )
    )

    assert len(tuple(manager)) == 1
