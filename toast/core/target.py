import ipaddress
import re


def parse_target(target: str) -> str | None:
    if target.strip().startswith("-"):
        return None

    target = target.lower().strip()

    try:
        ipaddress.ip_address(target)
        return target
    except ValueError:
        pass

    try:
        ipaddress.ip_network(target, strict=False)
        return target
    except ValueError:
        pass

    check = re.match(r"^[a-z0-9\.\-]+$", target)
    if check:
        return target

    return None
