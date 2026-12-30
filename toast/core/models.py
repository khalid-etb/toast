from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    PENDING = 0
    DOWNLOADING = 1
    INSTALLING = 2
    DONE = 3
    FAILED = 4
    MISSING = 5


@dataclass
class Dependency:
    name: str
    package: str
    import_name: str
    pin: str | None = None
    status: Status = Status.PENDING
    progress: int = 0
    binary: str | None = None
