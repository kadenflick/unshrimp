from typing import Literal

from utils.tag import Tag

class ShrimpList(Tag):
    """Class for list tags."""

    def __init__(self, tag: str):
        super().__init__()

        self.list_items: list[str]

        self.style: Literal["ordered","uordered"] = "unordered"
        self.bullet_char: str = "-"
        self.item_delay: int = 0.25

        self.feedit(tag)

        return

    def feedit(self, tag):
        super().feedit(tag)
        ...

    def sendit(self):
        ...