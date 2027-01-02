from dataclasses import dataclass
from pathlib import Path
from typing import Annotated
from typing import Any

from rich import print
import typer

from initvenv.controllers import commands
from initvenv.controllers import env_runner_type
from initvenv.controllers import service
from initvenv.enums.commands_names import CommandName
from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.interfaces.controller import CommandType
from initvenv.interfaces.controller import ControllerI
from initvenv.utils.os_utils import OsTypes
from initvenv.utils.os_utils import OsUtils
from initvenv.utils.utils import Utils
from initvenv.utils.validator import validator

app: typer.Typer = typer.Typer(no_args_is_help=True, pretty_exceptions_enable=True, rich_markup_mode="rich")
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
    def create_venv(name: Annotated[str, typer.Argument()] = DefaultOptions.RELATIVE_VENV_NAME, *, complete_workflow: Annotated[bool, typer.Option(..., "--complete-workflow/--no-complete-workflow", "--cw/--no-cw")] = True) -> bool:
        """Create the virtual environment.

        Added in v0.3.0
        """
        # TODO: Exit with code=0 when a virtual environment with the same name exists
        print(Messages.RUNNING_CREATE_COMMAND_START.format(envtype=env_runner_type))  # type: ignore
        __ok: bool = False
        __res: bool = PipController.__exe_command_with_venv(cmd_name=CommandName.PIP_CREATE_VENV, cmd=commands.create_venv(), cmd_type=CommandType.PYTHON, options=[name], general=True)
        if __res:
            Utils.save_venv_config(name=name)
            __venv_path: Path = Path(Utils.get_venv_name())
            # TODO: This is a provisional logic, to better
            if not complete_workflow:
                if OsUtils.get_os() is not OsTypes.WINDOWS:
                    print(Messages.RUNNING_CREATE_COMMAND_END_POSIX.format(envtype=env_runner_type, name=__venv_path.name))  # type: ignore
                else:
                    print(Messages.RUNNING_CREATE_COMMAND_END_WINDOWS.format(envtype=env_runner_type, name=__venv_path.name))  # type: ignore
                return True
            __req_file: Path = Path(__name__) / __venv_path.parent / DefaultOptions.RELATIVE_REQUIREMENTS_FILE_PIP
            __install_res: bool = PipController.install(__req_file.resolve().absolute())
            if __install_res:
                if OsUtils.get_os() is not OsTypes.WINDOWS:
                    print(Messages.RUNNING_CREATE_COMMAND_END_POSIX.format(envtype=env_runner_type, name=__venv_path.name))  # type: ignore
                else:
                    print(Messages.RUNNING_CREATE_COMMAND_END_WINDOWS.format(envtype=env_runner_type, name=__venv_path.name))  # type: ignore
                __ok = True
            else:
                print(Messages.RUNNING_CREATE_COMMAND_END_MIDDLE_ERROR.format(envtype=env_runner_type))  # type: ignore
        else:
            print(Messages.RUNNING_CREATE_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
        PipController.activate()
        return __ok

    @staticmethod
    @app.command(name="activate")
    @app.command(name="act", hidden=True)
    def activate(path: Annotated[Path | None, typer.Argument(exists=True)] = None) -> bool:
        print(Messages.RUNNING_ACTIVATE_COMMAND_START.format(envtype=env_runner_type))  # type: ignore
        if path:
            Utils.save_venv_config(name=path.name, path=path.resolve().absolute().parent.__str__())
        service.activate_environment(Utils.get_venv_name(discovery=False), env_runner_type)
        # TODO: Catch an execution result before change the SHELL
        # if __res:
        #     print(Messages.RUNNING_ACTIVATE_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
        #     return True
        # print(Messages.RUNNING_ACTIVATE_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
        return True

    @staticmethod
    @app.command(name="install")
    @app.command(name="add", hidden=True)
    @app.command(name="i", hidden=True)
    def install(file: Annotated[Path, typer.Argument(exists=True)] = Path(DefaultOptions.RELATIVE_REQUIREMENTS_FILE_PIP), *, complete_workflow: Annotated[bool, typer.Option(..., "--complete-workflow/--no-complete-workflow", "--cw/--no-cw")] = False) -> bool:
        """Install virtual environment dependencies.

        Added in v0.3.0
        """
        print(Messages.RUNNING_INSTALL_COMMAND_START.format(envtype=env_runner_type))  # type: ignore
        __res: bool = PipController.__exe_command_with_venv(cmd_name=CommandName.PIP_INSTALL, cmd=commands.install_dependencies(), options=["-r", file.__str__()])
        if __res:
            print(Messages.RUNNING_INSTALL_COMMAND_END.format(envtype=env_runner_type))  # type: ignore
            if complete_workflow:
                PipController.activate()
            return True
        print(Messages.RUNNING_INSTALL_COMMAND_END_ERROR.format(envtype=env_runner_type))  # type: ignore
        return False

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
        """Check if package value is available in PyPi.

        Feature
        """
        return True

    @staticmethod
    def __exe_command_with_venv(*, cmd_name: str, cmd: list[str], cmd_type: CommandType = CommandType.PIP, options: list[Any], general: bool = False) -> bool:
        """Run a command with the environment.

        Added in v0.3.0
        """
        __executable_path: str | None = OsUtils.get_os_pipx() if general else validator.pip_executable
        if cmd_type is CommandType.PYTHON:
            __executable_path = OsUtils.get_os_python() if general else validator.python_executable
        if __executable_path:
            return service.run_command(command_name=cmd_name, command=[__executable_path, *cmd], options=options)
        return False
