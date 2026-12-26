from abc import ABC, abstractmethod
from enum import StrEnum


class EnvironmentType(StrEnum):
    """Environment Manager Type."""
    UV="uv"
    HATCH="hatch"
    PIP="pip"

class CommandI(ABC):
    """CLI Command Interface."""
    is_running: bool
    environment: EnvironmentType
    options: list[str]
    name: str

    @abstractmethod
    def validate(self):
        """Check command options on each environment type."""
    @abstractmethod
    def run(self):
        """Pass name and options to particular environment."""
