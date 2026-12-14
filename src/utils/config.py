import os
import json
from typing import Any

CONFIG_PATH = r"src\config\settings.json"
SHRIMPSCRIPTS_PATH = r"shrimpscripts"

def load(unshrimp_path: os.PathLike) -> dict[str: Any]:
    """Load settings config."""

    # Load config to dictionary
    config_path = os.path.join(unshrimp_path, CONFIG_PATH)
    with open(config_path) as config:
        config_dict = json.load(config)

    # Load shirmp paths to config dict
    scripts_path = os.path.join(unshrimp_path, SHRIMPSCRIPTS_PATH)
    config_dict["scripts"] = [os.path.join(scripts_path, p) for p in os.listdir(scripts_path) if p.endswith(".shrimp")]

    return config_dict

def set_values(config_dict: dict[str: Any]) -> None:
    """Set config values."""
    ...
