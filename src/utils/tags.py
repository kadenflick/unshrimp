from typing import Literal

class Tag():
    """Base class for all tags."""

    def __init__(self):
        # Set defaults if possible
        self.content: str
        
        self.style: str = "normal"
        self.primary_color: str = "#ffffff"
        self.secondary_color: str = "#767676"
        self.font: str
        self.position: Literal["left","right","center"] = "center"

        self.pause: float = 0
        self.speed: Literal["slow","medium","fast","instant"] = "medium"

        return

    def feedit(self, tag: str) -> None:
        ...

    def sendit(self) -> None:
        ...

    def checkit(self) -> list[str]:
        ...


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