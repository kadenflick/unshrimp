import os
from dataclasses import dataclass, field
from html.parser import HTMLParser
from typing import Any, Literal

import utils.tags as tags

@dataclass
class ShrimpScript():
    label: str
    path: os.PathLike
    content: list[tags.Paragraph|tags.ShrimpList|tags.Bar] = field(default_factory=list)
    timing: int = 30
    timeout: float = 1.5
    popup_type: Literal["window","reminder"] = "window"
    popup_location: Literal["center","upper-left","upper-right","lower-left","lower-right","default"] = "default"
    popup_background: str = "#000000"
    exit_message: str = "Press any key to close."

    def __post_init__(self):
        if self.popup_location == "default":
            self.popup_location = "center" if self.popup_type == "window" else "lower-right"

class ShrimpParser(HTMLParser):
    """Parse .shrimp files into useful objects."""

    def __init__(self, path: ShrimpScript):
        super().__init__()

        self.script: ShrimpScript
        self.path: os.PathLike = path
        self._current_tag: tags.Paragraph|tags.ShrimpList|tags.Bar
        self._last_list_tag: tags.ShrimpList
        self._bad_tag: bool

        return

    def handle_starttag(self, tag: str, attrs: list[tuple[str, Any]]) -> None:
        """Handle a new start tag."""

        # Create a new tag object of the appropriate type and load attributes
        attr_dict = {i[0]: i[1] for i in attrs}
        self._bad_tag = False
        try:
            match tag:
                case "settings":
                    attr_dict["path"] = self.path
                    self.shrimp_script = ShrimpScript(**attr_dict)
                case "li":
                    # use parent list tags, but overwrite any from list item
                    self._current_tag = tags.make_tag(tag, attr_dict)
                case _:
                    self._current_tag = tags.make_tag(tag, attr_dict)
        except ValueError as e:
            self._bad_tag = True
            print(e)

        return

    def handle_data(self, data: str) -> None:
        """Handle data from a tag."""

        # Set content attribute for the current tag
        if not self._bad_tag and len(data) > 0 and not data.isspace():
            self._current_tag.content = data

        return

    def handle_endtag(self, tag: str) -> None:
        """Handle the end of a tag."""

        # Append current tag to list of tags
        if not self._bad_tag and tag not in ["settings","li"]:
            self.shrimp_script.content.append(self._current_tag)

        return

def load(path: os.PathLike) -> ShrimpScript:
    """Load a script from a .shrimp file."""

    with open(path) as script:
        script_string = script.read()

    shrimp_parser = ShrimpParser(path)
    shrimp_parser.feed(script_string)

    return shrimp_parser.script