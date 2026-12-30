from pathlib import Path

from rich.text import Text
from textual.widgets import Static

BANNER = (Path(__file__).parent.parent / "assets" / "banner.txt").read_text(
    encoding="utf-8"
)

COLORS = {
    "d": "#8b4a1c",
    "l": "#a8602a",
    "s": "#5c2e0e",
    "b": "#f5d08a",
    "p": "#f4979c",
    "k": "#1a1a1a",
}


class Banner(Static):
    def __init__(self) -> None:

        text = Text()

        for line in BANNER.splitlines():
            for ch in line:
                if ch in COLORS:
                    text.append("█", style=COLORS[ch])
                else:
                    text.append(ch)
            text.append("\n")

        super().__init__(text, markup=False)
