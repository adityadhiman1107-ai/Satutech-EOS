"""
EOS Plugin
~~~~~~~~~~

Base class for all EOS plugins.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .metadata import PluginMetadata


class Plugin(ABC):
    """
    Base class for every EOS plugin.
    """

    def __init__(
        self,
        metadata: PluginMetadata,
    ) -> None:
        self._metadata = metadata
        self._loaded = False
        self._enabled = metadata.enabled_by_default

    # ---------------------------------------------------------
    # Metadata
    # ---------------------------------------------------------

    @property
    def metadata(self) -> PluginMetadata:
        """
        Plugin metadata.
        """
        return self._metadata

    @property
    def name(self) -> str:
        """
        Plugin name.
        """
        return self._metadata.name

    @property
    def version(self) -> str:
        """
        Plugin version.
        """
        return self._metadata.version

    # ---------------------------------------------------------
    # State
    # ---------------------------------------------------------

    @property
    def loaded(self) -> bool:
        """
        Returns True if the plugin is loaded.
        """
        return self._loaded

    @property
    def enabled(self) -> bool:
        """
        Returns True if the plugin is enabled.
        """
        return self._enabled

    def enable(self) -> None:
        """
        Enable the plugin.
        """
        self._enabled = True

    def disable(self) -> None:
        """
        Disable the plugin.
        """
        self._enabled = False

    # ---------------------------------------------------------
    # Lifecycle
    # ---------------------------------------------------------

    def load(self) -> None:
        """
        Load the plugin.
        """
        if self._loaded:
            return

        self.on_load()
        self._loaded = True

    def unload(self) -> None:
        """
        Unload the plugin.
        """
        if not self._loaded:
            return

        self.on_unload()
        self._loaded = False

    @abstractmethod
    def on_load(self) -> None:
        """
        Called when the plugin is loaded.
        """

    @abstractmethod
    def on_unload(self) -> None:
        """
        Called when the plugin is unloaded.
        """

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"version='{self.version}', "
            f"loaded={self.loaded})"
        )
