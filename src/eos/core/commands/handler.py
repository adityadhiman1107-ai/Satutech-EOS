"""
EOS Command Handler
~~~~~~~~~~~~~~~~~~~

Abstract base class for command handlers.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .command import Command


class CommandHandler[T: Command](ABC):
    """
    Base class for all EOS command handlers.

    Every command must have exactly one handler.
    """

    @abstractmethod
    def execute(self, command: T) -> None:
        """
        Execute a command.
        """
        raise NotImplementedError
