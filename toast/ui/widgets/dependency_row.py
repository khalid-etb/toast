from importlib.metadata import PackageNotFoundError, version

from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widgets import Static

from ...core.models import Dependency, Status

FRAMES = " ·✢✳✶✻✽"
PULSE = FRAMES + FRAMES[-2:0:-1]
ICONS = {Status.PENDING: "○", Status.DONE: "✔", Status.FAILED: "✘", Status.MISSING: "∅"}


class DependencyRow(Horizontal):
    def __init__(self, dependency: Dependency) -> None:
        self.dependency = dependency

        super().__init__()

    def compose(self) -> ComposeResult:
        yield Static(classes="dep-icon")
        yield Static(self.dependency.name, classes="dep-name")
        yield Static(self.dependency.status.name, classes="dep-stat")

    def refresh_status(self) -> None:
        name = self.query_one(".dep-name", Static)
        status = self.query_one(".dep-stat", Static)
        icon = self.query_one(".dep-icon", Static)

        if self.dependency.status in ICONS:
            icon.update(ICONS[self.dependency.status])
        else:
            self.tick()

        name.update(self.dependency.name)
        status.update(
            f"{self.dependency.status.name}{' · %d%%' % self.dependency.progress if self.dependency.status.value == 1 else ''}"
        )

        for s in Status:
            for w in (icon, status):
                w.set_class(self.dependency.status == s, s.name.lower())

    def set_status(self, status: Status, progress: int = 0) -> None:
        if status == Status.DONE and not self.dependency.binary:
            try:
                self.dependency.name += f" {version(self.dependency.package)}"
            except PackageNotFoundError:
                pass

        self.dependency.status = status
        self.dependency.progress = progress

        self.refresh_status()

    def tick(self) -> None:
        if self.dependency.status.value not in (1, 2):
            return

        self.frame = (self.frame + 1) % len(PULSE)
        self.query_one(".dep-icon", Static).update(PULSE[self.frame])

    def on_mount(self):
        self.frame = 0

        self.set_interval(0.4, self.tick)
        self.refresh_status()
