from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any
from typing import Self

from chromologger import LogType  # type: ignore
from rich import print

from initvenv.configs import config_file_path
from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.utils.os_utils import OsTypes
from initvenv.utils.os_utils import OsUtils


@dataclass(kw_only=True)
class Utils:
    """General utilities."""

    @staticmethod
    def join_list_str(array: list[str], separator: str = " ") -> str:
        return separator.join(array)

    @classmethod
    def say_good_bye(cls: type[Self], last_cmd: str, log_type: LogType) -> None:
        __msg: str = Messages.ERROR_EXECUTING_COMMAND.format(cmd=last_cmd, logtype=log_type)
        print(__msg)

    @staticmethod
    def save_venv_key(*, value: str, key: str) -> None:
        __data: dict[Any, Any] = {}
        __venv_name_absolute: str = Path(value).absolute().__str__()
        with config_file_path.open() as file:
            __data = json.load(file)
        if not __data.get(key) or __data.get(key) != __venv_name_absolute:
            __data[key] = __venv_name_absolute
        with config_file_path.open(mode="w") as file:
            json.dump(obj=__data, fp=file)

    @staticmethod
    def save_venv_config(*, name: str, path: str = ".") -> None:
        __pattern_pip: str = DefaultOptions.MATCH_VENV_PIP_PATH_POSIX if OsUtils.get_os() is not OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PIP_PATH_WINDOWS
        __pattern_python: str = DefaultOptions.MATCH_VENV_PYTHON_PATH_POSIX if OsUtils.get_os() is not OsTypes.WINDOWS else DefaultOptions.MATCH_VENV_PYTHON_PATH_WINDOWS
        __pip: Path | None = Utils.find_first_file_or_none(pattern=__pattern_pip.replace("*", name), base_path=path)
        __python: Path | None = Utils.find_first_file_or_none(pattern=__pattern_python.replace("*", name), base_path=path)
        __venv_path: Path = Path(path) / Path(name)
        __venv_absolute: str = __venv_path.absolute().__str__()
        if __pip:
            Utils.save_venv_key(value=__pip.absolute().__str__(), key="pip")
        if __python:
            Utils.save_venv_key(value=__python.absolute().__str__(), key="python")
        if __venv_absolute:
            Utils.save_venv_key(value=__venv_absolute, key="name")

    @staticmethod
    def get_venv_name(*, discovery: bool = True) -> str:
        __venv_found: str | None = Utils.search_venv() if discovery else None
        __venv_name: str = __venv_found if __venv_found else DefaultOptions.RELATIVE_VENV_NAME
        if not __venv_found:
            # __current_path: str = Path().resolve().absolute().__str__()
            with config_file_path.open(encoding="utf-8") as file:
                __data: dict[str, Any] = json.load(fp=file)
                __tmp: str | None = __data.get("name")
                if __tmp:
                    __venv_name = __tmp
        return __venv_name

    @staticmethod
    def search_venv(path: Path = Path()) -> str | None:
        __venv_path: str | None = None
        __pattern: str = DefaultOptions.MATCH_VENV_BIN
        __found: Path | None = Utils.find_first_file_or_none(__pattern, path.__str__())
        if __found:
            __venv_path = __found.parent.name
        return __venv_path

    @staticmethod
    def get_venv_simple_name() -> str:
        __venv: str = Utils.get_venv_name()
        return Path(__venv).name

    @staticmethod
    def find_first_file_or_none(pattern: str, base_path: str = ".") -> Path | None:
        return next(Path(base_path).glob(pattern=pattern), None)

    @staticmethod
    def dict_update_keys_values_if_old(old: dict[Any, Any], new: dict[Any, Any]) -> tuple[dict[Any, Any], dict[Any, Any]]:
        for key in old:
            if new.get(key) and new.get(key) == old.get(key):
                new.pop(key)
        return old, new
