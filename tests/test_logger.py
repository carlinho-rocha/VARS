from vars_core.core import Logger


def test_logger_creation():

    logger = Logger()

    assert logger is not None


def test_logger_methods():

    logger = Logger()

    logger.info("TEST", "info")

    logger.success("TEST", "success")

    logger.warning("TEST", "warning")

    logger.error("TEST", "error")

    logger.debug("TEST", "debug")

    assert True