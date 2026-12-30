from itertools import cycle

from textual.app import ComposeResult
from textual.containers import Center, Horizontal, Vertical
from textual.widgets import Input, Static

from ...core.target import parse_target
from .banner import Banner


class TargetPanel(Vertical):
    def __init__(self) -> None:
        super().__init__()

    def compose(self) -> ComposeResult:
        with Center():
            yield Banner()
        with Center():
            with Horizontal(classes="input-wrapper"):
                yield Static("target :", classes="input-prompt")
                yield Input(placeholder="e.g. example.com", classes="input-box")
        with Center():
            yield Static(classes="status-area")

    def on_mount(self) -> None:
        self.frames = cycle("⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏")

        input_box = self.query_one(".input-box")
        input_box.focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        target = parse_target(event.value)
        status_area = self.query_one(".status-area", Static)

        status_area.set_class(not target, "error")

        if not target:
            status_area.update(" -  invalid host provided")
            return

        self.set_interval(0.1, self.tick)

    def tick(self) -> None:
        self.query_one(".status-area", Static).update(
            f" {next(self.frames)}  [b]resolving target...[/]"
        )
