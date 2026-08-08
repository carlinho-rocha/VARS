from vars_core.core.application import Application
from vars_core.core.logger import Logger


def test_application_startup():

    app = Application()

    app.startup()

    assert app.container.exists(Logger)