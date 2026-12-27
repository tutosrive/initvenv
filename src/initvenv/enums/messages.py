from enum import StrEnum


class Messages(StrEnum):
    """Package messages."""
    BASE_ENVIRONMENT_USE="You has been the base package, so, PIP will be used to process commands in this CLI"
    BASE_ENVIRONMENT_TO_USE = "{pdm} will be used as a package and dependency manager"
    WARN_EXTRA_INSTALL="If you want use a Environment different of PIP, you can install the package extras (uv, poetry, e.t.c.)"
    ERROR_UNVAILABLE_PACKAGE_MANAGER="This package only support PIP in its version '0.3.0'"
    ERROR_UNSUPPORTED_OS="Your Operative System IS NOT compatible with 'initvenv', make sure of use any of 'Linux', 'Windows' or 'MacOS' (Darwin)"

