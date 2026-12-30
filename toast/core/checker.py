from importlib.util import find_spec
from shutil import which

from ..core.models import Dependency


def is_installed(dependency: Dependency) -> bool:
    if dependency.binary:
        return True if which(dependency.binary) else False

    return True if find_spec(dependency.import_name) else False
