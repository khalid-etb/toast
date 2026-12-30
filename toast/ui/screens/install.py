from textual.app import ComposeResult
from textual.screen import Screen

from ... import __version__
from ..widgets.dependency_panel import DependencyPanel


class InstallScreen(Screen):
    def __init__(self) -> None:
        super().__init__()

    def compose(self) -> ComposeResult:
        yield DependencyPanel()

    def on_mount(self) -> None:
        self.border_title = "   toast   "
        self.border_subtitle = f" v{__version__} "
