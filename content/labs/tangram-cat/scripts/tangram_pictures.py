"""Draw the three measured tangram shapes for the comparison panel.

Purpose: Let a child transfer the cut lines using a grid and distinguish the two tail positions at a glance.
Scope: Coordinates in out/geometry.json refer to the lower left of the assembled shapes in centimetres.
    The two cats share one scale and the square is shown larger for copying its grid. The drawings are
    visual references, so no part of the printed page is used as a cutting template.
Usage: The builder runs this script in a temporary copy of the lab before typesetting.
Outputs: Write shapes.svg in drawings/generated/ inside that copy. The editable opening image is kept separately.
Failure: Missing dimensions and file errors propagate to the builder.
Used by: The comparison panel in both editions of the Tangram cat card.
"""

import json
from pathlib import Path


def _pieces(parts, colours, stroke):
    """Reflect the upright model onto the page, preserving shared cut edges."""
    drawing = ""
    for name, points in parts.items():
        vertices = " ".join(f"{x},{-y}" for x, y in points)
        drawing += f'<polygon points="{vertices}" fill="{colours[name]}" stroke="{stroke}"/>'
    return drawing


def _diagram(d):
    """Use heavy red cuts over a much lighter construction grid and show how to measure both heights."""
    drawing = '<g transform="translate(24,18) scale(1.4)" stroke-width=".32">'
    drawing += _pieces(d["square"], dict.fromkeys(d["square"], "#fff9ec"), "#bc3b25")
    for n in range(1, 4):
        offset = n * d["cell"]
        drawing += f'<path d="M{offset},0v-12 M0,-{offset}h12" stroke="#688196" stroke-width=".09"/>'
    drawing += "</g>"
    for x, y, tail in [(4, 17, d["cat"]["tail"]), (46, 16, d["lowered_tail"])]:
        parts = d["cat"] | {"tail": tail}
        bottom = -min(py for points in parts.values() for _, py in points)
        drawing += f'<g transform="translate({x},{y})">'
        drawing += _pieces(parts, d["colours"], "#153449")
        drawing += (
            f'<path d="M-.4,-15h-3 M-3.4,{bottom}H{min(px for points in parts.values() for px, py in points if -py == bottom)}" '
            'stroke="#1c62a4" stroke-width=".12" stroke-dasharray=".65 .4"/>'
            f'<path d="M-2,-15V{bottom}" stroke="#1c62a4"/>'
            f'<path d="M-2,-15l-.7,1.5h1.4z M-2,{bottom}l-.7,-1.5h1.4z" fill="#1c62a4"/>'
            "</g>"
        )
    return drawing


if __name__ == "__main__":
    data = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    folder = Path("drawings/generated")
    folder.mkdir(parents=True, exist_ok=True)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="650" height="200" '
        f'viewBox="0 0 65 20" stroke-width=".22" stroke-linejoin="round">{_diagram(data)}</svg>'
    )
    (folder / "shapes.svg").write_text(svg, encoding="utf-8")
