from enum import StrEnum


class DefaultOptions(StrEnum):
    """All default options for commands."""
    VENV_NAME=".venv"
    VENV_ACTIVATE_PATH="./{name}/bin/activate"
    REQUIREMENTS_FILE_PIP="requirements.txt"
