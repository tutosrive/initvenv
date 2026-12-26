from dataclasses import dataclass


@dataclass(kw_only=True)
class RunnerService:
    """Service to run any command."""
