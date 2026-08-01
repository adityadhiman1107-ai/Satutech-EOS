"""
EOS Plugin Manager
~~~~~~~~~~~~~~~~~~

Coordinates plugin registration, loading,
and unloading.
"""

from __future__ import annotations

from threading import RLock

from .loader import PluginLoader
from .plugin import Plugin
from .registry import PluginRegistry


class PluginManager:
    """
    Coordinates the EOS plugin system.
    """

    def __init__(self) -> None:
        self._registry = PluginRegistry()
        self._loader = PluginLoader(self._registry)

        self._lock = RLock()

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    def register(
        self,
        plugin: Plugin,
    ) -> None:
        """
        Register a plugin.
        """
        with self._lock:
            self._registry.register(plugin)

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Unregister a plugin.
        """
        with self._lock:
            plugin = self._registry.get(name)

            if plugin.loaded:
                self._loader.unload(plugin)

            self._registry.unregister(name)

    # ---------------------------------------------------------
    # Lifecycle
    # ---------------------------------------------------------

    def load(
        self,
        name: str,
    ) -> None:
        """
        Load a registered plugin.
        """
        with self._lock:
            plugin = self._registry.get(name)
            self._loader.load(plugin)

    def unload(
        self,
        name: str,
    ) -> None:
        """
        Unload a registered plugin.
        """
        with self._lock:
            plugin = self._registry.get(name)
            self._loader.unload(plugin)

    # ---------------------------------------------------------
    # Queries
    # ---------------------------------------------------------

    def get(
        self,
        name: str,
    ) -> Plugin:
        """
        Return a registered plugin.
        """
        return self._registry.get(name)

    def has_plugin(
        self,
        name: str,
    ) -> bool:
        """
        Returns True if the plugin exists.
        """
        return self._registry.has_plugin(name)

    def plugins(self) -> tuple[Plugin, ...]:
        """
        Return all registered plugins.
        """
        return self._registry.plugins()

    def plugin_count(self) -> int:
        """
        Return the number of registered plugins.
        """
        return self._registry.plugin_count()

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def clear(self) -> None:
        """
        Unload and remove every plugin.
        """
        with self._lock:
            for plugin in self._registry.plugins():
                if plugin.loaded:
                    self._loader.unload(plugin)

            self._registry.clear()

    def __len__(self) -> int:
        return self.plugin_count()

    def __contains__(
        self,
        name: str,
    ) -> bool:
        return self.has_plugin(name)

    def __iter__(self):
        return iter(self.plugins())
