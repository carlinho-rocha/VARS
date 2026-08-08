from vars_core.core import Logger
from vars_core.core import ServiceContainer


def test_register_and_resolve():

    container = ServiceContainer()

    logger = Logger()

    container.register(Logger, logger)

    assert container.exists(Logger)

    assert container.resolve(Logger) is logger


def test_remove():

    container = ServiceContainer()

    logger = Logger()

    container.register(Logger, logger)

    container.remove(Logger)

    assert not container.exists(Logger)


def test_clear():

    container = ServiceContainer()

    container.register(Logger, Logger())

    container.clear()

    assert not container.exists(Logger)