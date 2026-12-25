"""Build a tabletop sundial on a box lid with the pencil point buried in modelling clay below the dial.

Purpose: Let the family see an upright pencil, the first traced shadow, its zero dot and a guess cross on one sheet.
Scope: Work in centimetres from the isolated lab's out/geometry.json. The light illustrates the start of the
    test. Later marks are only checked for room on the sheet, with no geographic or time model.
Usage: Run make model pencil-sundial or make render pencil-sundial at the repository root.
Outputs: Add the table, lid, support, paper, pencil, clay, markings and directional light to the shared studio scene.
Failure: Reject parts that do not touch, a pencil that misses either support and marks outside the usable page
    before the studio saves the scene. Blender and input failures propagate to the build.
Used by: tools/studio.py when preparing the illustrated pencil sundial.
"""

from itertools import combinations
from math import atan, atan2, degrees, dist, isclose, pi

import bpy
from geometry import mesh_bounds
from mathutils import Vector
from studio import box, dimensions, material


def _check_support(d, parts):
    """Check that lid, clay and strip hold the pencil at two heights."""
    (top, clay, strip), pencil = parts
    (cx0, cx1), (cy0, cy1), (floor, crown) = mesh_bounds(clay)
    lid, plate = mesh_bounds(top), mesh_bounds(strip)
    point, shaft, _, eraser = map(mesh_bounds, pencil)
    for name, actual, expected in (
        ("strip on the table", plate[2][0], 0),
        ("clay on the strip", floor, plate[2][1]),
        ("clay under the lid", crown, lid[2][0]),
        ("point on the strip", point[2][0], plate[2][1]),
        ("lid height", lid[2][1], d["lid"][2]),
        ("pencil length", eraser[2][1] - point[2][0], d["pencil_length"]),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"Sundial fit: {name} measured {actual:g} cm, expected {expected:g} cm")
    if not shaft[2][0] < lid[2][0]:
        raise ValueError("The full width of the pencil must pass through the lid")
    cover = min(shaft[0][0] - cx0, cx1 - shaft[0][1], shaft[1][0] - cy0, cy1 - shaft[1][1])
    if cover < 1:
        raise ValueError("Leave at least 1 cm of clay on every side of the pencil")
    if not (plate[0][0] < cx0 and cx1 < plate[0][1]):
        raise ValueError("The strip must cover the clay")
    gap = d["lid"][1] - 2 * d["lid_wall"] - d["strip"][1]
    if not 0 < gap / 2 < 1:
        raise ValueError("The strip must fit between the rims with a gap the tape can bridge")
    ball, pressed = pi * d["clay_ball"] ** 3 / 6, pi * d["clay_radius"] ** 2 * (crown - floor)
    if not 0.95 < pressed / ball < 1.05:
        raise ValueError(f"The ball holds {ball:.1f} cm3 and the pressed clay {pressed:.1f} cm3")
    span = lid[2][1] - floor
    lean = degrees(atan(0.05 / span))
    print(
        f"Supports {span:g} cm apart, clay at least {cover:.2f} cm round the pencil, strip gap {gap / 2:g} cm each side"
    )
    print(f"0.5 mm of play in the lid leans the pencil by {lean:.1f} degrees")


def _check_dial(d, sheet, pencil, dot):
    """Check the visible pencil and the clearance for the entire trail on the paper."""
    (left, right), (front, back), (base, paper) = mesh_bounds(sheet)
    shaft, height = mesh_bounds(pencil[1]), mesh_bounds(pencil[3])[2][1] - paper
    if not isclose(base, d["lid"][2], abs_tol=0.00001):
        raise ValueError("The paper must lie on the lid")
    if not (right - left < d["lid"][0] and back - front < d["lid"][1]):
        raise ValueError("The paper must fit on the lid")
    if not isclose((shaft[0][0] + shaft[0][1]) / 2 - left, d["pencil_from_edge"], abs_tol=0.001):
        raise ValueError("The pencil must stand at the marked distance from the edge")
    (a, b), (c, e), (bottom, _) = mesh_bounds(dot)
    if not isclose(bottom, paper, abs_tol=0.00001):
        raise ValueError("The zero dot must lie on the paper")
    if dist(((a + b) / 2, (c + e) / 2), d["marks"][0]) > 0.001:
        raise ValueError("The zero dot must sit at the tip of the first shadow")
    half = (b - a) / 2
    for x, y in (*d["marks"], d["guess"]):
        if not (shaft[0][1] < x - half < x + half < right and front < y - half < y + half < back):
            raise ValueError("Each mark must lie on the exposed paper")
    if len(d["marks"]) != 4 or any(dist(p, q) <= 0.3 for p, q in combinations(d["marks"], 2)):
        raise ValueError("Leave room for the starting dot and three separate readings")
    room = right - (shaft[0][0] + shaft[0][1]) / 2
    print(f"Dial {right - left:g} x {back - front:g} cm, pencil {height:.2f} cm above it")
    print(f"The shadow fits the longer side while the Sun is more than {degrees(atan(height / room)):.0f} degrees high")
    print("Example distances from zero (cm):", [round(dist(d["marks"][0], xy), 3) for xy in d["marks"][1:]])


def _cylinder(name, centre, r, depth, colour, sides=48):
    """Give each round part its own material and an editable local origin."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=r, depth=depth, location=centre)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(colour)
    return part


def _base(d, tape):
    """Stand the lid on its rims over the clay and the strip that closes it."""
    length, width, height = d["lid"]
    wall = d["lid_wall"]
    card = material("Cardboard", (0.62, 0.4, 0.2), (9, 9, 30), 0.02)
    inner = height - wall
    top = box("Lid top", (0, 0, height - wall / 2), (length, width, wall), card, 0)
    for side in (-1, 1):
        box("Lid long rim", (0, side * (width - wall) / 2, inner / 2), (length, wall, inner), card, 0)
        box("Lid short rim", (side * (length - wall) / 2, 0, inner / 2), (wall, width - 2 * wall, inner), card, 0)
    x = -length / 2 + wall + d["clay_from_rim"]
    wide, long, thick = d["strip"]
    strip = box("Support strip", (x, 0, thick / 2), (wide, long, thick), card, 0)
    blue = material("Soft clay", (0.02, 0.25, 0.72), (8, 8, 8), 0.055)
    clay = _cylinder("Clay", (x, 0, (thick + inner) / 2), d["clay_radius"], inner - thick, blue)
    # Hold the lid on the table: down each short side and out on the table.
    size, broad, thin = d["tape"]
    reach = size - 1.8
    for side, y in ((-1, 2), (1, -4)):
        edge = side * length / 2
        box("Side tape", (edge + side * thin / 2, y, 0.9), (thin, broad, 1.8), tape, 0)
        box("Table tape", (edge + side * reach / 2, y, thin / 2), (reach, broad, thin), tape, 0)
    return top, clay, strip


def _pencil(d, x, low):
    """Stand the pencil on its point."""
    radius, height = d["pencil_radius"], d["pencil_length"]
    yellow = material("Marigold lacquer", (1, 0.45, 0.008), (6, 6, 1), 0.005)
    silver = material("Ferrule", (0.44, 0.53, 0.64), (1, 1, 20), 0.01, 0.28)
    pink = material("Eraser", (0.84, 0.06, 0.12), (15, 15, 15), 0.02)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0, radius2=radius, depth=1, location=(x, 0, low + 0.5))
    point = bpy.context.object
    point.name = "Buried point"
    top = low + height
    return [
        point,
        _cylinder("Pencil", (x, 0, low + height / 2), radius, height - 2, yellow, 6),
        _cylinder("Ferrule", (x, 0, top - 0.7), radius, 0.6, silver),
        _cylinder("Eraser", (x, 0, top - 0.2), radius, 0.4, pink),
    ]


def _markings(d, x, z):
    """Draw the traced start, dot 0 and the guess.

    The later dots stay hidden, because they are the child's result.
    """
    ink = material("Teal ink", (0.003, 0.1, 0.09), (12, 12, 12), 0.005)
    end, offset = d["marks"][0]
    dot = _cylinder("Dot", (end, offset, z + 0.006), 0.25, 0.012, ink)
    bpy.ops.mesh.primitive_torus_add(location=(end, offset + 1.3, z + 0.004), major_radius=0.55, minor_radius=0.12)
    zero = bpy.context.object
    zero.name = "Written zero"
    zero.scale = (0.75, 1.1, 0.03)
    zero.data.materials.append(ink)
    for turn in (-1, 1):
        stroke = box("Guess cross", (*d["guess"], z + 0.002), (1.7, 0.16, 0.004), ink, 0)
        stroke.rotation_euler.z = turn * pi / 4
    radius = d["pencil_radius"]
    angle = atan2(offset, end - x)
    span = dist((x, 0), (end, offset))
    for side in (-1, 1):
        centre = ((x + end) / 2, offset / 2 + side * radius, z + 0.002)
        line = box("Trace", centre, (span, 0.1, 0.004), ink, 0)
        line.rotation_euler.z = angle
    box("Trace end", (end, offset, z + 0.002), (0.065, radius * 2, 0.004), ink, 0)
    return dot


def assemble() -> None:
    """Place the pencil near a short edge and light the first shadow along the sheet."""
    d = dimensions()
    length, width, thin = d["paper"]
    x = -length / 2 + d["pencil_from_edge"]
    z = d["lid"][2] + thin
    table = material("Teal wood", (0.014, 0.15, 0.21), (0.12, 4, 3), 0.025)
    paper = material("Warm white", (0.92, 0.91, 0.84), (22, 22, 22), 0.005)
    tape = material("Masking tape", (1, 0.67, 0.08), (5, 6, 6), 0.01)
    box("Desk", (0, 0, -1), (120, 110, 2), table, 0.1)
    base = _base(d, tape)
    sheet = box("A4", (0, 0, z - thin / 2), d["paper"], paper, 0)
    for side in (-1, 1):
        box("Dial tape", (side * length / 2, side * width / 3, z + d["tape"][2] / 2), (3.2, *d["tape"][1:]), tape, 0)
    pencil = _pencil(d, x, d["strip"][2])
    dot = _markings(d, x, z)
    _check_support(d, (base, pencil))
    _check_dial(d, sheet, pencil, dot)

    end, offset = d["marks"][0]
    height = mesh_bounds(pencil[3])[2][1] - z
    bpy.ops.object.light_add(type="SUN", location=(x - 20, 0, 12))
    sun = bpy.context.object
    sun.rotation_euler = Vector((end - x - d["pencil_radius"], offset, -height)).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 5
    sun.data.angle = 0.009
