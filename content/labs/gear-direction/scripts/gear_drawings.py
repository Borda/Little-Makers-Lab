"""Draw the gear assembly and tracing sheet from the model's cut profile.

Purpose: Give the child matching tooth outlines from tracing through the two gear arrangements.
Scope: Read nominal centimetres from the isolated lab's out/geometry.json and write language-neutral SVGs
    in millimetres. Derive every tooth and hole from the model. The cut shapes are unchanged by the display
    colours, instructional arrows and viewing angles used in the other drawings.
Usage: The shared builder runs this script in a prepared copy of gear-direction.
Outputs: Write the cutting sheet, cover, construction views, trial diagrams and two fault schematics.
Failure: Missing dimensions, a malformed tooth profile or write errors stop the build.
Used by: Standalone, chapter and book typesetting of the gear-direction lab.
"""

import json
from math import pi
from pathlib import Path

from gear_direction import tooth_outline

INK = "#26374A"
CUT = "#A8312B"
KRAFT = "#F5D29E"
EDGE = "#B47842"
BASE = "#635774"
BLUE = "#1269B0"
GREEN = "#13734E"
ORANGE = "#B94F16"


def _svg(name, width, height, body):
    """Write an SVG whose view coordinates match its millimetre size."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm"'
        f' viewBox="0 0 {width} {height}" stroke="{INK}" stroke-width="1" stroke-linejoin="round">'
        f"{body}</svg>\n"
    )
    Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")


def _label(x, y, value, size=9.5):
    """Give number and part marks explicit centre alignment in both PDF engines."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{BLUE}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{value}</text>'
    )


def _circle(x, y, radius, fill, stroke=INK):
    """Draw a circular paper part or its hole."""
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}"/>'


def _gear(d, x, y, phase=0, mark="", *, cut=False):
    """Place the same outline used by the Blender mesh at an axle centre."""
    points = " ".join(f"{10 * a:.3f},{10 * b:.3f}" for a, b in tooth_outline(d, phase))
    stroke = CUT if cut else INK
    fill = "none" if cut else KRAFT
    shape = (
        f'<g transform="translate({x} {y})" stroke-width="{0.35 if cut else 0.9}">'
        f'<polygon points="{points}" fill="{fill}" stroke="{stroke}"/>'
        f"{_circle(0, 0, 10 * d['bore_radius'], 'none' if cut else '#FBF2D8', stroke)}"
    )
    if mark:
        shape += f'<path d="M0 -19 V-25" stroke="{mark}" stroke-width="4" stroke-linecap="round"/>'
    return shape + "</g>"


def _arrow(turn_x, y):
    """Show the input move without disclosing the direction of the output."""
    return (
        f'<g transform="translate({turn_x} {y})" fill="none" stroke="{BLUE}" stroke-width="2.6">'
        '<path d="M-18 6 C-19 -15 12 -23 20 -4"/>'
        f'<path d="M21 2 L13 -5 L23 -7 Z" fill="{BLUE}" stroke="none"/></g>'
    )


def _draw(d):
    """Draw the parts, measured layout, same face of each gear and two faults."""
    half_tooth = pi / d["teeth"]
    gap = d["centre_spacing"] * 10
    parts = [(49, 79), (130, 79), (49, 158)]
    template = "".join(_gear(d, x, y, cut=True) for x, y in parts)
    for x in (111, 139, 167):
        template += f'<g stroke-width=".35">{_circle(x, 203, 10 * d["support_radius"], "none", CUT)}'
        template += f"{_circle(x, 203, 10 * d['bore_radius'], 'none', CUT)}</g>"
    template += '<rect x="114" y="130" width="50" height="50" fill="none" stroke-width=".35"/>'
    template += _label(139, 157, "5 × 5 cm", 6)
    _svg("template", 210, 297, template)

    # A row reads left to right with the same blue driver in each frame.
    for count, name in [(2, "spacing"), (2, "two"), (3, "three")]:
        width = 90 + (count - 1) * gap
        colours = (BLUE, ORANGE) if count == 2 else (BLUE, GREEN, ORANGE)
        train = "".join(_gear(d, 45 + i * gap, 39, i % 2 * half_tooth, colour) for i, colour in enumerate(colours))
        if name == "spacing":
            train += '<path d="M45 79v10 m0-5h60 m0-5v10" fill="none" stroke="#1269B0"/>'
            train += _label(75, 96, "6 cm")
        else:
            train += _arrow(45, 93)
        _svg(name, width, 108, train)

    # The cover adds thickness and shows the separate stands under the gear plane.
    cover = ""
    for i, colour in enumerate((BLUE, GREEN, ORANGE)):
        x = 43 + i * gap
        cover += f'<path d="M{x - 10} 60h20l5 8v9l-5 5h-20l-5-5v-9z" fill="{BASE}"/>'
        cover += f'<ellipse cx="{x}" cy="60" rx="11" ry="5" fill="{EDGE}"/>'
        cover += f'<g transform="translate(0 26) scale(1 .60)">{_gear(d, x, 47, i % 2 * half_tooth)}</g>'
        cover += f'<g transform="translate(0 23) scale(1 .60)">{_gear(d, x, 47, i % 2 * half_tooth, colour)}</g>'
        cover += f'<path d="M{x - 3} 42v8q3 3 6 0v-8z" fill="#FBF2D8"/>'
        cover += f'<ellipse cx="{x}" cy="42" rx="3" ry="1.45" fill="#C5A675"/>'
    _svg("cover", 206, 108, cover)

    trace = _gear(d, 42, 42, cut=True) + _gear(d, 121, 42, mark=BLUE)
    trace += f'<path d="M71 44h20l-6-5m6 5-6 5" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    trace += _circle(48, 86, 10 * d["support_radius"], "none", CUT)
    trace += _circle(48, 86, 10 * d["bore_radius"], "none", CUT) + _label(22, 90, "3 ×")
    _svg("trace", 164, 100, trace)

    axle = f'<path d="M23 70h40l8 7v15l-8 5H23l-8-5V77z" fill="{BASE}"/>'
    axle += f'<path d="M40 43h6v36q-3 3-6 0z" fill="#FBF2D8"/><ellipse cx="43" cy="43" rx="3" ry="1.5" fill="{EDGE}"/>'
    axle += f'<path d="M35 42v37m-3-37h6m-6 37h6" fill="none" stroke="{BLUE}"/>' + _label(19, 62, "3 cm")
    axle += f'<ellipse cx="109" cy="51" rx="10" ry="4" fill="{EDGE}"/>'
    axle += '<ellipse cx="109" cy="50" rx="3.75" ry="1.6" fill="white"/>'
    axle += f'<g transform="translate(0 16) scale(1 .45)">{_gear(d, 109, 0, mark=BLUE)}</g>'
    axle += f'<path d="M109 26v14m-4-5 4 5 4-5m-4 23v14m-4-5 4 5 4-5" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    axle += f'<path d="M99 81h20l5 5v8H94v-8z" fill="{BASE}"/><path d="M106 78v-7h6v7z" fill="#FBF2D8"/>'
    _svg("axle", 152, 100, axle)

    separated = _gear(d, 40, 37, mark=BLUE) + _gear(d, 124, 37, half_tooth, ORANGE)
    separated += f'<path d="M73 37h18" stroke="{CUT}" stroke-width="3" stroke-dasharray="2 2"/>'
    _svg("gap", 164, 74, separated)

    tilted = '<path d="M2 55h154" fill="none" stroke="#8595A2"/>'
    for x in (42, 116):
        tilted += f'<path d="M{x - 11} 55v-13h22v13z" fill="{BASE}"/>'
        rotation = 0 if x == 42 else 13
        tilted += (
            f'<g transform="rotate({rotation} {x} 43)">'
            f'<rect x="{x - 3}" y="22" width="6" height="22" fill="#FBF2D8"/>'
            f'<path d="M{x - 35} 39h70v4h-70z" fill="{KRAFT}"/>'
            f'<path d="M{x - 10} 43h20v2h-20z" fill="{EDGE}"/></g>'
        )
    tilted += f'<path d="M88 38h62" stroke="{CUT}" stroke-width="1.6" stroke-dasharray="4 2"/>'
    _svg("lean", 160, 62, tilted)


if __name__ == "__main__":
    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    _draw(json.loads(Path("out/geometry.json").read_text(encoding="utf-8")))
