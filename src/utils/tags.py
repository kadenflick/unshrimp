from typing import Any, Literal
from dataclasses import dataclass, field

@dataclass
class Settings():
    """Class for settings tags."""

    TAG = "settings"

    timing: int = 30
    timeout: float = 1.5
    popup_type: Literal["window","reminder"] = "window"
    popup_location: Literal["center","upper-left","upper-right","lower-left","lower-right","default"] = "default"
    popup_background: str = "#000000"
    exit_message: str = "Press any key to close."

    def __post_init__(self):
        if self.popup_location == "default":
            self.popup_location = "center" if self.popup_type == "window" else "lower-right"


class Tag():
    """Base class for all tags except settings."""

    def __init__(self):
        # Set defaults where possible
        self.content: str
        
        self.style: str = "normal"
        self.primary_color: str = "#ffffff"
        self.secondary_color: str = "#767676"
        self.font: str
        self.position: Literal["left","right","center"] = "center"

        self.pause: float = 0
        self.speed: Literal["slow","medium","fast","instant"] = "medium"

        return

    def feedit(self, tag_dict: dict[str, Any]) -> None:
        """Set class attributes from values in dictionary."""

        # Load dictionary values into class attributes if they exist
        attrs = self.__dict__.keys()
        for attr, val in tag_dict.items():
            if attr in attrs: setattr(self, attr, val)

        return

    def sendit(self) -> None:
        pass

    def checkit(self) -> list[str]:
        ...


class Paragraph(Tag):
    """Class for paragraph tags."""

    TAG = "p"

    def __init__(self, tag_dict: dict[str, Any]):
        super().__init__()

        self.style: Literal["normal","highlight"] = "normal"
        self.highlight_color: str = "#f9f1a5"

        self.feedit(tag_dict)

        return

    def sendit(self):
        ...


class ShrimpList(Tag):
    """Class for list tags."""

    TAG = "list"

    def __init__(self, tag_dict: dict[str, Any]):
        super().__init__()

        self.list_items: list[str] = []

        self.style: Literal["ordered","uordered"] = "unordered"
        self.bullet_char: str = "-"
        self.item_delay: int = 0.25

        self.feedit(tag_dict)

        return

    def sendit(self):
        ...


class Bar(Tag):
    """Class for progress bar tags."""

    TAG = "bar"

    def __init__(self, tag_dict: dict[str, Any]):
        super().__init__()

        self.time: int = 20
        self.bar_length: Literal["short","medium","long"] = "medium"
        self.template: str = "|-|"
        self.progress_char: str = "^"

        self.feedit(tag_dict)

        return

    def _build_a_bar(self) -> str:
        """Build a progress bar using the class template and bar length."""

        components = list(self.template)
        lengths = {"short": 30, "medium": 50, "long": 70}

        return f"{components[0]}{components[1] * lengths[self.bar_length]}{components[2]}"
    
    def sendit(self):
        ...