from importlib.machinery import ModuleSpec
import importlib.util as imp

from rich import print

from initvenv.enums.env_types import EnvironmentType
from initvenv.enums.messages import Messages
from initvenv.logs import logger


def get_package_manager_type() -> EnvironmentType:
    """Get the environment type installed (pip, uv, virtualenv, etc)."""
    __venv_type: EnvironmentType = EnvironmentType.PIP
    try:
        uv: ModuleSpec | None = imp.find_spec("uv")
        poetry: ModuleSpec | None = imp.find_spec("poetry")
        virtualenv: ModuleSpec | None = imp.find_spec("virtualenv")
        if uv:
            __venv_type = EnvironmentType.UV
        elif poetry:
            __venv_type = EnvironmentType.POETRY
        elif virtualenv:
            __venv_type = EnvironmentType.VIRTUALENV
    except ModuleNotFoundError:
        logger.log(Messages.WARN_EXTRA_INSTALL)
        print(Messages.BASE_ENVIRONMENT_TO_USE.replace("{pdm}", __venv_type))  # type: ignore
    return __venv_type
