class FileConfigNotExistsError(FileNotFoundError):
    """Pip file configuration don't exists."""

    def __str__(self) -> str:
        return 'The configuration file "pip.json" not exists in the current venv'


class NeedCreateNewVenvError(FileNotFoundError):
    """Exceptio for paths that not have a valid venv."""

    def __str__(self) -> str:
        return "The current path haven't a valid virtual environment"


class PipNotFoundError(FileNotFoundError):
    """Pip executable was not found in current venv."""

    def __str__(self) -> str:
        return 'The current venv haven\'t the "pip" executable'


class PipxNotFoundError(FileNotFoundError):
    """Pipx executable was not found in system PATH."""

    def __str__(self) -> str:
        return 'The current system haven\'t the "pipx" executable'


class PythonNotFoundError(FileNotFoundError):
    """Python executable was not found in current venv."""

    def __str__(self) -> str:
        return 'The current venv haven\'t the "python" executable'


class RequirementsFileNotFoundError(FileNotFoundError):
    """The requirements file was not found in current directory."""

    def __str__(self) -> str:
        return 'The requirements file "requirements.txt" not exists in the current venv'
