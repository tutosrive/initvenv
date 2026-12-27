from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

import typer

from initvenv.controllers import commands, service
from initvenv.enums.default_options import DefaultOptions

app: typer.Typer = typer.Typer(no_args_is_help=True)

@dataclass(kw_only=True)
class Controller:
    """Control Package Commands."""

    @staticmethod
    @app.command(name="create")
    @app.command(name="venv", hidden=True)
    @app.command(name="new", hidden=True)
    @app.command(name="c", hidden=True)
    @app.command(name=".", hidden=True)
    def create_venv(
        name: Annotated[str, typer.Argument()] = DefaultOptions.VENV_NAME
    ):
        """Create the virtual environment.

        Added in v0.3.0
        """
        __res: bool = service.run_command(command=commands.create_venv(), options=[name])
        if __res:
            Controller.activate_venv(name=name)

    @staticmethod
    @app.command(name="activate")
    @app.command(name="enable", hidden=True)
    @app.command(name="on", hidden=True)
    @app.command(name="a", hidden=True)
    def activate_venv(name: Annotated[str, typer.Argument()] = DefaultOptions.VENV_NAME):
        """Activate virtual environment.

        Added in v0.3.0
        """
        __activate_path: str = DefaultOptions.VENV_ACTIVATE_PATH.format(name=name)
        __res: bool = service.run_command(command=commands.activate_venv, options=[__activate_path])
        if __res:
            __req_file: Path= Path(DefaultOptions.REQUIREMENTS_FILE_PIP)
            Controller.install(__req_file)

    @staticmethod
    @app.command(name="install")
    @app.command(name="i", hidden=True)
    def install(file: Annotated[Path, typer.Option(DefaultOptions.REQUIREMENTS_FILE_PIP, "--i", "--r", "--f", "--file", exists=True)]):
        """Install virtual environment dependencies.

        Added in v0.3.0
        """
        __res: bool = service.run_command(command=commands.install_dependencies(), options=["-r", file.name])

    @staticmethod
    @app.command(name="sync", hidden=True)
    def sync_dependencies():
        """Sync dependencies after requirements file change.

        Feature in v0.3.5
        """

    @staticmethod
    @app.command(name="list", hidden=True)
    @app.command(name="ls", hidden=True)
    def list_dependencies():
        """List dependencies from virtual environment.

        Feature in v0.3.10
        """

    @staticmethod
    @app.command(name="freeze", hidden=True)
    @app.command(name="export", hidden=True)
    def freeze_dependencies():
        """Save dependencies from virtual environment to a requirements file.

        Feature in v0.4.0
        """

    @staticmethod
    @app.command(name="check", hidden=True)
    @app.command(name="audit", hidden=True)
    @app.command(name="doctor", hidden=True)
    def check_dependencies():
        """Validate dependencies compatibility from virtual environment.

        Feature in v0.4.5
        """

    @staticmethod
    @app.command(name="pypi", hidden=True)
    @app.command(name="init", hidden=True)
    @app.command(name="start", hidden=True)
    def init_pypi_project():
        """Initialize a PYPI project.

        Feature in v0.5.0
        """

    @staticmethod
    @app.command(name="validate-name", hidden=True)
    @app.command(name="val", hidden=True)
    def check_pypi_available():
        """Check if package name is available in PyPi.

        Feature
        """
