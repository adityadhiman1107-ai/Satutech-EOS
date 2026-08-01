"""
EOS Command Exceptions
~~~~~~~~~~~~~~~~~~~~~~

Exceptions used by the EOS command system.
"""

from __future__ import annotations


class CommandError(Exception):
    """
    Base exception for all command-related errors.
    """


class CommandHandlerError(CommandError):
    """
    Raised when a command handler fails during execution.
    """


class CommandAlreadyRegisteredError(CommandError):
    """
    Raised when attempting to register a handler
    for a command that already has one.
    """


class CommandNotRegisteredError(CommandError):
    """
    Raised when no handler is registered
    for a command.
    """
