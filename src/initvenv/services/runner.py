from dataclasses import dataclass

from initvenv.enums.os_types import OsShell
from initvenv.logs import sout


@dataclass(kw_only=True)
class RunnerService:
    """Service to run any command."""
    shell:OsShell

    def run_command(self, command: str, options: list[str]) -> bool:
        """Run a command inside system shell (by default)."""
        sout.suc(f'[start] Running  Command {command=} with {options=} with {self.shell}')
        __opts:str = ' '.join(options)
        sout.suc(f'[midle] {self.shell} {command} {__opts}')
        sout.suc(f'[ end ] Running  Command {command=} with {options=} with {self.shell=}')
        return True
