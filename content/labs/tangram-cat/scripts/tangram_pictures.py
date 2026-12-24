"""Draw the three measured tangram shapes for the comparison panel.

Purpose: Show that the same seven pieces make all three shapes, and where each height starts and ends.
Scope: Coordinates in out/geometry.json refer to the lower left of the assembled shapes in centimetres.
    All three shapes share one scale and stand on the paper strip that the ruler starts from. The
    drawings are visual references, so no part of the printed page is used as a cutting template.
Usage: The builder runs this script in a temporary copy of the lab before typesetting.
Outputs: Write shapes.svg in drawings/generated/ inside that copy. The editable opening image is kept separately.
Failure: Missing dimensions and file errors propagate to the builder.
Used by: The comparison panel in both editions of the Tangram cat card.
"""

import json
from pathlib import Path

OUTLINES = {
    "back": "#0B5A55",
    "chest": "#1F4E86",
    "haunch": "#4B2F78",
    "head": "#8A5A12",
    "left_ear": "#9C2F22",
    "right_ear": "#9C2F22",
    "tail": "#8C1F3A",
}
PAPER_Y = 18.4


def _pieces(parts, colours):
    """Reflect the upright model onto the page, preserving shared cut edges."""
    drawing = ""
    for name, points in parts.items():
        vertices = " ".join(f"{x},{-y}" for x, y in points)
        drawing += f'<polygon points="{vertices}" fill="{colours[name]}" stroke="{OUTLINES[name]}"/>\n'
    return drawing


def _shape(parts, colours, x):
    """Stand one shape on its strip of paper and mark the height beside it."""
    rows = [y for points in parts.values() for _, y in points]
    bottom, height = min(rows), max(rows) - min(rows)
    width = max(px for points in parts.values() for px, _ in points)
    top = PAPER_Y - height
    return (
        f'<rect x="{x - 3}" y="{PAPER_Y}" width="{width + 3.6}" height="1.4" fill="#FFFFFF" stroke="#4A6273" stroke-width=".14"/>\n'
        f'<g transform="translate({x},{PAPER_Y + bottom})">\n{_pieces(parts, colours)}</g>\n'
        f'<path d="M{x - 1.5},{top + 1}V{PAPER_Y - 1}" stroke="#1C62A4" stroke-width=".3"/>\n'
        f'<path d="M{x - 1.5},{top}l-.7,1.5h1.4z M{x - 1.5},{PAPER_Y}l-.7,-1.5h1.4z" fill="#1C62A4"/>\n'
    )


def _diagram(d):
    """Place both cats and the square at one scale, in the order in which the child measures them."""
    lowered = d["cat"] | {"tail": d["lowered_tail"]}
    shapes = [(3.3, d["cat"]), (26.5, lowered), (49.7, d["square"])]
    return "".join(_shape(parts, d["colours"], x) for x, parts in shapes)


if __name__ == "__main__":
    data = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    folder = Path("drawings/generated")
    folder.mkdir(parents=True, exist_ok=True)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="650" height="200" '
        f'viewBox="0 0 65 20" stroke-width=".22" stroke-linejoin="round">{_diagram(data)}</svg>'
    )
    (folder / "shapes.svg").write_text(svg, encoding="utf-8")
