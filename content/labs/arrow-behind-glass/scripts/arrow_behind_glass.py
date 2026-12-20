"""Stage the reversing-arrow geometry with a fixed viewing window.

Purpose: Check the nominal alignment, glass fill and arrow positions.
Scope: Model household parts in centimetres, with a simple paraxial lens check.
Usage: Run make model arrow-behind-glass or make render arrow-behind-glass.
Outputs: Draw the empty baseline on the table and report available clearance.
Failure: Raise ValueError if the horizontal sightline or one marked position is invalid.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, sin, tau

import bpy
from geometry import mesh_object
from liquids import clear_wall
from studio import box, dimensions, light, material


def assemble() -> None:
    """Keep the arrow, glass and viewing window on the same axis."""
    d = dimensions()
    radius = d["glass_diameter"] / 2
    top, base, wall = (d[f"glass_{axis}"] for axis in ("height", "base", "wall"))
    z, gap, window, aw, stand = (d[k] for k in ("eye_height", "eye_gap", "window", "arrow_width", "stand"))
    fill, marks = d["fill_height"], d["marks"]
    viewer = -radius - gap
    if not (base < z - window / 2 < z + window / 2 < fill < top and 0 < aw < radius and z + window / 2 < stand):
        raise ValueError("The arrow and window must fit inside the waterline and glass silhouette.")
    if not 0 < marks[0] < marks[1] < marks[2]:
        raise ValueError("Use three distinct and positive gaps behind the glass.")
    # Approximate the filled tumbler as a water cylinder with negligible glass thickness.
    focus = 1.333 * radius / (2 * (1.333 - 1))
    u_near, u_far = radius + marks[0], radius + marks[-1]
    if not u_near < focus < u_far or focus * u_far / (u_far - focus) >= -viewer:
        raise ValueError("The ideal cylinder should bracket the reversal across the available settings.")

    tabletop = material("Dusty blue tabletop", (0.075, 0.15, 0.19), (11, 13, 14), 0.004)
    white = material("Off-white arrow card", (0.78, 0.78, 0.68), (10, 15, 10), 0.005)
    ochre = material("Ochre viewing screen", (0.65, 0.42, 0.16), (10, 10, 10), 0.006)
    ink = material("Deep blue arrow ink", (0.027, 0.14, 0.26), (10, 10, 10), 0)
    glass = bpy.data.materials.new("Clear drinking glass")
    glass.use_nodes = True
    clear_wall(glass)

    rings = [(radius, 0), (radius, top), (radius - wall, top), (radius - wall, base)]
    sides = 80
    angles = [tau * index / sides for index in range(sides)]
    vertices = [(r * cos(a), r * sin(a), h) for r, h in rings for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for ring in range(3):
        for i in range(sides):
            a, b = ring * sides + i, ring * sides + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    tumbler = mesh_object("Tumbler with visible rim", vertices, faces, glass)
    for face in tumbler.data.polygons[2:]:
        face.use_smooth = face.index <= 81 or face.index >= 162

    box("Table", (0, 0, -1), (102, 102, 2), tabletop, 0.10)
    box("Viewer foot", (0, viewer - 2, 0.05), (stand, 4, 0.1), ochre, 0)
    for low, high in ((0, z - window / 2), (z + window / 2, stand)):
        box("Viewer edge", (0, viewer, (low + high) / 2), (stand, 0.08, high - low), ochre, 0)
    for sign in (-1, 1):
        box(
            "Viewer beside opening",
            (sign * (stand + window) / 4, viewer, z),
            ((stand - window) / 2, 0.08, window),
            ochre,
            0,
        )
    y = radius + marks[0]
    box("Arrow card", (0, y, stand / 2), (stand, 0.08, stand), white, 0)
    box("Arrow foot", (0, y + 2, 0.05), (stand, 4, 0.1), white, 0)
    x = aw / 2
    arrow = [
        (-x, z - 0.15),
        (0.25, z - 0.15),
        (0.25, z - 0.47),
        (x, z),
        (0.25, z + 0.47),
        (0.25, z + 0.15),
        (-x, z + 0.15),
    ]
    mesh_object("Arrow at eye height", [(a, y - 0.045, b) for a, b in arrow], [tuple(range(len(arrow)))], ink)
    box("Marked track", (stand / 2 + 0.45, radius + 11, 0.04), (0.8, 24, 0.08), white, 0)
    for mark in marks:
        box("Distance mark", (stand / 2 + 0.45, radius + mark, 0.09), (0.75, 0.1, 0.025), ink, 0)
    light((-12, -9, 25), (0, -10, 0), 1800, 17)
    light((10, 9, 24), (0, -9, 0), 1250, 19)
    print(f"Common sightline {z:g} cm; fill {fill:g} cm; distances {marks} cm. Ideal cylinder focus {focus:.2f} cm.")
