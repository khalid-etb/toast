from ..core.models import Dependency

DEPENDENCIES = [
    Dependency("python-nmap", "python-nmap", "nmap", pin="0.7.1"),
    Dependency("requests", "requests", "requests"),
    Dependency("nmap", "nmap", "nmap", binary="nmap"),
]
