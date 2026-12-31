from enum import StrEnum


class OsShell(StrEnum):
    """Operative System Shell."""
    WINDOWS="cmd.exe"
    LINUX="bash"
    DARWIN="zsh"

class OsTypes(StrEnum):
    """Operative System Type."""
    WINDOWS="windows"
    LINUX="linux"
    DARWIN="macos"
