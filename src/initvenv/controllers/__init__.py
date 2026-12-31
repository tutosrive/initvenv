from initvenv.enums.env_types import EnvironmentType
from initvenv.enums.linux_commands import PipCommands
from initvenv.enums.messages import Messages
from initvenv.interfaces.command import CommandI
from initvenv.services.runner import RunnerService
from initvenv.utils.check_extra import get_package_manager_type
from initvenv.utils.utils import Utils

service: RunnerService = RunnerService()
env_runner_type: EnvironmentType = get_package_manager_type()
venv_name: str = Utils.get_venv_name()
commands: CommandI
match env_runner_type:
    case EnvironmentType.PIP:
        commands = PipCommands()
    case _:
        raise ValueError(Messages.ERROR_UNVAILABLE_PACKAGE_MANAGER)
