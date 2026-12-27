from abc import ABC, abstractclassmethod
from dataclasses import dataclass, field

from initvenv.enums.os_types import OsTypes
from initvenv.utils.os_utils import OsUtils


@dataclass(kw_only=True)
class CommandI(ABC):
    """Interface for commands."""
    type_os: OsTypes = field(default_factory=OsUtils.get_os)
    @property
    def activate_venv(self) -> str: return "source" if self.type_os is not OsTypes.WINDOWS else ""
    @abstractclassmethod
    def create_venv(cls) -> str: pass
    @abstractclassmethod
    def install_dependencies(cls) -> str: pass
    @abstractclassmethod
    def sync_dependencies(cls) -> str: pass
