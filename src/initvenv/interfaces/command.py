from abc import ABC, abstractmethod

from initvenv.enums.env_types import EnvironmentType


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
