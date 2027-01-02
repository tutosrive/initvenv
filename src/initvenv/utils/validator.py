import json
from pathlib import Path
from typing import Any

from catcho import manual_catcho  # type: ignore
from rich import print  # type: ignore

from initvenv.configs import config_file_path
from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.enums.os_types import OsTypes
from initvenv.logs import logger  # type: ignore
from initvenv.utils.exceptions import FileConfigNotExistsError
from initvenv.utils.exceptions import NeedCreateNewVenvError
from initvenv.utils.exceptions import PipNotFoundError
from initvenv.utils.exceptions import PythonNotFoundError
from initvenv.utils.exceptions import RequirementsFileNotFoundError
from initvenv.utils.os_utils import OsUtils
from initvenv.utils.utils import Utils

__msg_handler: Messages = Messages.ERROR_MISSING_SOMETHING_GENERIC


def handler_catcho_for_validator(e: Exception | None, *args, **kwargs) -> None:  # type: ignore
    if e:
        logger.log_e(e)  # type: ignore
    print(__msg_handler)  # type: ignore


class Validator:
    """Validate data and files paths."""

    def __init__(self) -> None:
        self.__python_name: str = DefaultOptions.MATCH_VENV_PYTHON_PATH_POSIX if OsUtils.get_os() != OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PYTHON_PATH_WINDOWS
        self.__pip_name: str = DefaultOptions.MATCH_VENV_PIP_PATH_POSIX if OsUtils.get_os() != OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PYTHON_PATH_WINDOWS
        self.__python_executable: Path | None = Utils.find_first_file_or_none(self.__python_name)
        self.__pip_executable: Path | None = Utils.find_first_file_or_none(self.__pip_name)
        self.__old_venv: Path | None = Utils.find_first_file_or_none(Utils.get_venv_simple_name())
        self.__default_config_pip_file: tuple[Path, type[FileConfigNotExistsError], Messages] = (config_file_path, FileConfigNotExistsError, Messages.ERROR_MISSING_INTERNAL_CONFIG)
        self.__default_venv_path: tuple[Path | None, type[NeedCreateNewVenvError], Messages] = (self.__old_venv, NeedCreateNewVenvError, Messages.ERROR_MISSING_VENV)
        self.__default_venv_python_path: tuple[Path | None, type[PythonNotFoundError], Messages] = (self.__python_executable, PythonNotFoundError, Messages.ERROR_MISSING_PYTHON_EXECUTABLE)
        self.__default_venv_pip_path: tuple[Path | None, type[PipNotFoundError], Messages] = (self.__pip_executable, PipNotFoundError, Messages.ERROR_MISSING_PIP_EXECUTABLE)
        self.__default_req_file: tuple[Path, type[RequirementsFileNotFoundError], Messages] = (Path(DefaultOptions.RELATIVE_REQUIREMENTS_FILE_PIP), RequirementsFileNotFoundError, Messages.ERROR_MISSING_PIP_REQUIREMENTS)
        self.__defaults: list[tuple[Path | None, type[Exception], Messages]] = [self.__default_config_pip_file, self.__default_venv_path, self.__default_venv_python_path, self.__default_venv_pip_path, self.__default_req_file]

    @manual_catcho(handler=handler_catcho_for_validator)  # type: ignore
    def check_basic_files(self, value: tuple[Path | None, type[Exception], Messages]) -> None:
        if not value[0] or not value[0].exists():
            globals()["__msg_handler"] = value[2]
            raise value[1]

    def validate(self) -> None:
        __config: dict[str, str] = {"name": "", "pip": "", "python": ""}
        for default in self.__defaults:
            self.check_basic_files(default)
        if self.__old_venv:
            if self.__python_executable:
                __config["python"] = self.__python_executable.absolute().__str__()
            if self.__pip_executable:
                __config["pip"] = self.__pip_executable.absolute().__str__()
            __config["name"] = self.__old_venv.resolve().absolute().__str__()
        with config_file_path.open(encoding="utf-8") as file:
            __tmp: dict[str, str] = json.load(fp=file)
            __tmp, __config = Utils.dict_update_keys_values_if_old(old=__tmp, new=__config)
            __config = {**__tmp, **__config}
        with config_file_path.open("w") as file:
            json.dump(fp=file, obj=__config)

    @property
    @manual_catcho(handler=handler_catcho_for_validator)  # type: ignore
    def python_executable(self) -> str:
        with config_file_path.open() as file:
            __tmp: dict[str, Any] = json.load(fp=file)
            __python: str | None = __tmp.get("python")
            if not __python:
                globals()["__msg_handler"] = Messages.ERROR_MISSING_PYTHON_EXECUTABLE
                raise PythonNotFoundError
            return __python

    @property
    @manual_catcho(handler=handler_catcho_for_validator)  # type: ignore
    def pip_executable(self) -> str:
        with config_file_path.open() as file:
            __tmp: dict[str, Any] = json.load(fp=file)
            __pip: str | None = __tmp.get("pip")
            if not __pip:
                globals()["__msg_handler"] = Messages.ERROR_MISSING_PIP_EXECUTABLE
                raise PipNotFoundError
            return __pip

    @property
    @manual_catcho(handler=handler_catcho_for_validator)  # type: ignore
    def venv_name(self) -> str:
        with config_file_path.open() as file:
            __tmp: dict[str, Any] = json.load(fp=file)
            __name: str | None = __tmp.get("name")
            if not __name:
                globals()["__msg_handler"] = Messages.ERROR_MISSING_VENV
                raise NeedCreateNewVenvError
            return __name


validator = Validator()
