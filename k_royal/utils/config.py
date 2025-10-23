import json
from pathlib import Path

def get_config_path() -> Path:
    """Get the path to the config.json file."""
    return Path(__file__).parent.parent.parent / "config.json"

def load_config():
    """Load the configuration from the config.json file."""
    config_path = get_config_path()
    if not config_path.exists():
        raise FileNotFoundError("Config file not found! Please create a config.json file.")
    with open(config_path, "r") as f:
        return json.load(f)

