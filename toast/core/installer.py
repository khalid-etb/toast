import asyncio
import sys
from collections import deque

from .models import Dependency, Status


def _spec(dependency: Dependency):
    return (
        f"{dependency.package}=={dependency.pin}"
        if dependency.pin
        else dependency.package
    )


async def download(dependency: Dependency, folder: str, on_update) -> bool:
    on_update(Status.DOWNLOADING, 0)

    download_process = await asyncio.create_subprocess_exec(
        sys.executable,
        "-m",
        "pip",
        "download",
        "--progress-bar",
        "raw",
        "--no-cache-dir",
        "-d",
        folder,
        _spec(dependency),
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.STDOUT,
    )

    async for line in download_process.stdout:
        line = line.decode().split()

        if line and line[0] == "Progress":
            x = int(line[1])
            y = int(line[3])

            if y > 0:
                on_update(Status.DOWNLOADING, x * 100 // y)

    code = await download_process.wait()

    if code != 0:
        on_update(Status.FAILED)

    return code == 0


async def install(dependencies: list[str], folders: list[str], callbacks: list) -> bool:
    for callback in callbacks:
        callback(Status.INSTALLING)

    args = [sys.executable, "-m", "pip", "install"]

    for folder in folders:
        args += ["--find-links", folder]

    args += [_spec(d) for d in dependencies]

    install_process = await asyncio.create_subprocess_exec(
        *args, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT
    )

    tail = deque(maxlen=5)

    async for line in install_process.stdout:
        tail.append(line.decode().strip())

    code = await install_process.wait()
    ok = code == 0

    status = Status.DONE if ok else Status.FAILED

    for callback in callbacks:
        callback(status)

    return ok
