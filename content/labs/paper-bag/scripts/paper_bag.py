"""Model a paper bag held open by a card gate and the ruler that reads its lift.

Purpose: Check that the gate fits the opening and that the bag can rise clear of the ruler.
Scope: Dimensions are centimetres. The bag rests flat behind the gate, as it lies before a puff.
Usage: Run make model paper-bag from the project root.
Outputs: Log the gate fit, test gaps and reading range and leave the floor assembly in the scene.
Failure: Raise an error if the gate, the clearance, a gap or the reading scale does not fit.
Used by: The shared Blender studio for the opening and cover images.
"""

from math import isclose, sqrt

import bpy
from studio import box, dimensions, light, material

RULER = 15


def _sheet(name, vertices, faces, surface, thickness=0.03):
    """Build a thin folded surface with a visible cut edge."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(surface)
    part.modifiers.new("Paper thickness", "SOLIDIFY").thickness = thickness
    return part


def _bag(d, base):
    """Fold the bag with both gussets turned inwards and its bottom on top.

    Return the narrowest width at the opening.
    """
    kraft = material("Brown kraft paper", (0.58, 0.32, 0.13), (11, 17, 18), 0.018)
    inner = material("Inner kraft fold paper", (0.43, 0.20, 0.073), (11, 18, 19), 0.014)
    half, front, back = d["width"] / 2, -d["length"] / 2, d["length"] / 2
    mouth, rest = d["gate"]["height"], d["rest_height"]
    sections = [(front, mouth), (front + d["gate"]["depth"], mouth), (back, rest)]
    vertices, insets = [], []
    for y, height in sections:
        inset = sqrt((d["gusset"] / 2) ** 2 - (height / 2) ** 2)
        insets.append(inset)
        for x, z in (
            (-half, 0),
            (-half, height),
            (inset - half, height / 2),
            (half - inset, height / 2),
            (half, height),
            (half, 0),
        ):
            vertices.append((x, y, base + z))
    quads = lambda a, b: [(k + a, k + b, k + b + 6, k + a + 6) for k in (0, 6)]
    _sheet("Kraft bag", vertices, [*quads(1, 4), *quads(5, 0), (12, 13, 14, 15, 16, 17)], kraft)
    _sheet("Side folds", vertices, [*quads(0, 2), *quads(2, 1), *quads(4, 3), *quads(3, 5)], inner)
    slope = (mouth - rest) / (d["length"] - d["gate"]["depth"])
    fold = back - d["gusset"]
    high = base + rest + 0.06
    corner = d["gusset"] / 2
    _sheet(
        "Folded bottom of the bag",
        [
            (-half, back, high),
            (half, back, high),
            (half - corner, fold, high + slope * d["gusset"]),
            (corner - half, fold, high + slope * d["gusset"]),
        ],
        [(0, 1, 2, 3)],
        kraft,
        0.06,
    )
    return d["width"] - 2 * insets[0]


def _gate(d, front, base):
    """Fold the card strip into two feet, two legs and a top."""
    gate = d["gate"]
    card = material("White card", (0.84, 0.86, 0.86), (12, 12, 12), 0.004)
    wide, tall, foot = gate["width"] / 2, gate["height"] - 0.16, gate["foot"]
    profile = [(-wide - foot, 0), (-wide, 0), (-wide, tall), (wide, tall), (wide, 0), (wide + foot, 0)]
    rows = [(x, y, base + 0.05 + z) for y in (front, front + gate["depth"]) for x, z in profile]
    _sheet("Card gate", rows, [(i, i + 1, i + 7, i + 6) for i in range(5)], card, 0.04)
    return 2 * (wide + foot), foot * 2 + 2 * gate["height"] + gate["width"]


def _ruler(name, center, upright, surface, ink):
    """Lay or stand a ruler whose zero touches the floor or the edge of the bag."""
    x, y, _ = center
    if upright:
        body = box(name, (x + 0.12, y, RULER / 2), (0.24, 2.7, RULER), surface, 0.05)
    else:
        body = box(name, (x, y - 8, 0.12), (2.6, 16, 0.24), surface, 0.05)
    for index in range(1, RULER + 1 - upright):
        long = 1.25 if index % 5 == 0 else 0.65
        if upright:
            box("Ruler mark", (x - 0.004, y - 1.35 + long / 2, index), (0.02, long, 0.06), ink, 0)
        else:
            box("Gap mark", (x + 1.3 - long / 2, y - index, 0.243), (long, 0.06, 0.02), ink, 0)
    return body


def assemble() -> None:
    """Check the gate in the opening, the clear path of the bag and the reading range."""
    d = dimensions()
    half, front, back = d["width"] / 2, -d["length"] / 2, d["length"] / 2
    base = 0.04
    mouth = d["gate"]["height"]
    clear = _bag(d, base)
    span, strip = _gate(d, front, base)

    tape = material("Yellow paper tape", (0.90, 0.55, 0.06), (12, 12, 15), 0.004)
    blue = material("Sky blue plastic ruler", (0.13, 0.42, 0.78), (12, 12, 1), 0.0, 0.42)
    ink = material("Dark ink", (0.02, 0.05, 0.12), (12, 12, 12), 0)
    for side in (-1, 1):
        box("Tape over a foot", (side * (span / 2 - 1.05), front - 0.2, 0.17), (1.5, 4.4, 0.03), tape, 0)
    box("Tape on the upper edge", (0, front + 1.1, base + mouth + 0.06), (4, 2.4, 0.03), tape, 0)
    box("Tape over the edge", (0, front - 0.05, base + mouth - 0.25), (4, 0.03, 0.6), tape, 0)

    face = half + d["ruler_gap"]
    ruler_y = back - 2
    long, deep, tall = d["box"]
    green = material("Green cardboard", (0.24, 0.55, 0.36), (4, 4, 4), 0.006)
    carton = box("Cardboard box", (face + 0.24 + deep / 2, ruler_y + 0.8, tall / 2), (deep, long, tall), green, 0.12)
    upright = _ruler("Upright ruler", (face, ruler_y, 0), True, blue, ink)
    box("Tape across the ruler", (face - 0.03, ruler_y, 12), (0.03, 5.6, 1.4), tape, 0)
    _ruler("Gap ruler", (-half + 1.6, front, 0), False, blue, ink)

    clearance = (upright.location.x - upright.dimensions.x / 2) - half
    if not (
        span < clear
        and isclose(strip, d["width"], abs_tol=0.001)
        and isclose(clearance, d["ruler_gap"], abs_tol=0.001)
        and d["body_height"] < RULER
        and carton.dimensions.z > 12
        and all(0 < gap <= RULER for gap in d["gaps"])
    ):
        raise ValueError("Check the gate in the opening, the free path of the bag and the ruler.")
    print(
        f"Gate strip {strip:.0f} cm, footprint {span:.0f} cm in {clear:.2f} cm between the folds; "
        f"bag to ruler {clearance:.2f} cm; reading range {RULER} cm for a {d['body_height']} cm bag; gaps {d['gaps']} cm"
    )
    surface = material("Pale blue painted wood", (0.42, 0.55, 0.62), (4, 4, 4), 0.005)
    box("Floor", (0, 0, -1), (110, 130, 2), surface, 0.12)
    light((-30, -32, 39), (0, -1, 2), 15500, 25)
    light((27, 21, 33), (0, 0, 3), 9500, 22)
