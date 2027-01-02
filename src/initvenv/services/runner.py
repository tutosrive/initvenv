from argparse import ArgumentError
from dataclasses import dataclass
from dataclasses import field
import os
from pathlib import Path
from subprocess import CalledProcessError
from subprocess import CompletedProcess
from subprocess import run
from subprocess import SubprocessError
from typing import Any

from catcho import manual_catcho  # type: ignore
from chromologger import LogType  # type: ignore
from rich import print

from initvenv.enums.env_types import EnvironmentType
from initvenv.enums.messages import Messages
from initvenv.logs import logger
from initvenv.utils.os_utils import OsTypes
from initvenv.utils.os_utils import OsUtils
from initvenv.utils.utils import Utils


def catcho_handler_in_runner(e: Exception | None, *args: str, **kwargs: Any) -> Any | None:
    __log_type: LogType = LogType.SUCCESS
    if e:
        if isinstance(e, CalledProcessError):
            print(str(f"[red]{e.stderr}[/red]").replace("\n", "").replace("ERROR", "[ERROR]").replace(":", "", 1))  # type: ignore
        if isinstance(e, (SubprocessError, ValueError, OSError, CalledProcessError, ChildProcessError)):
            __log_type = LogType.ERROR
        elif isinstance(e, (ArgumentError, KeyError)):
            __log_type = LogType.WARN
        logger.log_e(e)
    Utils.say_good_bye(last_cmd=kwargs["command_name"], log_type=__log_type)


@dataclass(kw_only=True)
class RunnerService:
    """Service to run any command."""

    __command: list[str] = field(init=False)
    __options: list[str] = field(init=False)

    @manual_catcho(handler=catcho_handler_in_runner)  # type: ignore
    def run_command(self, command_name: str, command: list[str], options: list[str]) -> bool:
        """Run a command inside system shell (by default)."""
        __ok: bool = True
        self.__command = command
        self.__options = options
        __result: CompletedProcess[str] | None = self.__run()
        if not __result or __result.returncode != 0:
            __ok = False
        if __result and __result.stdout:
            print(__result.stdout)
        return __ok

    def activate_environment(self, venv_name: str, env_runner_type: EnvironmentType) -> bool:
        try:
            # __current_path: str = Path().resolve().absolute().__str__()
            __venv_path: Path = Path(venv_name)
            __abs_venv_path: str = __venv_path.resolve().absolute().parent.__str__()
            __simple_name: str = __venv_path.name
            __bin: Path = __venv_path / ("bin" if OsUtils.get_os() is not OsTypes.WINDOWS else "Scripts")
            __bin_path: str = __bin.resolve().absolute().__str__()
            __env: dict[str, str] = os.environ.copy()
            __env["VIRTUAL_ENV_PROMPT"] = venv_name
            __env["PATH"] = f"{__bin_path}{os.pathsep}{__env.get('PATH')}"
            __env["PS1"] = f"({__simple_name}) \\u@\\h:\\w\\$ "
            if __env.get("PYTHONHOME"):
                __env.pop("PYTHONHOME")
            __shell: str = __env.get("SHELL", OsUtils.get_os_shell())
            if __bin.absolute().exists():
                print(Messages.RUNNING_ACTIVATE_COMMAND_END.format(envtype=env_runner_type))
                os.chdir(__abs_venv_path)
                os.execvpe(__shell, [__shell, "--norc"], __env)
        except FileNotFoundError:
            return False
        except KeyError:
            return False
        return True

    def __run(self) -> CompletedProcess[str] | None:
        return run([*self.__command, *self.__options], check=True, text=True, capture_output=True)
