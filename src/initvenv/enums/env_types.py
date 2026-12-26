from enum import StrEnum


class EnvironmentType(StrEnum):
    """Environment Manager Type."""
    UV="uv"
    HATCH="hatch"
    PIP="pip"
    POETRY="poetry"
    VIRTUALENV="virtualenv"
