"""
Simple Dependency Injection Container.
"""

from __future__ import annotations

from typing import Any


class ServiceContainer:

    def __init__(self) -> None:
        self._services: dict[type[Any], Any] = {}

    def register(self, service: type[Any], instance: Any) -> None:
        self._services[service] = instance

    def resolve(self, service: type[Any]) -> Any:

        if service not in self._services:
            raise KeyError(f"{service.__name__} not registered.")

        return self._services[service]

    def exists(self, service: type[Any]) -> bool:
        return service in self._services

    def remove(self, service: type[Any]) -> None:
        self._services.pop(service, None)

    def clear(self) -> None:
        self._services.clear()