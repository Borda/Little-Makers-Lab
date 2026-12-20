"""Stage the Benham-style disc, blunt shaft and soft bottom contact.

Purpose: Check the nominal disc fit, arc spacing, grip and table clearance.
Scope: Draw the still top in centimetres. The model establishes no visual perception or spin time.
Usage: Run make model black-white-spinner or make render black-white-spinner.
Outputs: Draw the complete top and report the nominal shaft and disc dimensions.
Failure: Raise ValueError if any arc, hole or component fails its fit check.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from itertools import pairwise
from math import cos, isclose, radians, sin

from geometry import mesh_object, smooth_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the printed marks and glued disc fit around the shaft."""
    d = dimensions()
    r, t, z = (d[f"disc_{axis}"] for axis in ("radius", "thickness", "height"))
    shaft_r, shaft_l, hole, eraser = (
        d[key] for key in ("shaft_radius", "shaft_length", "hole_radius", "eraser_height")
    )
    stroke = d["arc_width"]
    if not (isclose(shaft_r, hole) and eraser < z - t / 2 and z + t / 2 < shaft_l and z > 0):
        raise ValueError("The snug disc needs clearance under the rim and grip above the disc.")
    groups = list(zip(d["arc_radii"], d["arc_angles"], strict=True))
    for radii, (start, end) in groups:
        if not (
            hole < min(radii) - stroke / 2
            and max(radii) + stroke / 2 < r
            and min(second - first for first, second in pairwise(radii)) > stroke
            and 0 < start < end < 180
        ):
            raise ValueError("All arcs must have white gaps and remain clear of the hub and the rim.")

    ivory = material("White paper face", (0.90, 0.88, 0.81), (24, 24, 24), 0.001)
    ink = material("Black printed ink", (0.012, 0.014, 0.017), (25, 25, 25), 0)
    pencil = material("Blue pencil", (0.06, 0.28, 0.39), (16, 16, 9), 0.005)
    rubber = material("Pink eraser", (0.65, 0.22, 0.19), (14, 14, 14), 0.004)
    tape = material("Two tape tabs", (0.7, 0.55, 0.18), (18, 18, 18), 0.002)
    desk = material("Teal tabletop", (0.082, 0.21, 0.24), (10, 10, 10), 0.01)
    box("Table", (0, 0, -1), (64, 64, 2), desk, 0.07)
    smooth_cylinder("Short blunt pencil", (0, 0, (shaft_l + eraser) / 2), shaft_r, shaft_l - eraser, pencil, sides=32)
    foot = smooth_cylinder("Rounded eraser", (0, 0, eraser / 2), shaft_r, eraser, rubber, sides=40)
    bevel = foot.modifiers.new("Rounded bottom", "BEVEL")
    bevel.width = 0.16
    bevel.segments = 6

    n = 64
    angles = [radians(i * 360 / n) for i in range(n)]
    rings = [(r, z - t / 2), (r, z + t / 2), (hole, z + t / 2), (hole, z - t / 2)]
    vertices = [(rad * cos(a), rad * sin(a), height) for rad, height in rings for a in angles]
    faces = []
    for ring in range(4):
        for i in range(n):
            a, b = ring * n + i, ring * n + (i + 1) % n
            c, e = (ring + 1) % 4 * n + i, (ring + 1) % 4 * n + (i + 1) % n
            faces.append((a, b, e, c))
    mesh_object("Paper and card disc", vertices, faces, ivory)

    # The ink mesh sits just above the paper surface so separate tones stay sharp.
    ink_z = z + t / 2 + 0.003
    half_angles = [radians(step) for step in range(180, 361, 3)]
    vertices = [(0, 0, ink_z), *[(r * cos(ang), r * sin(ang), ink_z) for ang in half_angles]]
    mesh_object("Black half", vertices, [tuple(range(len(vertices)))], ink)
    for radii, (start, end) in groups:
        for radius in radii:
            steps = [radians(start + step * (end - start) / 20) for step in range(21)]
            vertices = [
                (rr * cos(ang), rr * sin(ang), ink_z)
                for rr in (radius - stroke / 2, radius + stroke / 2)
                for ang in steps
            ]
            mesh_object("Printed arc", vertices, [(i, i + 1, i + 22, i + 21) for i in range(20)], ink)
    for sign in (-1, 1):
        box("Tape tab under disc", (0.65 * sign, 0, z - t / 2 - 0.025), (1.1, 0.40, 0.05), tape, 0.01)
        box("Tape turned against shaft", (shaft_r * sign, 0, z - 0.33), (0.07, 0.32, 0.45), tape, 0.01)
    light((-5, -9, 17), (0, 0, 0), 950, 10)
    light((10, 7, 14), (0, 0, 1), 420, 10)
    print(
        f"Disc diameter {2 * r:g} cm; nominal hole and shaft both {2 * hole:g} cm; disc centre {z:g} cm above tabletop."
    )
