from dataclasses import dataclass

from initvenv.interfaces.command import CommandI


@dataclass(kw_only=True)
class PipCommands(CommandI):
    """Pip commands."""
    @classmethod
    def create_venv(cls): return "python3 -m venv"

    @classmethod
    def install_dependencies(cls):return "pip install"

    @classmethod
    def sync_dependencies(cls): return "pip install"

class UVCommands(CommandI):
    """UV commands."""
    @classmethod
    def create_venv(cls): return "uv venv"

    @classmethod
    def install_dependencies(cls):return "uv add"

    @classmethod
    def sync_dependencies(cls): return "uv sync"
