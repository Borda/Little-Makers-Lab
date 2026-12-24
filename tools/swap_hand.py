"""Exchange one hand in a finished drawing for the pose that fits the thing.

Usage: swap_hand.py <lab>/<drawing>                           list every hand with its number, place and line
       swap_hand.py <lab>/<drawing> <n> <pose> [option] ...   exchange hand n
Poses: any single hand, such as span, push or press; grip, grab or edge, where the thing lies between two layers;
       none to remove the hand; move to shift or turn hand n and its second layer
Options: at=x,y scale=s turn=r flip=0|1   keep the old value when missing
         under=<line>   line of the first element of the held thing, needed for grip, grab and edge
"""

import re
import sys

import artwork
from drawing import place

FRONT = {"grip": "grip-fingers", "grab": "grab-front", "edge": "edge-front"}
LAYERED = {*FRONT, *FRONT.values(), "write", "write-front"}
HAND = re.compile(
    r'[ \t]*<g data-symbol="hands/([a-z-]+)" transform="([^"]*)">.*?<!-- end hands/\1 -->\s*</g>\n?', re.DOTALL
)
NUMBER = r"\s*(-?[\d.]+)"
SPOT = re.compile(
    rf"translate\({NUMBER}(?:[ ,]+{NUMBER})\s*\)(?:\s*rotate\({NUMBER}\s*\))?"
    rf"(?:\s*scale\({NUMBER}(?:[ ,]+{NUMBER})?\s*\))?\s*"
)


def read(transform: str) -> tuple[float, float, float, float, bool]:
    """Split a placement into point, turn, size and mirror."""
    if not (found := SPOT.fullmatch(transform)):
        raise ValueError(f"Cannot read the placement {transform}")
    x, y, turn, wide = float(found[1]), float(found[2]), float(found[3] or 0), float(found[4] or 1)
    high = float(found[5] or wide)
    if high < 0:
        raise ValueError(f"The hand is turned over: {transform}")
    return x, y, turn, high, wide < 0


def layer(pose: str, where: str) -> str:
    """Write one empty shared hand."""
    return f'<g data-symbol="hands/{pose}" transform="{where}">\n<!-- end hands/{pose} -->\n</g>\n'


def swapped(source: str, number: int, pose: str, options: dict[str, str]) -> str:
    """Return the drawing with one hand exchanged."""
    found = list(HAND.finditer(source))
    if not 1 <= number <= len(found):
        raise ValueError(f"The drawing has {len(found)} hands")
    old = found[number - 1]
    x, y, turn, size, flip = read(old[2])
    x, y = map(float, options.get("at", f"{x},{y}").split(","))
    turn, size = float(options.get("turn", turn)), float(options.get("scale", size))
    where = place(x, y, turn, size, bool(int(options.get("flip", flip))))
    before, after = source[: old.start()], source[old.end() :]
    if pose == "move":
        both = source.replace(f'transform="{old[2]}"', f'transform="{where}"')
        return artwork.synced(both if old[1] in LAYERED else before + layer(old[1], where) + after)
    if old[1] in LAYERED:
        raise ValueError(f"Hand {number} is {old[1]}, one of two layers. Use move or edit the file")
    if pose == "none":
        return before + after
    if pose not in FRONT:
        return artwork.synced(before + layer(pose, where) + after)
    if "under" not in options:
        raise ValueError(f"{pose} needs under=<first line of the held thing>")
    start = sum(len(row) for row in source.splitlines(keepends=True)[: int(options["under"]) - 1])
    thing = source[start : old.start()]
    if start > old.start() or thing.count("<g") != thing.count("</g>"):
        raise ValueError("under= must name a line before the hand, in the same group as the hand")
    return artwork.synced(source[:start] + layer(pose, where) + thing + layer(FRONT[pose], where) + after)


def main() -> None:
    """List the hands or exchange one."""
    if len(sys.argv) < 2 or len(sys.argv) == 3:
        sys.exit(__doc__)
    lab, name = sys.argv[1].split("/")
    path = artwork.LABS / lab / "drawings" / f"{name}.svg"
    source = path.read_text(encoding="utf-8")
    if len(sys.argv) == 2:
        for number, hand in enumerate(HAND.finditer(source), 1):
            print(number, hand[1], hand[2], "line", source[: hand.start()].count("\n") + 1)
        return
    options = dict(option.split("=") for option in sys.argv[4:])
    path.write_text(swapped(source, int(sys.argv[2]), sys.argv[3], options), encoding="utf-8")


if __name__ == "__main__":
    main()
