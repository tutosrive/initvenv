import importlib.util as imp

from initvenv.enums.env_types import EnvironmentType
from initvenv.enums.messages import Messages
from initvenv.logs import logger, sout


def get_package_manager_type() -> EnvironmentType:
    """Get the environment type installed (pip, uv, virtualenv, etc)."""
    __venv_type: EnvironmentType = EnvironmentType.PIP
    try:
        uv = imp.find_spec("uv")
        poetry = imp.find_spec("poetry")
        virtualenv = imp.find_spec("virtualenv")
        if uv:
            __venv_type = EnvironmentType.UV
        elif poetry:
            __venv_type = EnvironmentType.POETRY
        elif virtualenv:
            __venv_type = EnvironmentType.VIRTUALENV
    except ModuleNotFoundError:
        logger.log(Messages.WARN_EXTRA_INSTALL)
        sout.inf(Messages.BASE_ENVIRONMENT_TO_USE.replace("{pdm}", __venv_type))
    return __venv_type
