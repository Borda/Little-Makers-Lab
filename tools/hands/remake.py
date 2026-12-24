"""Make the shared hands and scissors again from the CC0 model of the MakeHuman project.

Usage: remake.py <model folder> [--write] [pose ...]   Compares the result with content/guide/, or replaces it with --write.
README.md beside this file says where the model comes from.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build import blender_executable

GUIDE = ROOT / "content/guide"
RED, CORAL, DEEP, LIGHT, STEEL, GREY = "#9C2F22", "#F57D66", "#D95B46", "#FF9C8C", "#D2E6F3", "#4A6273"
OUTER, INNER, UPPER, LOWER = 13.2, 8.4, 15.6, 48.4  # Radius and height of the two loops, which stand at 16.5.
# The cutting edge runs straight from the pivot to the tip. Only the back of the blade curves.
BLADE = (
    "M-9 -4H38.5Q38.8 -1.8 35.500 -.6Q26 3.200 14 4.500H-9Z",
    "M -9 4H 38.5Q 38.8 1.8 35.5 0.6Q 26 -3.2 14 -4.5H -9Z",
)
BACK = (
    "M0 3.6H13.8Q26 2.400 35 -.9L38 -2.600Q26 .4 14 1.200H0Z",
    "M 0 -3.6H 13.8Q 26 -2.4 35 0.9L 38 2.6Q 26 -0.4 14 -1.2H 0Z",
)
SHANK = (
    "M-17.6 -7.5L-12 -6Q-7.6 -6 -7.6 -0.8Q-7.6 4.4 -12 4.4L-17.6 2.9Z",
    "M -17.6 7.5L -12 6Q -7.6 6 -7.6 0.8Q -7.6 -4.4 -12 -4.4L -17.6 -2.9Z",
)
SLEEVE = (
    "M-19.4 -6.2L-12 -4.3Q-9.3 -4.3 -9.3 -0.8Q-9.3 2.7 -12 2.7L-19.4 0.8Z",
    "M -19.4 6.2L -12 4.3Q -9.3 4.3 -9.3 0.8Q -9.3 -2.7 -12 -2.7L -19.4 -0.8Z",
)


def ring(y: float, radius: float, sweep: int) -> str:
    """Draw one circle of a loop as two arcs."""
    left, right = 16.5 - radius, 16.5 + radius
    return f"M{left:g} {y}A{radius} {radius} 0 1 {sweep} {right:g} {y}A{radius} {radius} 0 1 {sweep} {left:g} {y}Z"


def shine(y: float) -> str:
    """Draw the highlight of a loop."""
    arc = f"M{16.5 - 10.7:g} {y - 1.7:g}A10.8 10.8 0 0 1 {16.5 - 5.4:g} {y - 9.3:g}"
    return f'<path fill="none" d="{arc}" stroke="{LIGHT}" stroke-width="1.8"/>'


def scissors() -> list[str]:
    """Draw both blades with their handles and the pivot."""
    rows = []
    for k, (y, angle) in enumerate(((UPPER, 24), (LOWER, -24))):
        turn = f'transform="translate(41 32) rotate({angle})"'
        shade = f"M{16.5 + 7.2:g} {y + 8.2:g}A10.9 10.9 0 0 1 {16.5 - 5:g} {y + 9.7:g}"
        loop = ring(y, OUTER, 0) + ring(y, INNER, 1)
        rows += [
            "<g>",
            f'  <path d="{BLADE[k]}" fill="{STEEL}" stroke="{GREY}" stroke-width="1.7" {turn}/>',
            f'  <path d="{BACK[k]}" fill="#A9C4D6" {turn}/>',
            f'  <path d="{SHANK[k]}" fill="{RED}" {turn}/>',
            f'  <path d="{loop}" fill="{CORAL}" stroke="{RED}" stroke-width="1.7"/>',
            f'  <path d="{SLEEVE[k]}" fill="{CORAL}" {turn}/>',
            f'  <path fill="none" d="{shade}" stroke="{DEEP}" stroke-width="2"/>',
            f"  {shine(y)}",
            "</g>",
        ]
    return [*rows, '<circle cx="41" cy="32" r="3.2" fill="#FAC151" stroke="#8A5A12" stroke-width="1.7"/>']


def picture(box: str, anchor: str, title: str, rows: list[str]) -> str:
    """Write the file of a symbol."""
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" data-anchor="{anchor}" '
    head += 'fill="none" stroke-linecap="round" stroke-linejoin="round">'
    return "\n".join([head, f"  <title>{title}</title>", *("  " + row for row in rows), "</svg>", ""])


def cutting(hand: str) -> str:
    """Pass the thumb through the upper loop: the near half of the loop lies over it, the far half behind."""
    body = [row.strip() for row in hand.split("</title>\n")[1].replace("</svg>", "").strip().splitlines()]
    y, out, inner = UPPER, f"A{OUTER} {OUTER} 0 0 0", f"A{INNER} {INNER} 0 0 1"
    top, bottom, low, high = (f"16.5 {y + d:g}" for d in (-OUTER, OUTER, INNER, -INNER))
    rows = [
        *scissors(),
        '<g transform="translate(16.5 15.6) scale(1.22) rotate(38) translate(-57 -25)">',
        *("  " + row for row in body),
        "</g>",
        f'<path d="M{top}{out} {bottom}V{y + INNER:g}{inner} {high}Z" fill="{CORAL}"/>',
        f'<path fill="none" d="M{top}{out} {bottom}M{low}{inner} {high}" stroke="{RED}" stroke-width="1.7"/>',
        shine(y),
    ]
    text = picture(
        "0 0 146 82",
        "138 44",
        "Cut with scissors",
        ['<g transform="translate(62 12)">', *("  " + row for row in rows), "</g>"],
    )
    lengths = re.findall(r'data-digits="[^"]+"', hand)[0]
    return text.replace('data-anchor="138 44"', f'data-anchor="138 44" {lengths}')


def finished(name: str, text: str) -> str:
    """Set the contact point of a pose and add what the model cannot hold."""
    if name == "cut":
        return cutting(text)
    if name.startswith("write"):
        return re.sub(r'data-anchor="[^"]*"', 'data-anchor="16 76"', text)
    if name.startswith("edge"):
        # Turn the traced hand so that the arm comes from the right and the thumb lies on top.
        text = re.sub(r'data-anchor="[^"]*"', 'data-anchor="50 50"', text).replace("0 0 100 100", "0 0 130 100")
        head, body = text.split("</title>\n")
        rows = "\n".join("  " + row for row in body.replace("</svg>", "").rstrip("\n").split("\n"))
        turn = "translate(50 50) rotate(40) scale(1 -1) translate(-26 -50)"
        return f'{head}</title>\n  <g transform="{turn}">\n{rows}\n  </g>\n</svg>\n'
    return text


def main() -> None:
    """Trace the poses, finish them and compare or replace the shared symbols."""
    names = [value for value in sys.argv[1:] if value != "--write"]
    if not names:
        sys.exit(__doc__)
    model, wanted = Path(names[0]).resolve(), names[1:]
    with tempfile.TemporaryDirectory() as folder:
        script = Path(__file__).with_name("trace_hand.py")
        command = [
            blender_executable(),
            "--background",
            "--factory-startup",
            "--python-exit-code",
            "1",
            "--python",
            str(script),
        ]
        subprocess.run([*command, "--", str(model), folder, *wanted], check=True, stdout=subprocess.DEVNULL)
        made = {f"hands/{p.stem}": finished(p.stem, p.read_text(encoding="utf-8")) for p in Path(folder).glob("*.svg")}
    if missing := set(wanted) - {name.removeprefix("hands/") for name in made}:
        sys.exit(f"Unknown poses: {', '.join(sorted(missing))}")
    if "hands/cut" in made:
        made["actions/cut"] = picture("0 0 82 64", "76 32", "Scissors", scissors())
    changed = 0
    for name, text in sorted(made.items()):
        path = GUIDE / f"{name}.svg"
        same = path.is_file() and path.read_text(encoding="utf-8") == text
        changed += not same
        print("same" if same else "changed", name)
        if not same and "--write" in sys.argv:
            path.write_text(text, encoding="utf-8")
    sys.exit(bool(changed) and "--write" not in sys.argv)


if __name__ == "__main__":
    main()
