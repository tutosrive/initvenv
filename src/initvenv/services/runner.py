from argparse import ArgumentError
from dataclasses import dataclass, field
from subprocess import CalledProcessError, CompletedProcess, run, SubprocessError
from typing import Any

from catcho import manual_catcho
from chromologger import LogType

from initvenv.enums.messages import Messages
from initvenv.enums.os_types import OsShell
from initvenv.logs import logger, sout
from initvenv.utils.utils import Utils


def catcho_handler_in_runner(e: Exception | None, *args, **kwargs) -> Any | None:
    __complete_cmd: str = f"{Utils.join_list_str(kwargs['command'])} {Utils.join_list_str(kwargs['options'])}"
    __log_type: LogType = LogType.SUCCESS
    if e:
        __msg: str = Messages.ERROR_COMMAND_EXE_GENERIC.format(cmd=__complete_cmd)
        if isinstance(e, (SubprocessError, ValueError, OSError, CalledProcessError, ChildProcessError)):
            __log_type = LogType.ERROR
        elif isinstance(e, (ArgumentError, KeyError)):
            __log_type = LogType.WARN
        sout.err_bg(__msg)
        logger.log_e(e)
    Utils.say_good_bye(last_cmd=__complete_cmd, log_type=__log_type)

@dataclass(kw_only=True)
class RunnerService:
    """Service to run any command."""
    shell:OsShell
    __command: list[str] = field(init=False)
    # __options_joined: str = field(init=False)
    __options: list[str] = field(init=False)
    __complete_command: str = field(init=False)

    @manual_catcho(handler=catcho_handler_in_runner)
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
        return run([*self.__command, *self.__options], check=True, text=True, capture_output=True, shell=True)
