import json
from pathlib import Path

from catcho import manual_catcho  # type: ignore

from initvenv.enums.default_options import DefaultOptions
from initvenv.enums.messages import Messages
from initvenv.enums.os_types import OsTypes
from initvenv.utils.exceptions import FileConfigNotExistsError
from initvenv.utils.exceptions import NeedCreateNewVenvError
from initvenv.utils.exceptions import PipNotFoundError
from initvenv.utils.exceptions import PythonNotFoundError
from initvenv.utils.exceptions import RequirementsFileNotFoundError
from initvenv.utils.os_utils import OsUtils
from initvenv.utils.utils import Utils

__msg_handler: Messages = Messages.ERROR_MISSING_SOMETHING_GENERIC


class Validator:
    """Validate data and files paths."""

    def __init__(self) -> None:
        self.__config_file: dict[str, Path] = {"file": Path(__file__).resolve().parent.parent / "configs" / "pip.json"}
        self.__python_name: str = DefaultOptions.VENV_PYTHON_PATH_POSIX if OsUtils.get_os() != OsTypes.WINDOWS else DefaultOptions.VENV_PYTHON_PATH_WINDOWS
        self.__pip_name: str = DefaultOptions.VENV_PIP_PATH_POSIX if OsUtils.get_os() != OsTypes.WINDOWS else DefaultOptions.VENV_PYTHON_PATH_WINDOWS
        self.__python_executable: Path | None = Utils.find_first_file_or_none(self.__python_name)
        self.__pip_executable: Path | None = Utils.find_first_file_or_none(self.__pip_name)
        self.__default_config_pip_file: tuple[Path, type[FileConfigNotExistsError], Messages] = (self.__config_file["file"], FileConfigNotExistsError, Messages.ERROR_MISSING_INTERNAL_CONFIG)
        self.__default_venv_path: tuple[Path, type[NeedCreateNewVenvError], Messages] = (Path(DefaultOptions.VENV_NAME), NeedCreateNewVenvError, Messages.ERROR_MISSING_VENV)
        self.__default_venv_python_path: tuple[Path | None, type[PythonNotFoundError], Messages] = (self.__python_executable, PythonNotFoundError, Messages.ERROR_MISSING_PYTHON_EXECUTABLE)
        self.__default_venv_pip_path: tuple[Path | None, type[PipNotFoundError], Messages] = (self.__pip_executable, PipNotFoundError, Messages.ERROR_MISSING_PIP_EXECUTABLE)
        self.__default_req_file: tuple[Path, type[RequirementsFileNotFoundError], Messages] = (Path(DefaultOptions.REQUIREMENTS_FILE_PIP), RequirementsFileNotFoundError, Messages.ERROR_MISSING_PIP_REQUIREMENTS)
        self.__defaults: list[tuple[Path | None, type[Exception], Messages]] = [self.__default_config_pip_file, self.__default_venv_path, self.__default_venv_python_path, self.__default_venv_pip_path, self.__default_req_file]
        if not self.__config_file["file"].exists():
            self.__config_file["file"].open("w").write("{}")

    @manual_catcho(handler=lambda e, *args, **kwargs: Utils.handler_catcho_for_validator(__msg_handler, e, *args, **kwargs))  # type: ignore
    def check_basic_files(self, value: tuple[Path | None, type[Exception], Messages]) -> None:
        if not value[0] or not value[0].exists():
            globals()["__msg_handler"] = value[2]
            raise value[1]

    def validate(self) -> None:
        __config: dict[str, str] = {}
        for default in self.__defaults:
            self.check_basic_files(default)
        if self.__python_executable:
            __config["python"] = self.__python_executable.__str__()
        if self.__pip_executable:
            __config["pip"] = self.__pip_executable.__str__()
        with self.__config_file["file"].open(encoding="utf-8") as file:
            __tmp: dict[str, str] = json.load(fp=file)
            Utils.dict_update_keys_values_if_old(old=__tmp, new=__config)
            __config = {**__tmp, **__config}
        with self.__config_file["file"].open("w") as file:
            json.dump(fp=file, obj=__config)


validator = Validator()
