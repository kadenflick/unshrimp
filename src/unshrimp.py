import os
import json
from typing import Any

from utils.shrimpscript import ShrimpScript

CONFIG_PATH = r"src\config\settings.json"

def load_config(path: os.PathLike = CONFIG_PATH) -> dict[str: Any]:
    """Load settings config."""

    # Get full path of path if path seems to be a relative path and load config
    if not os.path.exists(path): path = os.path.join(os.path.abspath(os.getcwd()), path)
    with open(path) as config:
        return json.load(config)

def load_script(path: os.PathLike) -> list[ShrimpScript]:
    """Load script to ShrimpScript"""
    
    with open(path) as script:
        script_string = script.read()

    temp_parser = ShrimpScript()
    temp_parser.feed(script_string)

    return temp_parser

def main() -> None:
    config = load_config()
    scripts = [load_script(p) for p in config["shrimpscripts"]]
    
    return

if __name__ == "__main__":
    main()
