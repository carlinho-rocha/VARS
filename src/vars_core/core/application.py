"""
Main Application object.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .container import ServiceContainer
from .logger import Logger


@dataclass(slots=True)
class Application:
    """Main application."""

    container: ServiceContainer = field(default_factory=ServiceContainer)

    def startup(self) -> None:
        """Initialize the application."""

        logger = Logger()

        self.container.register(Logger, logger)

        logger.info("SYSTEM", "Starting VARS")

        logger.info("CONTAINER", "Service Container initialized")

        logger.success("SYSTEM", "Application initialized")

    @property
    def logger(self) -> Logger:
        return self.container.resolve(Logger)