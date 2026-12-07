from typing import Literal

from utils.tag import Tag

class Bar(Tag):
    """Class for progress bar tags."""

    def __init__(self, tag: str):
        super().__init__()

        self.time: int = 20
        self.bar_length: Literal["short","medium","long"] = "medium"
        self.template: str = "|-|"
        self.progress_char: str = "^"

        self.feedit(tag)

        return

    def _build_a_bar(self) -> str:
        """Build a progress bar using the class template and bar length."""

        components = list(self.template)
        lengths = {"short": 30, "medium": 50, "long": 70}

        return f"{components[0]}{components[1] * lengths[self.bar_length]}{components[2]}"
    
    def sendit(self):
        ...