"""
EOS Plugin Loader
~~~~~~~~~~~~~~~~~

Loads and validates EOS plugins.
"""

from __future__ import annotations

from .exceptions import (
    PluginDependencyError,
    PluginLoadError,
)
from .plugin import Plugin
from .registry import PluginRegistry


class PluginLoader:
    """
    Responsible for loading plugins.
    """

    def __init__(
        self,
        registry: PluginRegistry,
    ) -> None:
        self._registry = registry

    def load(
        self,
        plugin: Plugin,
    ) -> None:
        """
        Validate and load a plugin.
        """
        self._validate_dependencies(plugin)

        try:
            plugin.load()

        except Exception as exc:
            raise PluginLoadError(f"Failed to load plugin '{plugin.name}'.") from exc

    def unload(
        self,
        plugin: Plugin,
    ) -> None:
        """
        Unload a plugin.
        """
        plugin.unload()

    def _validate_dependencies(
        self,
        plugin: Plugin,
    ) -> None:
        """
        Validate plugin dependencies.
        """
        for dependency in plugin.metadata.dependencies:
            if not self._registry.has_plugin(dependency):
                raise PluginDependencyError(
                    f"Missing dependency "
                    f"'{dependency}' "
                    f"for plugin "
                    f"'{plugin.name}'."
                )
