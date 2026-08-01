import pytest

from eos.core.container import (
    DuplicateServiceError,
    ServiceContainer,
    ServiceNotFoundError,
)


class Logger:
    pass


class Database:
    pass


def test_register_singleton():
    container = ServiceContainer()

    logger = Logger()

    container.register_singleton(Logger, logger)

    assert container.resolve(Logger) is logger


def test_register_factory():
    container = ServiceContainer()

    container.register_factory(
        Logger,
        lambda: Logger(),
    )

    obj = container.resolve(Logger)

    assert isinstance(obj, Logger)


def test_factory_returns_new_instance():
    container = ServiceContainer()

    container.register_factory(
        Logger,
        lambda: Logger(),
    )

    a = container.resolve(Logger)
    b = container.resolve(Logger)

    assert a is not b


def test_singleton_returns_same_instance():
    container = ServiceContainer()

    logger = Logger()

    container.register_singleton(Logger, logger)

    assert container.resolve(Logger) is logger
    assert container.resolve(Logger) is logger


def test_duplicate_singleton():
    container = ServiceContainer()

    container.register_singleton(
        Logger,
        Logger(),
    )

    with pytest.raises(DuplicateServiceError):
        container.register_singleton(
            Logger,
            Logger(),
        )


def test_duplicate_factory():
    container = ServiceContainer()

    container.register_factory(
        Logger,
        lambda: Logger(),
    )

    with pytest.raises(DuplicateServiceError):
        container.register_factory(
            Logger,
            lambda: Logger(),
        )


def test_service_not_found():
    container = ServiceContainer()

    with pytest.raises(ServiceNotFoundError):
        container.resolve(Database)


def test_is_registered():
    container = ServiceContainer()

    assert container.is_registered(Logger) is False

    container.register_singleton(
        Logger,
        Logger(),
    )

    assert container.is_registered(Logger) is True


def test_remove():
    container = ServiceContainer()

    container.register_singleton(
        Logger,
        Logger(),
    )

    container.remove(Logger)

    assert container.is_registered(Logger) is False


def test_clear():
    container = ServiceContainer()

    container.register_singleton(
        Logger,
        Logger(),
    )

    container.register_factory(
        Database,
        lambda: Database(),
    )

    container.clear()

    assert len(container) == 0


def test_contains():
    container = ServiceContainer()

    container.register_singleton(
        Logger,
        Logger(),
    )

    assert Logger in container


def test_len():
    container = ServiceContainer()

    container.register_singleton(
        Logger,
        Logger(),
    )

    container.register_factory(
        Database,
        lambda: Database(),
    )

    assert len(container) == 2
