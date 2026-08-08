"""
Main Application Object
"""

from dataclasses import dataclass

from .version import APP_NAME
from .version import VERSION


@dataclass(slots=True)
class Application:

    name: str = APP_NAME

    version: str = VERSION

    def startup(self):

        print()

        print(self.name)

        print(f"Version {self.version}")

        print()

        print("Application initialized.")

        print()