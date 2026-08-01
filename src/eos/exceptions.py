"""
EOS Custom Exceptions
"""


class EOSException(Exception):
    """Base exception for all EOS errors."""

    def __init__(self, message: str = "An EOS error occurred"):
        super().__init__(message)


# ==========================================================
# Configuration
# ==========================================================


class ConfigurationError(EOSException):
    """Raised when configuration loading fails."""


# ==========================================================
# Application
# ==========================================================


class StartupError(EOSException):
    """Raised when EOS fails during startup."""


class ShutdownError(EOSException):
    """Raised when EOS fails during shutdown."""


# ==========================================================
# AI
# ==========================================================


class AIError(EOSException):
    """Base AI exception."""


class ModelLoadError(AIError):
    """Raised when an AI model cannot be loaded."""


# ==========================================================
# Memory
# ==========================================================


class MemoryError(EOSException):
    """Base memory exception."""


# ==========================================================
# Plugin
# ==========================================================


class PluginError(EOSException):
    """Base plugin exception."""


class PluginLoadError(PluginError):
    """Raised when a plugin fails to load."""


# ==========================================================
# Database
# ==========================================================


class DatabaseError(EOSException):
    """Database-related exception."""
