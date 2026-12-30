from textual.app import ComposeResult
from textual.screen import Screen

from ... import __version__
from ..widgets.target_panel import TargetPanel


class HostScreen(Screen):
    def __init__(self) -> None:
        super().__init__()

    def compose(self) -> ComposeResult:
        yield TargetPanel()

    def on_mount(self) -> None:
        self.border_title = "   toast   "
        self.border_subtitle = f" v{__version__} "
