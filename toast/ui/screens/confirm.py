from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, Static


class ConfirmScreen(ModalScreen[bool]):
    BINDINGS = [("y", "yes", "yes"), ("n", "no", "no")]

    def __init__(self, dependencies: list[str]) -> None:
        self.dependencies = dependencies

        super().__init__()

    def compose(self) -> ComposeResult:
        with Vertical(classes="cfm-wrapper"):
            yield Static(
                "these packages need to be installed first\ncontinue ?", id="title"
            )

            for dep in self.dependencies:
                yield Static(f"[orange]-[/] {dep}")

            with Horizontal(classes="choices-wrapper"):
                yield Button("(y) yes", id="yes")
                yield Button("(n) no", id="no")

    def on_button_pressed(self, event):
        self.dismiss(event.button.id == "yes")

    def action_yes(self) -> None:
        self.dismiss(True)

    def action_no(self) -> None:
        self.dismiss(False)
