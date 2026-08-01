"""
EOS Plugin Exceptions
~~~~~~~~~~~~~~~~~~~~~

Exceptions used by the EOS plugin system.
"""

from __future__ import annotations


class PluginError(Exception):
    """
    Base exception for all plugin-related errors.
    """


class PluginAlreadyRegisteredError(PluginError):
    """
    Raised when a plugin is registered more than once.
    """


class PluginNotFoundError(PluginError):
    """
    Raised when a requested plugin cannot be found.
    """


class PluginLoadError(PluginError):
    """
    Raised when a plugin fails to load.
    """


class PluginUnloadError(PluginError):
    """
    Raised when a plugin fails to unload.
    """


class PluginDependencyError(PluginError):
    """
    Raised when plugin dependencies cannot be resolved.
    """


class PluginValidationError(PluginError):
    """
    Raised when plugin metadata is invalid.
    """
