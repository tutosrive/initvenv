from dataclasses import dataclass

from initvenv.enums.os_types import OsTypes
from initvenv.interfaces.command import CommandI


@dataclass(kw_only=True)
class PipCommands(CommandI):
    """Pip commands."""
    @classmethod
    def sync_dependencies(cls, root_venv_path: str) -> list[str]: pass

    @classmethod
    def create_venv(cls): return ["python3", "-m", "venv"]

    @classmethod
    def exe_command_with_venv(cls, root_venv_path: str) -> list[str]: return [f"{root_venv_path}/bin/python"] if cls.type_os!=OsTypes.WINDOWS else [f"{root_venv_path}/scripts/python.exe"]

    @classmethod
    def install_dependencies(cls, root_venv_path: str):return [f"{root_venv_path}/bin/pip", "install"]

# class UVCommands(CommandI):
#     """UV commands."""
#     @classmethod
#     def exe_command_with_venv(cls) -> list[str]: pass
#
#     @classmethod
#     def create_venv(cls): return ["uv", "venv"]
#
#     @classmethod
#     def install_dependencies(cls):return ["uv", "add"]
#
#     @classmethod
#     def sync_dependencies(cls): return ["uv", "sync"]
