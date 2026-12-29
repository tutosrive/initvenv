from enum import StrEnum


class DefaultOptions(StrEnum):
    """All default options for commands."""

    VENV_NAME = ".venv"
    VENV_PYTHON_PATH_POSIX = "bin/python"
    VENV_PYTHON_PATH_WINDOWS = "Scripts/python.exe"
    VENV_PIP_PATH_POSIX = "bin/pip"
    VENV_PIP_PATH_WINDOWS = "Scripts/pip.exe"
    REQUIREMENTS_FILE_PIP = "./requirements.txt"
