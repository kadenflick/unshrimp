from typing import Any, Literal
from dataclasses import dataclass, field

@dataclass
class Tag():
    """Base class for all tags except settings."""

    tag: Literal["p","list","li","bar"] = None
    content: str = None
    primary_color: str = "#ffffff"
    secondary_color: str = "#767676"
    font: str = ""
    position: Literal["left","right","center"] = "center"
    delay: str = "0"
    speed: Literal["slow","medium","fast","instant"] = "medium"

    def checkit(self) -> list[str]:
        ...


@dataclass
class Paragraph(Tag):
    """Class for paragraph tags."""

    style: Literal["normal","highlight"] = "normal"
    highlight_color: str = "#f9f1a5"

    def sendit(self):
        ...


@dataclass
class ListItem(Tag):
    """Class for list item tags."""

    style: Literal["single-color","punctuation-secondary"] = "punctuation-secondary"

    def sendit(self):
        ...


@dataclass
class ShrimpList(Tag):
    """Class for list tags."""

    list_items: list[ListItem] = field(default_factory=list)
    style: Literal["ordered","unordered"] = "unordered"
    bullet_char: str = "-"
    speed: Literal["slow","medium","fast","instant"] = "instant"
    item_delay: str = "0.25"

    def sendit(self):
        ...


@dataclass
class Bar(Tag):
    """Class for progress bar tags."""

    time: str = "20"
    bar_length: Literal["short","medium","long"] = "medium"
    template: str = "|-|"
    progress_char: str = "^"

    _lengths: dict[str, int] = field(default_factory=lambda:({"short": 30, "medium": 50, "long": 70}))
    _bar: str = None

    def __post_init__(self):
        components = list(self.template)
        self._bar = f"{components[0]}{components[1] * self._lengths[self.bar_length]}{components[2]}"
    
    def sendit(self):
        ...


TAGS = {
    "p": Paragraph,
    "list": ShrimpList,
    "li": ListItem,
    "bar": Bar
}

def make_tag(tag: str, attrs: dict[str, Any]) -> Paragraph|ShrimpList|Bar:
    """Make the appropriate tag object from the passed string."""

    if tag in TAGS.keys():
        return TAGS[tag](**attrs)
    else:
        raise ValueError(f"Value '{tag}' is not a valid tag.")