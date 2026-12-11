import os
import json
from typing import Any

import utils.shrimpscript as shrimpscript

def load_config(unshrimp_path: os.PathLike) -> dict[str: Any]:
    """Load settings config."""

    # Load config to dictionary
    config_path = os.path.join(unshrimp_path, r"src\config\settings.json")
    with open(config_path) as config:
        config_dict = json.load(config)

    # Load shirmp paths to config dict
    scripts_path = os.path.join(unshrimp_path, r"shrimpscripts")
    config_dict["scripts"] = [os.path.join(scripts_path, p) for p in os.listdir(scripts_path) if p.endswith(".shrimp")]

    return config_dict
    
def main() -> None:
    config = load_config(os.path.abspath(os.getcwd()))
    scripts = [shrimpscript.load(p) for p in config["scripts"]]
    
    return

if __name__ == "__main__":
    main()
