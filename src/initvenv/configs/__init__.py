from pathlib import Path

from initvenv.enums.default_options import DefaultOptions

__path: Path = Path(__file__).parent / DefaultOptions.INTERNAL_CONFIG_FILE_NAME
config_file_path: Path = __path.resolve().absolute()

if not config_file_path.exists():
    config_file_path.open("w").write("{}")
