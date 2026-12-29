from collections.abc import Callable
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any
from typing import Self

from chromologger import LogType  # type: ignore

from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.logs import logger
from initvenv.logs import sout

config_file_path: str = "./configs/venv.json"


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
    def save_env_name(name: str) -> None:
        __data = {}
        with Path(config_file_path).open() as file:
            __data = json.load(file)
        if not __data["name"]:
            __data["name"] = name
        with Path(config_file_path).open(mode="w") as file:
            json.dump(obj=__data, fp=file)

    @staticmethod
    def get_venv_name() -> str:
        __name: str = DefaultOptions.VENV_NAME
        __path: Path = Path(config_file_path)
        if __path.exists():
            with __path.open(encoding="utf-8") as file:
                __data = json.load(fp=file)
                __name = __data["name"]
        return __name

    @staticmethod
    def check_venv_exists(name: str) -> bool:
        # if Path(name)
        return True

    @staticmethod
    def find_first_file_or_none(pattern: str, base_path: str = ".") -> Path | None:
        return next(Path(base_path).rglob(pattern=pattern), None)

    @staticmethod
    def dict_update_keys_values_if_old(old: dict[Any, Any], new: dict[Any, Any]) -> None:
        for key in old:
            if new.get(key) and new.get(key) == new.get(key):
                new.pop(key)

    @staticmethod
    def handler_catcho_for_validator(msg: str, e: Exception | None, *args, **kwargs) -> None:  # type: ignore # noqa: ARG004
        if e:
            logger.log_e(e)
        sout.warn_bg(msg)  # type: ignore
