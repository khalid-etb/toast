import asyncio
import tempfile

from textual.app import ComposeResult
from textual.containers import Vertical

from ...config.dependencies import DEPENDENCIES
from ...core.checker import is_installed
from ...core.installer import download, install
from ...core.models import Status
from ...ui.screens.confirm import ConfirmScreen
from ...ui.screens.host import HostScreen
from .dependency_row import DependencyRow


class DependencyPanel(Vertical):
    def __init__(self):
        super().__init__()

    def compose(self) -> ComposeResult:
        with Vertical():
            for dependency in DEPENDENCIES:
                yield DependencyRow(dependency)

    def on_mount(self) -> None:
        self.border_title = r"\[ installing dependencies ]"
        self.run_worker(self.install_all())

    async def install_all(self) -> None:
        pending = []

        for row in self.query(DependencyRow):
            if not is_installed(row.dependency):
                if row.dependency.binary:
                    row.set_status(Status.MISSING)
                    continue

                pending.append(row)
            else:
                row.set_status(Status.DONE)

        if pending:
            names = [row.dependency.name for row in pending]
            modal = await self.app.push_screen_wait(ConfirmScreen(names))

            if not modal:
                self.app.exit()
                return

            with tempfile.TemporaryDirectory() as tmp:
                folders = [f"{tmp}/{d.dependency.package}" for d in pending]

                results = await asyncio.gather(
                    *(
                        download(row.dependency, folder, row.set_status)
                        for row, folder in zip(pending, folders)
                    )
                )

                succeeded = [
                    (row, folder)
                    for row, folder, ok in zip(pending, folders, results)
                    if ok
                ]

                if succeeded:
                    await install(
                        [row.dependency for row, _ in succeeded],
                        [folder for row, folder in succeeded],
                        [row.set_status for row, _ in succeeded],
                    )

        rows = self.query(DependencyRow)
        if all(row.dependency.status == Status.DONE for row in rows):
            self.border_title = r"\[   finished installing   ]"
            await asyncio.sleep(1)

            self.app.switch_screen(HostScreen())
        else:
            self.border_title = r"\[   installation failed   ]"
