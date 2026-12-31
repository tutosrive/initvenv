from enum import StrEnum


class CommandName(StrEnum):
    """Descriptive name of package commands."""

    PIP_INSTALL = "initvenv install"
    PIP_CREATE_VENV = "initvenv create"
