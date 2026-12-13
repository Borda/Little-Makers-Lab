"""Draw the folded shelf and the three comparison poses.

Purpose: Show the arrangement of the carton, equal arms and folded cardstock shelf in both printed editions.
Scope: Read nominal centimetres from the isolated lab's out/geometry.json. Use the same hinge coordinates as
    the Blender model. The cover is an oblique construction view. The side views keep the carton fixed and
    show where to place the ruler when comparing the front and back edges above the same table.
Usage: The shared builder runs this script in a prepared copy of sliding-shelf.
Outputs: Write the opening and comparison SVGs into drawings/generated/.
Failure: Unusable dimensions or an unwritable destination stop drawing generation.
Used by: Standalone, chapter and book typesetting of the swing-out shelf comparison card.
"""

import json
from pathlib import Path

from sliding_shelf import pose

INK = "#26374A"
BOX = "#DDB483"
DECK = "#1571AD"
UPPER = "#187B58"
LOWER = "#DC6D31"
TAPE = "#F5D87D"


def _svg(name, width, height, body):
    """Write an SVG with matching view and physical coordinate dimensions."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm"'
        f' viewBox="0 0 {width} {height}" stroke="{INK}" stroke-width="1" stroke-linejoin="round">'
        f"{body}</svg>\n"
    )
    Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")


def _cover(d):
    """Show the deck fold and the two wide arms with their tape patches."""
    pull = d["positions"][1]
    _, bottom = pose(d, pull)
    length, height = d["box_depth"], d["box_height"]
    side, arm = d["box_width"] / 2, d["arm_width"] / 2
    deck, back = d["shelf_depth"], d["shelf_back"]
    top = bottom + back

    def face(points, colour):
        """Project one model face to an oblique view."""
        projected = " ".join(
            f"{113 + x * 6.0 + y * 4.0:.2f},{99 - z * 4.8 - y * 0.75 + x * 0.4:.2f}" for x, y, z in points
        )
        return f'<polygon points="{projected}" fill="{colour}"/>'

    body = face([(-length, -side, 0), (0, -side, 0), (0, -side, height), (-length, -side, height)], BOX)
    body += face([(0, -side, 0), (0, side, 0), (0, side, height), (0, -side, height)], "#BD8C5D")
    body += face([(-length, -side, height), (0, -side, height), (0, side, height), (-length, side, height)], "#F1CFA3")
    body += face([(-8, -side, 0), (-4, -side, 0), (-4, -side - 0.9, 0), (-8, -side - 0.9, 0)], TAPE)
    body += face([(-8, -side, 0), (-4, -side, 0), (-4, -side, 1.1), (-8, -side, 1.1)], TAPE)
    for fixed, moving, colour in zip(d["fixed_hinges"], d["moving_hinges"], (LOWER, UPPER)):
        z = bottom + moving
        body += face([(0, -arm, fixed), (pull, -arm, z), (pull, arm, z), (0, arm, fixed)], colour)
        for start, end in [(0, 0.17), (0.83, 1)]:
            x1, x2 = start * pull, end * pull
            z1, z2 = fixed + start * (z - fixed), fixed + end * (z - fixed)
            body += face([(x1, -arm, z1), (x2, -arm, z2), (x2, arm, z2), (x1, arm, z1)], TAPE)
    body += face([(pull, -arm, bottom), (pull, arm, bottom), (pull, arm, top), (pull, -arm, top)], "#0C5486")
    body += face([(pull, -arm, top), (pull + deck, -arm, top), (pull + deck, arm, top), (pull, arm, top)], DECK)
    _svg("cover", 210, 111, body)


def _comparison(d):
    """Show the same joined mechanism from the side at all three spacings."""
    body = ""
    for i, pull in enumerate(d["positions"]):
        _, bottom = pose(d, pull)
        top = bottom + d["shelf_back"] + d["board"]
        scale = 2.62
        depth = d["box_depth"] * scale
        box_face = 35.5
        deck = d["shelf_depth"] * scale
        moving_face = box_face + pull * scale
        table = 54
        high = table - top * scale
        low = table - bottom * scale
        body += f'<g transform="translate({i * 86} 0)">'
        body += f'<path d="M1 {table} H82" stroke="#8D98A4"/>'
        body += (
            f'<rect x="{box_face - depth}" y="{table - d["box_height"] * scale}" width="{depth}" '
            f'height="{d["box_height"] * scale}" rx="1" fill="{BOX}"/>'
        )
        for fixed, moving, colour in zip(d["fixed_hinges"], d["moving_hinges"], (LOWER, UPPER)):
            fz, mz = table - fixed * scale, table - (bottom + moving) * scale
            body += (
                f'<path d="M{box_face} {fz} L{moving_face} {mz}" stroke="{colour}" stroke-width="2.5"/>'
                f'<circle cx="{box_face}" cy="{fz}" r="1.25" fill="{TAPE}"/>'
                f'<circle cx="{moving_face}" cy="{mz}" r="1.25" fill="{TAPE}"/>'
            )
        front = moving_face + deck
        body += f'<path d="M{moving_face} {low} V{high} H{front}" fill="none" stroke="{DECK}" stroke-width="2.3"/>'
        body += (
            f'<path d="M{moving_face} {low + 1.5} V{table} M{front} {high + 2} V{table}" fill="none"'
            f' stroke="{DECK}" stroke-dasharray="2 2"/>'
            f'<path d="M{box_face} {table + 3} H{moving_face} m0-2v4 M{box_face} {table + 1} v4" stroke="{DECK}"/>'
            f'<text x="42" y="75" text-anchor="middle" fill="{DECK}" stroke="none"'
            f' font-family="Noto Sans, sans-serif" font-weight="bold" font-size="16">{pull:g} cm</text></g>'
        )
    _svg("positions", 258, 79, body)


if __name__ == "__main__":
    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    data = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    _cover(data)
    _comparison(data)
