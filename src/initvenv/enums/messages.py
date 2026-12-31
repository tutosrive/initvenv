from enum import StrEnum


class Messages(StrEnum):
    """Package messages."""

    BASE_ENVIRONMENT_USE = "[blue][DEBUG] You has been the base package, so, PIP will be used to process commands in this CLI[/blue]"
    BASE_ENVIRONMENT_TO_USE = "[blue][DEBUG] {pdm} will be used as a package and dependency manager[/blue]"
    WARN_EXTRA_INSTALL = "[yellow][DEBUG] If you want use a Environment different of PIP, you can install the package extras (uv, poetry, e.t.c.)[/yellow]"
    ERROR_UNVAILABLE_PACKAGE_MANAGER = "[yellow][DEBUG] This package only support PIP in its version '0.3.0'[/yellow]"
    ERROR_UNSUPPORTED_OS = "[yellow][DEBUG] Your Operative System IS NOT compatible with 'initvenv', make sure of use any of 'Linux', 'Windows' or 'MacOS' (Darwin)[/yellow]"
    ERROR_MISSING_SOMETHING_GENERIC = "[red][DEBUG] There are some necessary things missing.[/red]"
    ERROR_MISSING_INTERNAL_CONFIG = "[red][DEBUG] Missing internal config file.[/red]"
    ERROR_MISSING_VENV = "[yellow][DEBUG] There aren't a virtual environment.[/yellow]"
    ERROR_MISSING_PYTHON_EXECUTABLE = "[yellow][DEBUG] Missing PYTHON executable into the current path.[/yellow]"
    ERROR_MISSING_PIP_EXECUTABLE = "[yellow][DEBUG] Missing PIP executable into the current path.[/yellow]"
    ERROR_MISSING_PIP_REQUIREMENTS = "[yellow][DEBUG] Missing requirements file into the current path.[/yellow]"
    ERROR_EXECUTING_COMMAND = "[red][DEBUG] Error when tries execute the command: [bold yellow]{cmd}[/bold yellow]. Try again![/red]"
    RUNNING_CREATE_COMMAND_START = "[blue][DEBUG] Initializing the Virtual Environment with {envtype}[/blue]"
    RUNNING_CREATE_COMMAND_END_POSIX = '[green][DEBUG] The Virtual Environment initialization ends successfully. By "{envtype}"[/green]'
    RUNNING_CREATE_COMMAND_END_WINDOWS = '[green][DEBUG] The Virtual Environment initialization ends successfully. By "{envtype}"[/green]'
    RUNNING_CREATE_COMMAND_END_ERROR = '[red][DEBUG] The Virtual Environment initialization ends with errors. By "{envtype}"[/red]'
    RUNNING_CREATE_COMMAND_END_MIDDLE_ERROR = '[red][DEBUG] The initialization of the virtual environment ended, the virtual environment was created but there were errors when installing the dependencies. By "{envtype}"[/red]'
    RUNNING_ACTIVATE_COMMAND_START = '[blue][DEBUG] Activating the Virtual Environment. By "{envtype}"[/blue]'
    RUNNING_ACTIVATE_COMMAND_END = '[green][DEBUG] The Virtual Environment activation ends successfully. By "{envtype}".\n\nType [bold underline yellow]exit[/bold underline yellow] to deactivate the virtual environment[/green]'
    RUNNING_ACTIVATE_COMMAND_END_ERROR = '[DEBUG] The Virtual Environment activation ends with errors. By "{envtype}"'
    RUNNING_INSTALL_COMMAND_START = '[blue][DEBUG] Installing dependencies of Virtual Environment. By "{envtype}"[/blue]'
    RUNNING_INSTALL_COMMAND_END = '[green][DEBUG] Installation of dependencies ends successfully. By "{envtype}"[/green]'
    RUNNING_INSTALL_COMMAND_END_ERROR = '[red][DEBUG] Installation of dependencies ends with errors. Check your [underline]requirements.txt[/underline] file. By "{envtype}"[/red]'
