from html.parser import HTMLParser
from typing import Any

from utils.tags import Settings, Paragraph, ShrimpList, Bar

class ShrimpScript(HTMLParser):
    """Parse .shrimp files into useful objects."""

    def __init__(self, *, convert_charrefs = True, scripting = False):
        super().__init__(convert_charrefs=convert_charrefs, scripting=scripting)

        self.settings: Settings
        self.tags: list[Paragraph|ShrimpList|Bar] = []
        self._current_tag: Paragraph|ShrimpList|Bar
        self._bad_tag: bool

        return

    def handle_starttag(self, tag: str, attrs: list[tuple[str, Any]]) -> None:
        """Handle a new start tag."""

        # Create a new tag object of the appropriate type and load attributes
        attr_dict = {i[0]: i[1] for i in attrs}
        self._bad_tag = False
        match tag:
            case "settings":
                self.settings = Settings(attr_dict)
            case "p":
                self._current_tag = Paragraph(attr_dict)
            case "list":
                self._current_tag = ShrimpList(attr_dict)
            case "li":
                pass
            case "bar":
                self._current_tag = Bar(attr_dict)
            case _:
                print(f"Could not load unknown tag '{tag}'")
                self._bad_tag = True
        
        return

    def handle_data(self, data: str) -> None:
        """Handle data from a tag."""

        # Set content attribute for the current tag
        if not self._bad_tag:
            match self._current_tag.TAG:
                case "list":
                    self._current_tag.list_items.append(data)
                case _:
                    self._current_tag.content = data

        return

    def handle_endtag(self, tag: str) -> None:
        """Handle the end of a tag."""

        # Append current tag to list of tags
        if not self._bad_tag or tag != "li": self.tags.append(self._current_tag)

        return