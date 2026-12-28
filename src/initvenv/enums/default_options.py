from enum import StrEnum


class DefaultOptions(StrEnum):
    """All default options for commands."""
    VENV_NAME=".venv"
    VENV_PYTHON_PATH_POSIX="{name}/bin/python"
    VENV_PYTHON_PATH_WINDOWS="{name}/scripts/python.exe"
    REQUIREMENTS_FILE_PIP="{name}/requirements.txt"
