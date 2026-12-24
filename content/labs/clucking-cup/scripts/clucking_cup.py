"""Lay a paper cup with a string through its base beside a folded damp cloth.

Purpose: Check that the string passes the hole, the knot does not, and the free string is long enough for both pulls.
Scope: Work in centimetres from the prepared geometry. Rubbing, vibration and sound are not simulated.
Usage: Run make model clucking-cup or make render clucking-cup from the repository root.
Outputs: Print measurements and leave the cup, the string, the cloth and the table in the shared studio.
Failure: Raise ValueError for a loose knot, a tight hole, a short string, a lifted cup or a cloth that is too small.
Used by: The studio for the opening of the card and the chapter preview.
"""

from itertools import pairwise
from math import asin, cos, hypot, isclose, sin, tau

import bpy
from geometry import check_length, mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _cup(d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve the cup wall and its raised base with a central hole; Z is the axis and the foot stands at zero."""
    rim, foot, height, wall = d["rim_radius"], d["base_radius"], d["cup_height"], d["cup_wall"]
    floor = d["base_recess"]
    inside = foot + (rim - foot) * floor / height - wall
    profile = [
        (foot, 0),
        (rim, height),
        (rim - wall, height),
        (inside, floor + wall),
        (d["hole_radius"], floor + wall),
        (d["hole_radius"], floor),
        (inside, floor),
        (foot - wall, 0),
    ]
    count, rings = 96, len(profile)
    points = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
    faces = [
        (
            ring * count + i,
            ring * count + (i + 1) % count,
            (ring + 1) % rings * count + (i + 1) % count,
            (ring + 1) % rings * count + i,
        )
        for ring in range(rings)
        for i in range(count)
    ]
    cup = mesh_object("Paper cup", points, faces, finish)
    for face in cup.data.polygons:
        face.use_smooth = True
    cup.modifiers.new("Crisp edges", "EDGE_SPLIT").split_angle = 0.6
    return cup


def _eye(d: dict, side: int, bounds: tuple, ink: bpy.types.Material) -> bpy.types.Object:
    """Wrap a ring between two radii round the cup wall as a felt pen line."""
    rim, foot, height = d["rim_radius"], d["base_radius"], d["cup_height"]
    count = 48
    points = []
    for radius in bounds:
        for i in range(count):
            z = 0.58 * height + radius * sin(tau * i / count)
            wall = foot + (rim - foot) * z / height + 0.012
            angle = (side * 1.25 + radius * cos(tau * i / count)) / wall
            points.append((wall * sin(angle), -wall * cos(angle), z))
    faces = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object("Pen eye", points, faces, ink)


def _strand(points: list, radius: float, finish: bpy.types.Material) -> None:
    """Draw a round string along the given points."""
    curve = bpy.data.curves.new("String", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 5
    trace = curve.splines.new("POLY")
    trace.points.add(len(points) - 1)
    for point, place in zip(trace.points, points, strict=True):
        point.co = (*place, 1)
    strand = bpy.data.objects.new("String", curve)
    bpy.context.collection.objects.link(strand)
    curve.materials.append(finish)


def _free_string(d: dict, hole: Vector) -> list[Vector]:
    """Let the string drop from the hole to the table and run on until its free length is used up."""
    rest = d["string_radius"]
    points = [hole.copy()]
    length, step = 0.0, 0.05
    while length < d["string_free"]:
        x = points[-1].x + step
        run = min(1.0, (x - hole.x) / 6)
        z = rest + (hole.z - rest) * (1 - run * run * (3 - 2 * run))
        points.append(Vector((x, 0.5 * sin((x - hole.x) / 4), z)))
        length = sum((b - a).length for a, b in pairwise(points[-2:])) + length
    return points


def _check_sizes(d: dict) -> float:
    """Compare the hole, the knot, the string and the cloth, and return the length of the long pull."""
    if not d["string_radius"] < d["hole_radius"]:
        raise ValueError("The string must pass through the hole")
    if d["knot_radius"] < 2 * d["hole_radius"]:
        raise ValueError("The knot must be at least twice as wide as the hole")
    if d["string_cut"] - d["string_free"] < 8:
        raise ValueError("Leave at least 8 cm of string for the knot")
    pull = d["string_free"] - d["fist"]
    if pull < 4 * d["short_tug"]:
        raise ValueError("The long pull must be at least four times as long as a short tug")
    if d["cloth_folded"] < d["fist"]:
        raise ValueError("The folded cloth must be at least as long as the fist")
    check_length("Cloth folded in half twice", 2 * d["cloth_folded"], d["cloth_side"])
    return pull


def assemble() -> None:
    """Place the cup on its side, run the string out along the table and check the contacts."""
    d = dimensions()
    pull = _check_sizes(d)
    rim, foot, height = d["rim_radius"], d["base_radius"], d["cup_height"]
    yellow = material("Yellow paper cup", (0.93, 0.62, 0.10), (12, 12, 12), 0.006)
    red = material("Red cotton string", (0.68, 0.06, 0.05), (14, 14, 30), 0.01)
    ink = material("Black ink", (0.015, 0.02, 0.03), (8, 8, 8), 0.001)
    blue = material("Pale blue cotton cloth", (0.38, 0.62, 0.80), (26, 26, 26), 0.02)
    hem = material("White cotton cloth", (0.90, 0.92, 0.94), (26, 26, 26), 0.02)

    cup = _cup(d, yellow)
    parts = [cup]
    for side in (-1, 1):
        parts += [_eye(d, side, (0.78 * d["eye_radius"], d["eye_radius"]), ink), _eye(d, side, (0.001, 0.32), ink)]
    # The mouth points left and the cup rests along its side.
    tilt = asin((rim - foot) / hypot(height, rim - foot))
    pose = Matrix.Translation((0, 0, foot * cos(tilt))) @ Matrix.Rotation(-tau / 4 + tilt, 4, "Y")
    pose = pose @ Matrix.Rotation(0.42, 4, "Z")
    for part in parts:
        part.matrix_world = pose
    bpy.context.view_layer.update()
    for level, name in ((0, "foot"), (height, "rim")):
        ring = [v for v in cup.data.vertices if isclose(v.co.z, level, abs_tol=1e-4)]
        gap = min((cup.matrix_world @ v.co).z for v in ring)
        if abs(gap) > 0.02:
            raise ValueError(f"The {name} must touch the table, gap {gap:.3f} cm")

    hole = pose @ Vector((0, 0, d["base_recess"]))
    knot = pose @ Vector((0, 0, d["base_recess"] + d["cup_wall"] + d["knot_radius"]))
    points = _free_string(d, hole)
    _strand([knot, *points], d["string_radius"], red)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=d["knot_radius"], location=knot)
    bpy.context.object.name = "Knot"
    bpy.context.object.data.materials.append(red)
    free = sum((b - a).length for a, b in pairwise(points))
    if not isclose(free, d["string_free"], abs_tol=0.1):
        raise ValueError(f"Free string: {free:.2f} cm, expected {d['string_free']:g} cm")

    side, layer = d["cloth_folded"], d["cloth_layer"]
    centre = (17, 7.5)
    for index in range(4):
        inset = 0.12 * index
        spot = (centre[0] + inset / 2, centre[1] - inset / 2, layer * (index + 0.5))
        box("Folded cloth", spot, (side - inset, side - inset, layer), blue, layer * 0.45)
    top = 4 * layer
    for shift in (-3.6, 3.6):
        box("Woven stripe", (centre[0] + shift, centre[1] - 0.15, top + 0.005), (0.7, side - 0.8, 0.03), hem, 0.01)
    if centre[1] - side / 2 < 1:
        raise ValueError("The cloth must lie clear of the string")

    table = material("Pale maple", (0.76, 0.62, 0.43), (0.2, 9, 6), 0.008)
    box("Table", (12, 0, -1), (150, 90, 2), table, 0.2)
    light((-20, -30, 45), (8, 0, 1), 21000, 26)
    light((40, 20, 40), (12, 0, 1), 12000, 28)
    print(
        f"Hole {20 * d['hole_radius']:g} mm, string {20 * d['string_radius']:g} mm, knot {20 * d['knot_radius']:g} mm. "
        f"Free string {free:.1f} cm of {d['string_cut']:g} cm, long pull {pull:g} cm, short tug {d['short_tug']:g} cm"
    )
