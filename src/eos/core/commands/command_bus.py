"""
EOS Command Bus
~~~~~~~~~~~~~~~

Thread-safe in-memory command bus.
"""

from __future__ import annotations

from threading import RLock

from .command import Command
from .exceptions import (
    CommandAlreadyRegisteredError,
    CommandHandlerError,
    CommandNotRegisteredError,
)
from .handler import CommandHandler


class CommandBus:
    """
    Thread-safe command bus.

    Exactly one handler can be registered
    for each command.
    """

    def __init__(self) -> None:
        self._handlers: dict[str, CommandHandler] = {}
        self._lock = RLock()

    def register(
        self,
        command_name: str,
        handler: CommandHandler,
    ) -> None:
        """
        Register a handler for a command.
        """
        with self._lock:
            if command_name in self._handlers:
                raise CommandAlreadyRegisteredError(
                    f"Handler already registered for '{command_name}'."
                )

            self._handlers[command_name] = handler

    def unregister(self, command_name: str) -> None:
        """
        Remove a registered handler.
        """
        with self._lock:
            self._handlers.pop(command_name, None)

    def execute(self, command: Command) -> None:
        """
        Execute a command.
        """
        with self._lock:
            handler = self._handlers.get(command.name)

        if handler is None:
            raise CommandNotRegisteredError(
                f"No handler registered for '{command.name}'."
            )

        try:
            handler.execute(command)

        except Exception as exc:
            raise CommandHandlerError(
                f"Handler failed while executing '{command.name}'."
            ) from exc

    def has_handler(self, command_name: str) -> bool:
        """
        Returns True if a handler exists.
        """
        with self._lock:
            return command_name in self._handlers

    def handler_count(self) -> int:
        """
        Returns total registered handlers.
        """
        with self._lock:
            return len(self._handlers)

    def clear(self) -> None:
        """
        Remove all handlers.
        """
        with self._lock:
            self._handlers.clear()
