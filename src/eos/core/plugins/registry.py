"""
EOS Plugin Registry
~~~~~~~~~~~~~~~~~~~

Stores and manages plugin registrations.
"""

from __future__ import annotations

from threading import RLock

from .exceptions import (
    PluginAlreadyRegisteredError,
    PluginNotFoundError,
)
from .plugin import Plugin


class PluginRegistry:
    """
    Thread-safe registry for EOS plugins.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, Plugin] = {}
        self._lock = RLock()

    def register(
        self,
        plugin: Plugin,
    ) -> None:
        """
        Register a plugin.
        """
        with self._lock:
            name = plugin.name

            if name in self._plugins:
                raise PluginAlreadyRegisteredError(
                    f"Plugin '{name}' is already registered."
                )

            self._plugins[name] = plugin

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove a plugin from the registry.
        """
        with self._lock:
            if name not in self._plugins:
                raise PluginNotFoundError(f"Plugin '{name}' was not found.")

            del self._plugins[name]

    def get(
        self,
        name: str,
    ) -> Plugin:
        """
        Return a registered plugin.
        """
        with self._lock:
            try:
                return self._plugins[name]

            except KeyError as exc:
                raise PluginNotFoundError(f"Plugin '{name}' was not found.") from exc

    def has_plugin(
        self,
        name: str,
    ) -> bool:
        """
        Returns True if a plugin is registered.
        """
        with self._lock:
            return name in self._plugins

    def plugins(self) -> tuple[Plugin, ...]:
        """
        Returns all registered plugins.
        """
        with self._lock:
            return tuple(self._plugins.values())

    def clear(self) -> None:
        """
        Remove all registered plugins.
        """
        with self._lock:
            self._plugins.clear()

    def plugin_count(self) -> int:
        """
        Returns the number of registered plugins.
        """
        with self._lock:
            return len(self._plugins)

    def __len__(self) -> int:
        return self.plugin_count()

    def __contains__(
        self,
        name: str,
    ) -> bool:
        return self.has_plugin(name)

    def __iter__(self):
        return iter(self.plugins())
