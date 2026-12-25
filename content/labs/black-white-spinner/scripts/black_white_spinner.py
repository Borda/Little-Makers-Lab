"""Stage the Benham-style top at rest, leaning on its pencil point and its rim.

Purpose: Check the disc and its pad on the pencil, the arc spacing, the grip and the rim clearance.
Scope: Draw the still top in centimetres. The model establishes no visual perception or spin time.
Usage: Run make model black-white-spinner or make render black-white-spinner.
Outputs: Draw the complete top on its sheet of paper and report the disc size, height and resting lean.
Failure: Raise ValueError if an arc or part fails its fit check or the top does not rest on the paper.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from itertools import pairwise
from math import atan, cos, degrees, pi, radians, sin

import bpy
from geometry import mesh_object, smooth_cylinder
from mathutils import Matrix
from studio import box, dimensions, light, material

SIDES = 96


def disc_height(d: dict) -> float:
    """Return the middle of the card disc above the pencil point."""
    return d["point_gap"] + d["pad"]["thickness"] + d["disc_thickness"] / 2


def check(d: dict) -> None:
    """Check that the pad sits above the cone, that it fits the tube and that every arc has white space around it."""
    r, shaft, half = d["disc_radius"], d["shaft_radius"], d["pad"]["side"] / 2
    if d["point_gap"] < d["cone_length"] or d["shaft_length"] - disc_height(d) < 3.5:
        raise ValueError("The pad needs the full pencil width and the fingers need room above the disc.")
    if not shaft < d["tube_radius"] < half * 2**0.5 or half * 2**0.5 > r:
        raise ValueError("The corners of the pad must rest on the tube and the pad must hide under the disc.")
    ring = d["clay_ring"]
    if ring["radius"] - ring["thickness"] > shaft:
        raise ValueError("The clay ring must touch the pencil.")
    if 2 * pi**2 * ring["radius"] * ring["thickness"] ** 2 > pi * d["clay_ball"] ** 3 / 6:
        raise ValueError("The clay ball is too small for the ring.")
    stroke = d["arc_width"]
    for radii, (start, end) in zip(d["arc_radii"], d["arc_angles"], strict=True):
        if not (
            shaft < min(radii) - stroke / 2
            and max(radii) + stroke / 2 < r
            and min(second - first for first, second in pairwise(radii)) > stroke
            and 0 < start < end < 180
        ):
            raise ValueError("All arcs must have white gaps and remain clear of the hub and the rim.")


def printed_disc(d: dict, face: float) -> list:
    """Draw the card disc and its printed pattern in the upright position."""
    r = d["disc_radius"]
    paper = material("White paper face", (0.90, 0.89, 0.85), (24, 24, 24), 0.001)
    ink = material("Black printed ink", (0.012, 0.014, 0.017), (25, 25, 25), 0)
    parts = [smooth_cylinder("Paper and card disc", (0, 0, disc_height(d)), r, d["disc_thickness"], paper, sides=SIDES)]
    # The ink mesh sits just above the paper surface so separate tones stay sharp.
    angles = [radians(step) for step in range(180, 361, 3)]
    half = [(0, 0, face), *[(r * cos(angle), r * sin(angle), face) for angle in angles]]
    parts.append(mesh_object("Black half", half, [tuple(range(len(half)))], ink))
    stroke = d["arc_width"]
    for radii, (start, end) in zip(d["arc_radii"], d["arc_angles"], strict=True):
        steps = [radians(start + step * (end - start) / 20) for step in range(21)]
        for radius in radii:
            band = [(q * cos(a), q * sin(a), face) for q in (radius - stroke / 2, radius + stroke / 2) for a in steps]
            parts.append(mesh_object("Printed arc", band, [(i, i + 1, i + 22, i + 21) for i in range(20)], ink))
    return parts


def pencil(d: dict) -> list:
    """Draw the sharpened stub from its rounded point to its flat end."""
    r, length, cone = d["shaft_radius"], d["shaft_length"], d["cone_length"]
    paint = material("Yellow pencil", (0.86, 0.50, 0.07), (16, 16, 9), 0.005)
    timber = material("Bare pencil wood", (0.78, 0.55, 0.32), (16, 16, 9), 0.004)
    lead = material("Graphite", (0.06, 0.07, 0.08), (16, 16, 16), 0.002)
    parts = [
        smooth_cylinder("Pencil", (0, 0, (cone + length) / 2), r, length - cone, paint, sides=32),
        smooth_cylinder("Cut pencil end", (0, 0, length + 0.004), r * 0.94, 0.01, timber, sides=32),
        smooth_cylinder("Graphite core", (0, 0, length + 0.01), r * 0.3, 0.01, lead, sides=24),
    ]
    split = 0.45
    middle = d["tip_radius"] + (r - d["tip_radius"]) * split / cone
    for name, low, high, z0, z1, finish in (
        ("Graphite point", d["tip_radius"], middle, 0, split, lead),
        ("Sharpened wood", middle, r, split, cone, timber),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=32, radius1=low, radius2=high, depth=z1 - z0, location=(0, 0, (z0 + z1) / 2)
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        parts.append(part)
    return parts


def assemble() -> None:
    """Build the upright top, then lean it on its rim as it rests before a spin."""
    d = dimensions()
    check(d)
    z, t, pad = disc_height(d), d["disc_thickness"], d["pad"]
    table = material("Pale wooden tabletop", (0.55, 0.40, 0.26), (10, 10, 10), 0.01)
    sheet = material("White sheet of paper", (0.84, 0.86, 0.87), (24, 24, 24), 0.001)
    box("Table", (0, 0, -1.02), (90, 90, 2), table, 0.07)
    box("Sheet of paper", (0, -3, -0.01), (29.7, 21, 0.02), sheet, 0.002)

    ring = d["clay_ring"]
    bpy.ops.mesh.primitive_torus_add(
        major_radius=ring["radius"],
        minor_radius=ring["thickness"],
        location=(0, 0, d["point_gap"] - ring["thickness"]),
        major_segments=48,
        minor_segments=16,
    )
    clay = bpy.context.object
    clay.name = "Clay ring"
    clay.data.materials.append(material("Brown modelling clay", (0.55, 0.27, 0.13), (14, 14, 14), 0.004))
    kraft = material("Corrugated kraft pad", (0.50, 0.33, 0.18), (12, 12, 12), 0.006)
    middle = d["point_gap"] + pad["thickness"] / 2
    base = box("Corrugated pad", (0, 0, middle), (pad["side"], pad["side"], pad["thickness"]), kraft, 0.02)
    parts = [*printed_disc(d, z + t / 2 + 0.003), *pencil(d), clay, base]

    lean = atan((z - t / 2) / d["disc_radius"])
    turn = Matrix.Rotation(lean, 4, "X")
    bpy.context.view_layer.update()
    for part in parts:
        part.matrix_world = turn @ part.matrix_world
    bpy.context.view_layer.update()
    lowest = min((part.matrix_world @ vertex.co).z for part in parts for vertex in part.data.vertices)
    if not -0.03 < lowest < 0.01:
        raise ValueError(f"The resting top reaches {lowest:.3f} cm instead of the paper.")
    light((-9, -14, 24), (0, 0, 0), 1500, 12)
    light((16, 8, 20), (0, 0, 1), 700, 14)
    print(
        f"Disc diameter {2 * d['disc_radius']:g} cm; upright rim {z - t / 2:g} cm above the paper; "
        f"pad {pad['side']:g} × {pad['side']:g} × {pad['thickness']:g} cm, {d['point_gap']:g} cm above the point; "
        f"finger grip {d['shaft_length'] - z:.2f} cm; the resting top leans {degrees(lean):.1f} degrees."
    )
