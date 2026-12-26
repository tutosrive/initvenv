import importlib.util as imp

from initvenv.enums.env_types import EnvironmentType


def get_extra_environment_type():
    """Get the environment type installed (pip, uv, virtualenv, etc)."""
    venv_type: EnvironmentType = EnvironmentType.PIP
    try:
        uv = imp.find_spec("uv")
        poetry = imp.find_spec("poetry")
        virtualenv = imp.find_spec("virtualenv")
        if uv:
            venv_type = EnvironmentType.UV
        elif poetry:
            venv_type = EnvironmentType.POETRY
        elif virtualenv:
            venv_type = EnvironmentType.VIRTUALENV
    except ModuleNotFoundError as e:
        print(e)
