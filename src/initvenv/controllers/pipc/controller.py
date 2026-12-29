from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

import typer

from initvenv.controllers import commands
from initvenv.controllers import env_runner_type
from initvenv.controllers import service
from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.interfaces.controller import ControllerI
from initvenv.logs import sout
from initvenv.utils.utils import Utils
from initvenv.utils.validators import validator

app: typer.Typer = typer.Typer(no_args_is_help=True)
validator.validate()


@dataclass(kw_only=True)
class PipController(ControllerI):
    """Pip Controller to Package Commands."""

    @staticmethod
    @app.command(name="create")
    @app.command(name="venv", hidden=True)
    @app.command(name="new", hidden=True)
    @app.command(name="c", hidden=True)
    @app.command(name=".", hidden=True)
    def create_venv(name: Annotated[str, typer.Argument()] = DefaultOptions.VENV_NAME, *, complete_workflow: Annotated[bool, typer.Option(..., "--complete", "--cw", "--c", "--a")] = True) -> bool:
        """Create the virtual environment.

        Added in v0.3.0
        """
        sout.inf(Messages.RUNNING_CREATE_COMMAND_START.format(envtype=env_runner_type))  # type: ignore
        __res: bool = service.run_command(command=commands.create_venv(), options=[name])
        if __res and complete_workflow:
            __req_file: Path = Path(DefaultOptions.REQUIREMENTS_FILE_PIP)
            Utils.save_env_name(name)
            PipController.install(__req_file)
            sout.inf(Messages.RUNNING_CREATE_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
        else:
            sout.inf(Messages.RUNNING_CREATE_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
            return False
        return True

    @staticmethod
    @app.command(name="run")
    @app.command(name="exe", hidden=True)
    @app.command(name="r", hidden=True)
    @app.command(name="e", hidden=True)
    def exe_command_with_venv(
        name: Annotated[str, typer.Argument()] = DefaultOptions.VENV_NAME,
    ) -> bool:
        """Activate virtual environment.

        Added in v0.3.0
        """
        __res: bool = service.run_command(command=commands.exe_command_with_venv(root_venv_path=name), options=[])
        if __res:
            sout.inf(Messages.RUNNING_ACTIVATE_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
        else:
            sout.inf(Messages.RUNNING_ACTIVATE_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
            return False
        return True

    @staticmethod
    @app.command(name="install")
    @app.command(name="i", hidden=True)
    def install(
        file: Annotated[
            Path,
            typer.Option(DefaultOptions.REQUIREMENTS_FILE_PIP, "--i", "--r", "--f", "--file", exists=True),
        ],
    ) -> bool:
        """Install virtual environment dependencies.

        Added in v0.3.0
        """
        __res: bool = service.run_command(command=commands.install_dependencies(), options=["-r", file.name])
        if __res:
            sout.suc_bg(Messages.RUNNING_INSTALL_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
            sout.inf(Messages.RUNNING_INSTALL_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
        else:
            sout.inf(Messages.RUNNING_INSTALL_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
            return False
        return True

    @staticmethod
    @app.command(name="sync", hidden=True)
    def sync_dependencies() -> bool:
        """Sync dependencies after requirements file change.

        Feature in v0.3.5
        """
        return True

    @staticmethod
    @app.command(name="list", hidden=True)
    @app.command(name="ls", hidden=True)
    def list_dependencies() -> bool:
        """List dependencies from virtual environment.

        Feature in v0.3.10
        """
        return True

    @staticmethod
    @app.command(name="freeze", hidden=True)
    @app.command(name="export", hidden=True)
    def freeze_dependencies() -> bool:
        """Save dependencies from virtual environment to a requirements file.

        Feature in v0.4.0
        """
        return True

    @staticmethod
    @app.command(name="check", hidden=True)
    @app.command(name="audit", hidden=True)
    @app.command(name="doctor", hidden=True)
    def check_dependencies() -> bool:
        """Validate dependencies compatibility from virtual environment.

        Feature in v0.4.5
        """
        return True

    @staticmethod
    @app.command(name="pypi", hidden=True)
    @app.command(name="init", hidden=True)
    @app.command(name="start", hidden=True)
    def init_pypi_project() -> bool:
        """Initialize a PYPI project.

        Feature in v0.5.0
        """
        return True

    @staticmethod
    @app.command(name="validate-name", hidden=True)
    @app.command(name="val", hidden=True)
    def check_pypi_available() -> bool:
        """Check if package name is available in PyPi.

        Feature
        """
        return True
