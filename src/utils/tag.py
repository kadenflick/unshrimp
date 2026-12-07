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