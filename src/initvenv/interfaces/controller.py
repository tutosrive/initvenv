from abc import ABC
from abc import abstractmethod
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

import typer

app: typer.Typer = typer.Typer(no_args_is_help=True)


class CommandType(StrEnum):
    """The command type enum."""

    PIP = "pip"
    PYTHON = "python"


@dataclass(kw_only=True)
class ControllerI(ABC):
    """Interface for controller enviornment manager."""

    @staticmethod
    @abstractmethod
    def create_venv(name: str, *, complete_workflow: bool) -> bool:
        """Create the virtual environment.

        Added in v0.3.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def __exe_command_with_venv(*, cmd: list[str], cmd_type: CommandType, options: list[Any], general: bool) -> bool:
        """Activate virtual environment.

        Added in v0.3.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def install(file: Path, *, complete_workflow: bool) -> bool:
        """Install virtual environment dependencies.

        Added in v0.3.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def activate(path: Path | None) -> bool:
        """Activate the virtual environment.

        Added in v0.3.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def sync_dependencies() -> bool:
        """Sync dependencies after requirements file change.

        Feature in v0.3.5
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def list_dependencies() -> bool:
        """List dependencies from virtual environment.

        Feature in v0.3.10
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def freeze_dependencies() -> bool:
        """Save dependencies from virtual environment to a requirements file.

        Feature in v0.4.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def check_dependencies() -> bool:
        """Validate dependencies compatibility from virtual environment.

        Feature in v0.4.5
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def init_pypi_project() -> bool:
        """Initialize a PYPI project.

        Feature in v0.5.0
        """
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def check_pypi_available() -> bool:
        """Check if package name is available in PyPi.

        Feature
        """
        raise NotImplementedError
