from argparse import ArgumentError
from dataclasses import dataclass
from dataclasses import field
from subprocess import CalledProcessError
from subprocess import CompletedProcess
from subprocess import run
from subprocess import SubprocessError
from typing import Any

from catcho import manual_catcho  # type: ignore
from chromologger import LogType  # type: ignore

from initvenv.enums.messages import Messages
from initvenv.logs import logger
from initvenv.logs import sout
from initvenv.utils.utils import Utils


def catcho_handler_in_runner(e: Exception | None, *args: str, **kwargs: Any) -> Any | None:
    __complete_cmd: str = f"{Utils.join_list_str(kwargs['command'])} {Utils.join_list_str(kwargs['options'])}"
    __log_type: LogType = LogType.SUCCESS
    if e:
        __msg: str = Messages.ERROR_COMMAND_EXE_GENERIC.format(cmd=__complete_cmd)
        if isinstance(e, (SubprocessError, ValueError, OSError, CalledProcessError, ChildProcessError)):
            __log_type = LogType.ERROR
        elif isinstance(e, (ArgumentError, KeyError)):
            __log_type = LogType.WARN
        sout.err_bg(__msg)  # type: ignore
        logger.log_e(e)
    Utils.say_good_bye(last_cmd=__complete_cmd, log_type=__log_type)


@dataclass(kw_only=True)
class RunnerService:
    """Service to run any command."""

    __command: list[str] = field(init=False)
    # __options_joined: str = field(init=False)
    __options: list[str] = field(init=False)
    __complete_command: str = field(init=False)

    @manual_catcho(handler=catcho_handler_in_runner)  # type: ignore
    def run_command(self, command: list[str], options: list[str]) -> bool:
        """Run a command inside system shell (by default)."""
        __ok: bool = True
        self.__command = command
        self.__options = options
        self.__complete_command = f"{' '.join(self.__command)} {' '.join(self.__options)}"
        sout.warn([*self.__command, *self.__options])
        __result: CompletedProcess[str] | None = self.__run()
        sout.inf_bg(__result)
        sout.inf_bg(not __result)
        sout.inf_bg(__result.returncode)
        if not __result or __result.returncode != 0:
            __ok = False
        return __ok

    def __run(self) -> CompletedProcess[str] | None:
        return run([*self.__command, *self.__options], check=True, text=True, capture_output=True)
