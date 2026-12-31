from pathlib import Path

from chromologger import Logger  # type: ignore

__path_log_file: Path = Path(__file__).parent / "log.log"
log_file: str = __path_log_file.resolve().absolute().__str__()
logger: Logger = Logger(log_file_name=log_file, is_debug=False)
