import platform

from initvenv.enums.messages import Messages
from initvenv.enums.os_types import OsShell
from initvenv.enums.os_types import OsTypes
from initvenv.logs import sout


class OsUtils:
    """Utils like OS."""

    @staticmethod
    def get_os() -> OsTypes:
        __os: OsTypes = OsTypes.LINUX
        try:
            __os = OsTypes[platform.system().upper()]
        except KeyError as key_err:
            sout.warn(Messages.ERROR_UNSUPPORTED_OS)  # type: ignore
            raise KeyError(Messages.ERROR_UNSUPPORTED_OS) from key_err
        return __os

    @staticmethod
    def get_os_shell() -> OsShell:
        __shell: OsShell = OsShell.LINUX
        try:
            __shell = OsShell[platform.system().upper()]
        except KeyError as key_err:
            sout.warn(Messages.ERROR_UNSUPPORTED_OS)  # type: ignore
            raise KeyError(Messages.ERROR_UNSUPPORTED_OS) from key_err
        return __shell
