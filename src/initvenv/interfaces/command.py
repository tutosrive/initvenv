from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from initvenv.enums.os_types import OsTypes
from initvenv.utils.os_utils import OsUtils


@dataclass(kw_only=True)
class CommandI(ABC):
    """Interface for commands."""

    type_os: OsTypes = field(default_factory=OsUtils.get_os)

    @classmethod
    @abstractmethod
    def exe_command_with_venv(cls, root_venv_path: str) -> list[str]:
        raise NotImplementedError()

    @classmethod
    @abstractmethod
    def create_venv(cls) -> list[str]:
        raise NotImplementedError()

    @classmethod
    @abstractmethod
    def install_dependencies(cls, root_venv_path: str) -> list[str]:
        raise NotImplementedError()

    @classmethod
    @abstractmethod
    def sync_dependencies(cls, root_venv_path: str) -> list[str]:
        raise NotImplementedError()
