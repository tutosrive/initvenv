from pathlib import Path
import platform

VENV_NAME = ".venv"
VENV_PYTHON_PATH_POSIX = "bin/python"
VENV_PYTHON_PATH_WINDOWS = "Scripts/python.exe"
VENV_PIP_PATH_POSIX = "bin/pip"
VENV_PIP_PATH_WINDOWS = "Scripts/pip.exe"
REQUIREMENTS_FILE_PIP = "./requirements.txt"


class FileConfigNotExistsError(FileNotFoundError):
    """Pip file configuration don't exists."""


class NeedCreateNewVenvError(FileNotFoundError):
    """Exceptio for paths that not have a valid venv."""


class PipNotFoundError(FileNotFoundError):
    """Pip executable was not found in current venv."""


class PythonNotFoundError(FileNotFoundError):
    """Python executable was not found in current venv."""


class RequirementsFileNotFoundError(FileNotFoundError):
    """The requirements file was not found in current directory."""


def find_first_file_or_none(pattern: str, base_path: str = ".") -> Path | None:
    return next(Path(base_path).rglob(pattern=pattern), None)


__config_file: Path | None = find_first_file_or_none("pip.json")
__python_name: str = VENV_PYTHON_PATH_POSIX if platform.system().upper() != "WINDOWS" else VENV_PYTHON_PATH_WINDOWS
__pip_name: str = VENV_PIP_PATH_POSIX if platform.system().upper() != "WINDOWS" else VENV_PIP_PATH_WINDOWS
__python_executable = find_first_file_or_none(pattern=__python_name)
__pip_executable = find_first_file_or_none(pattern=__pip_name)
__default_config_pip_file = (__config_file, FileConfigNotExistsError)
__default_venv_path = (Path(VENV_NAME), NeedCreateNewVenvError)
__default_venv_python_path = (__python_executable, PythonNotFoundError)
__default_venv_pip_path = (__pip_executable, PipNotFoundError)
__default_req_file = (Path(REQUIREMENTS_FILE_PIP), RequirementsFileNotFoundError)
__defaults = [__default_config_pip_file, __default_venv_path, __default_venv_python_path, __default_venv_pip_path, __default_req_file]


def check_basic_files() -> None:
    print(Path())
    for default in __defaults:
        print(default)
        if not default[0] or not default[0].exists():
            raise default[1]


check_basic_files()
if __python_executable:
    print(__python_executable)
