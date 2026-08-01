from __future__ import annotations

import pytest

from eos.core.commands.command import Command
from eos.core.commands.command_bus import CommandBus
from eos.core.commands.exceptions import (
    CommandAlreadyRegisteredError,
    CommandHandlerError,
    CommandNotRegisteredError,
)
from eos.core.commands.handler import CommandHandler


class DummyCommand(Command):
    """Command used for testing."""


class DummyHandler(CommandHandler[DummyCommand]):
    def __init__(self) -> None:
        self.executed = False
        self.command: DummyCommand | None = None

    def execute(self, command: DummyCommand) -> None:
        self.executed = True
        self.command = command


class FailingHandler(CommandHandler[DummyCommand]):
    def execute(self, command: DummyCommand) -> None:
        raise RuntimeError("Handler failed")


def test_register_handler() -> None:
    bus = CommandBus()
    handler = DummyHandler()

    bus.register("test.command", handler)

    assert bus.has_handler("test.command")
    assert bus.handler_count() == 1


def test_duplicate_registration() -> None:
    bus = CommandBus()
    handler = DummyHandler()

    bus.register("test.command", handler)

    with pytest.raises(CommandAlreadyRegisteredError):
        bus.register("test.command", handler)


def test_unregister_handler() -> None:
    bus = CommandBus()
    handler = DummyHandler()

    bus.register("test.command", handler)
    bus.unregister("test.command")

    assert not bus.has_handler("test.command")
    assert bus.handler_count() == 0


def test_execute_command() -> None:
    bus = CommandBus()
    handler = DummyHandler()

    bus.register("test.command", handler)

    command = DummyCommand(name="test.command")

    bus.execute(command)

    assert handler.executed
    assert handler.command == command


def test_execute_without_handler() -> None:
    bus = CommandBus()

    with pytest.raises(CommandNotRegisteredError):
        bus.execute(DummyCommand(name="unknown.command"))


def test_handler_exception_is_wrapped() -> None:
    bus = CommandBus()

    bus.register("test.command", FailingHandler())

    with pytest.raises(CommandHandlerError):
        bus.execute(DummyCommand(name="test.command"))


def test_has_handler() -> None:
    bus = CommandBus()
    handler = DummyHandler()

    assert not bus.has_handler("test.command")

    bus.register("test.command", handler)

    assert bus.has_handler("test.command")


def test_handler_count() -> None:
    bus = CommandBus()

    bus.register("command.one", DummyHandler())
    bus.register("command.two", DummyHandler())

    assert bus.handler_count() == 2


def test_clear() -> None:
    bus = CommandBus()

    bus.register("command.one", DummyHandler())
    bus.register("command.two", DummyHandler())

    bus.clear()

    assert bus.handler_count() == 0


def test_unregister_unknown_command() -> None:
    bus = CommandBus()

    bus.unregister("unknown.command")

    assert bus.handler_count() == 0
