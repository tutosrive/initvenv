from collections.abc import Callable
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Self

from chromologger import LogType

from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.logs import sout

config_file_path: str = "./configs/venv.json"

@dataclass(kw_only=True)
class Utils:
    """General utilities."""
    @staticmethod
    def join_list_str(array: list[str], separadtor: str = " ") -> str: return separadtor.join(array)

    @classmethod
    def say_good_bye(cls: type[Self], last_cmd: str, log_type: LogType, *args, **kwargs) -> None:
        __msg: str = Messages.GOODBYE.format(cmd=last_cmd, logtype=log_type)
        __logger: Callable
        match log_type:
            case LogType.INFO:
                __logger = sout.inf
            case LogType.ERROR:
                __logger = sout.err
            case LogType.WARN:
                __logger = sout.warn
            case _:
                __logger = sout.suc
        __logger(__msg)

    @staticmethod
    def save_env_name(name: str) -> None:
        __data = {}
        with Path(config_file_path).open() as file:
            __data = json.load(file)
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
                if hasattr(__data, "name"):
                    __name = __data["name"]
        return __name

    @staticmethod
    def check_venv_exists(name: str) -> bool:
        # if Path(name)
        return True
