import os

import utils.config as config
import utils.shrimp as shrimp
import utils.gui as gui
    
def main() -> None:
    configs = config.load(os.path.abspath(os.getcwd()))
    scripts = [shrimp.load(p) for p in configs["scripts"]]

    tank = gui.Tank()
    
    return

if __name__ == "__main__":
    main()
