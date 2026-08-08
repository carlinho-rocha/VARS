"""
VARS Service Container

Responsável por registrar e fornecer serviços para a aplicação.
"""

from typing import Any


class ServiceContainer:
    """Container simples para registro e resolução de serviços."""

    def __init__(self) -> None:
        self._services: dict[str, Any] = {}

    def register(self, name: str, instance: Any) -> None:
        """
        Registra uma instância no container.
        """
        self._services[name] = instance

    def resolve(self, name: str) -> Any:
        """
        Obtém uma instância registrada.
        """
        if name not in self._services:
            raise KeyError(f"Service '{name}' is not registered.")

        return self._services[name]

    def exists(self, name: str) -> bool:
        """
        Verifica se um serviço existe.
        """
        return name in self._services

    def remove(self, name: str) -> None:
        """
        Remove um serviço.
        """
        if name in self._services:
            del self._services[name]

    def clear(self) -> None:
        """
        Remove todos os serviços.
        """
        self._services.clear()