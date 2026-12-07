from typing import Literal

from utils.tag import Tag

class Paragraph(Tag):
    """Class for paragraph tags."""

    def __init__(self, tag: str):
        super().__init__()

        self.style: Literal["normal","highlight"] = "normal"
        self.highlight_color: str = "#f9f1a5"

        self.feedit(tag)

        return

    def sendit(self):
        ...