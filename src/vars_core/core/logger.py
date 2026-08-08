"""
VARS Enterprise Logger.

Toda saída da aplicação deve passar por esta classe.
"""

from __future__ import annotations

from enum import Enum
from typing import Final

from rich.console import Console


class LogLevel(str, Enum):
    """Níveis de log suportados."""

    INFO = "INFO"
    SUCCESS = "SUCCESS"
    WARNING = "WARNING"
    ERROR = "ERROR"
    DEBUG = "DEBUG"


class Logger:
    """Logger central da aplicação."""

    _STYLE: Final[dict[LogLevel, str]] = {
        LogLevel.INFO: "cyan",
        LogLevel.SUCCESS: "green",
        LogLevel.WARNING: "yellow",
        LogLevel.ERROR: "bold red",
        LogLevel.DEBUG: "magenta",
    }

    def __init__(self) -> None:
        self._console = Console()

    def _log(self, level: LogLevel, component: str, message: str) -> None:
        style = self._STYLE[level]
        self._console.print(
            f"[{style}]{level.value:<8}[/] "
            f"[bold]{component:<12}[/] "
            f"{message}"
        )

    def info(self, component: str, message: str) -> None:
        self._log(LogLevel.INFO, component, message)

    def success(self, component: str, message: str) -> None:
        self._log(LogLevel.SUCCESS, component, message)

    def warning(self, component: str, message: str) -> None:
        self._log(LogLevel.WARNING, component, message)

    def error(self, component: str, message: str) -> None:
        self._log(LogLevel.ERROR, component, message)

    def debug(self, component: str, message: str) -> None:
        self._log(LogLevel.DEBUG, component, message)