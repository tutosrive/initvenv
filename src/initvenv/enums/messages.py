from enum import StrEnum


class Messages(StrEnum):
    """Package messages."""

    BASE_ENVIRONMENT_USE = "[DEBUG] You has been the base package, so, PIP will be used to process commands in this CLI"
    BASE_ENVIRONMENT_TO_USE = "[DEBUG] {pdm} will be used as a package and dependency manager"
    WARN_EXTRA_INSTALL = "[DEBUG] If you want use a Environment different of PIP, you can install the package extras (uv, poetry, e.t.c.)"
    ERROR_UNVAILABLE_PACKAGE_MANAGER = "[DEBUG] This package only support PIP in its version '0.3.0'"
    ERROR_UNSUPPORTED_OS = "[DEBUG] Your Operative System IS NOT compatible with 'initvenv', make sure of use any of 'Linux', 'Windows' or 'MacOS' (Darwin)"
    ERROR_COMMAND_EXE_GENERIC = "[DEBUG] Failed to execute the command: ({cmd}). Try again!"
    ERROR_MISSING_SOMETHING_GENERIC = "[DEBUG] There are some necessary things missing."
    ERROR_MISSING_INTERNAL_CONFIG = "[DEBUG] Missing internal config file."
    ERROR_MISSING_VENV = "[DEBUG] There aren't a virtual environment."
    ERROR_MISSING_PYTHON_EXECUTABLE = "[DEBUG] Missing PYTHON executable into the current path."
    ERROR_MISSING_PIP_EXECUTABLE = "[DEBUG] Missing PIP executable into the current path."
    ERROR_MISSING_PIP_REQUIREMENTS = "[DEBUG] Missing requirements file into the current path."
    GOODBYE = "[DEBUG] [{logtype}] Execution finished when tries execute the command: {cmd}"
    RUNNING_CREATE_COMMAND_START = "[DEBUG] Initializing the Virtual Environment with {envtype}"
    RUNNING_CREATE_COMMAND_END_POSIX = '[ DEBUG] The Virtual Environment initialization ends successfully. By "{envtype}"\n\nType: "source {name}/bin/activate" to activate.'
    RUNNING_CREATE_COMMAND_END_WINDOWS = '[ DEBUG] The Virtual Environment initialization ends successfully. By "{envtype}"\n\nType: "source {name}/Scripts/activate" to activate.'
    RUNNING_CREATE_COMMAND_END_ERROR = '[DEBUG] The Virtual Environment initialization ends with errors. By "{envtype}"'
    RUNNING_CREATE_COMMAND_END_MIDDLE_ERROR = '[DEBUG] The initialization of the virtual environment ended, the virtual environment was created but there were errors when installing the dependencies. By "{envtype}"'
    RUNNING_ACTIVATE_COMMAND_START = '[DEBUG] Activating the Virtual Environment. By "{envtype}"'
    RUNNING_ACTIVATE_COMMAND_END = '[DEBUG] The Virtual Environment activation ends successfully. By "{envtype}"'
    RUNNING_ACTIVATE_COMMAND_END_ERROR = '[DEBUG] The Virtual Environment activation ends with errors. By "{envtype}"'
    RUNNING_INSTALL_COMMAND_START = '[DEBUG] Installing dependencies of Virtual Environment. By "{envtype}"'
    RUNNING_INSTALL_COMMAND_END = '[DEBUG] Installation of dependencies ends successfully. By "{envtype}"'
    RUNNING_INSTALL_COMMAND_END_ERROR = '[DEBUG] Installation of dependencies ends with errors. By "{envtype}"'
