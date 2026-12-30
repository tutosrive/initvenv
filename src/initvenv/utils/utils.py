from collections.abc import Callable
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any
from typing import Self

from chromologger import LogType  # type: ignore

from initvenv.configs import config_file_path
from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.logs import sout
from initvenv.utils.os_utils import OsTypes
from initvenv.utils.os_utils import OsUtils


@dataclass(kw_only=True)
class Utils:
    """General utilities."""

    @staticmethod
    def join_list_str(array: list[str], separadtor: str = " ") -> str:
        return separadtor.join(array)

    @staticmethod
    def get_logger_by_type(log_type: LogType) -> Callable:  # type: ignore
        __logger: Callable  # type: ignore
        match log_type:
            case LogType.INFO:
                __logger = sout.inf  # type: ignore
            case LogType.ERROR:
                __logger = sout.err  # type: ignore
            case LogType.WARN:
                __logger = sout.warn  # type: ignore
            case _:
                __logger = sout.suc  # type: ignore
        return __logger  # type: ignore

    @classmethod
    def say_good_bye(cls: type[Self], last_cmd: str, log_type: LogType) -> None:
        __msg: str = Messages.GOODBYE.format(cmd=last_cmd, logtype=log_type)
        __logger: Callable = Utils.get_logger_by_type(log_type)  # type: ignore
        __logger(__msg)

    @staticmethod
    def save_venv_key(*, value: str, key: str) -> None:
        __data: dict[Any, Any] = {}
        __name_absolute: str = Path(value).absolute().__str__()
        with config_file_path.open() as file:
            __data = json.load(file)
        print(__data.get(key))
        print(__name_absolute)
        if not __data.get(key) or __data.get(key) != __name_absolute:
            __data[key] = __name_absolute
        with config_file_path.open(mode="w") as file:
            json.dump(obj=__data, fp=file)

    @staticmethod
    def save_venv_config(*, name: str) -> None:
        __pattern_pip: str = DefaultOptions.MATCH_VENV_PIP_PATH_POSIX if OsUtils.get_os() is not OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PIP_PATH_WINDOWS
        __pattern_python: str = DefaultOptions.MATCH_VENV_PYTHON_PATH_POSIX if OsUtils.get_os() is not OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PYTHON_PATH_WINDOWS
        __pip: Path | None = Utils.find_first_file_or_none(pattern=__pattern_pip.replace("*", name))
        __python: Path | None = Utils.find_first_file_or_none(pattern=__pattern_python.replace("*", name))
        __venv: str = Path(name).absolute().__str__()
        if __pip:
            Utils.save_venv_key(value=__pip.absolute().__str__(), key="pip")
        if __python:
            Utils.save_venv_key(value=__python.absolute().__str__(), key="python")
        if __venv:
            Utils.save_venv_key(value=__venv, key="name")

    @staticmethod
    def get_venv_name() -> str:
        __name: str = DefaultOptions.RELATIVE_VENV_NAME
        with config_file_path.open(encoding="utf-8") as file:
            __data: dict[str, Any] = json.load(fp=file)
            __tmp: str | None = __data.get("name")
            if __tmp:
                __name = __tmp
        return __name

    @staticmethod
    def find_first_file_or_none(pattern: str, base_path: str = ".") -> Path | None:
        return next(Path(base_path).glob(pattern=pattern), None)

    @staticmethod
    def dict_update_keys_values_if_old(old: dict[Any, Any], new: dict[Any, Any]) -> None:
        for key in old:
            if new.get(key) and new.get(key) == new.get(key):
                new.pop(key)
