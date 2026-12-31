from dataclasses import dataclass

from initvenv.interfaces.command import CommandI


@dataclass(kw_only=True)
class PipCommands(CommandI):
    """Pip commands."""

    @classmethod
    def sync_dependencies(cls, root_venv_path: str) -> list[str]:
        return []

    @classmethod
    def create_venv(cls) -> list[str]:
        return ["-m", "venv"]

    @classmethod
    def install_dependencies(cls) -> list[str]:
        return ["install"]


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
