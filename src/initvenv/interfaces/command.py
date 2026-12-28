from abc import ABC, abstractclassmethod
from dataclasses import dataclass, field

from initvenv.enums.os_types import OsTypes
from initvenv.utils.os_utils import OsUtils


@dataclass(kw_only=True)
class CommandI(ABC):
    """Interface for commands."""
    type_os: OsTypes = field(default_factory=OsUtils.get_os)
    @abstractclassmethod
    def exe_command_with_venv(cls, root_venv_path: str) -> list[str]: pass
    @abstractclassmethod
    def create_venv(cls) -> list[str]: pass
    @abstractclassmethod
    def install_dependencies(cls, root_venv_path: str) -> list[str]: pass
    @abstractclassmethod
    def sync_dependencies(cls, root_venv_path: str) -> list[str]: pass
