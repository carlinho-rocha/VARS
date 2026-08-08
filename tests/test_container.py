from vars_core.core import ServiceContainer


def test_register_and_resolve():

    container = ServiceContainer()

    obj = object()

    container.register("logger", obj)

    assert container.exists("logger")

    assert container.resolve("logger") is obj


def test_remove():

    container = ServiceContainer()

    obj = object()

    container.register("service", obj)

    container.remove("service")

    assert not container.exists("service")


def test_clear():

    container = ServiceContainer()

    container.register("a", object())

    container.register("b", object())

    container.clear()

    assert not container.exists("a")

    assert not container.exists("b")