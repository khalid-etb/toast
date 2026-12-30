from textual.app import App, ComposeResult

from .config.dependencies import DEPENDENCIES
from .core.checker import is_installed
from .ui.screens.host import HostScreen
from .ui.screens.install import InstallScreen


class Toast(App):
    CSS_PATH = "ui/app.tcss"

    def on_mount(self) -> None:
        if all(is_installed(d) for d in DEPENDENCIES):
            self.push_screen(HostScreen())
        else:
            self.push_screen(InstallScreen())
