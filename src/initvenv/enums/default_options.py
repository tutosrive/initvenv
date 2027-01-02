from enum import StrEnum


class DefaultOptions(StrEnum):
    """All default options for commands."""

    INTERNAL_CONFIG_FILE_NAME = "pip.json"
    RELATIVE_VENV_NAME = ".venv"
    MATCH_VENV_BIN = "*/*/bin"
    MATCH_VENV_PYTHON_PATH_POSIX = "*/bin/python"
    MATCH_VENV_PYTHON_PATH_WINDOWS = "*/Scripts/python.exe"
    MATCH_VENV_PIP_PATH_POSIX = "*/bin/pip"
    MATCH_VENV_PIP_PATH_WINDOWS = "*/Scripts/pip.exe"
    GENERAL_VENV_PYTHON_NAME_POSIX = "python3"
    GENERAL_VENV_PYTHON_NAME_WINDOWS = "python"
    RELATIVE_REQUIREMENTS_FILE_PIP = "requirements.txt"
