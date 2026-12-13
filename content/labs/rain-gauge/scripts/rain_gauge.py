"""Build the cut-bottle rain gauge and verify the dose marks in the straight section.

Purpose: Give the illustrator the taped rim, visible water level and marked strip at working scale.
Scope: Read centimetres and millilitres from out/geometry.json. The bottle has a simplified tapered foot and a
    constant cylindrical cross section above it. The scene shows the level after the third calibration dose.
Usage: Run make model rain-gauge or make render rain-gauge from the repository root.
Outputs: Add the gauge and tabletop to the shared studio and print the scale spacings and rim clearance.
Failure: Raise ValueError if the molded foot or the cut rim encroaches on a dose interval.
Used by: The shared Blender studio for model checks and illustrated editions of the rain gauge.
"""

from itertools import pairwise
from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material

_SEGMENTS = 96


def _vessel(name, profile, finish, *, ring=False):
    """Revolve the profile with a closed ring seam or two end caps."""
    n = _SEGMENTS
    vertices = [(r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    faces = [] if ring else [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) if ring else len(vertices) - n, n):
        next_ring = (start + n) % len(vertices)
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, next_ring + (i + 1) % n, next_ring + i))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def assemble() -> None:
    """Check the three equal dose intervals, then frame the finished collector."""
    d = dimensions()
    r, h, wall = d["diameter"] / 2, d["height"], d["wall"]
    foot, zero = d["foot_height"], d["zero"]
    bore = r - wall
    if not 0 < wall < foot < zero < h or bore <= 0 or d["doses"] != 3 or d["dose_ml"] <= 0:
        raise ValueError("Provide a straight section above zero and three positive dose intervals")

    clear = material("Clear PET", (0.50, 0.80, 0.94), (1, 1, 1), 0, 0.16)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.24
    gauge = _vessel(
        "Cut PET bottle",
        [(0.8 * r, 0), (r, foot), (r, h), (bore, h), (bore, foot), (0.8 * r - wall, wall)],
        clear,
    )
    # Derive the dose rise from the modeled opening, including the faceted wall.
    opening = gauge.data.vertices[3 * _SEGMENTS : 4 * _SEGMENTS]
    area = sum(a.co.cross(b.co).z for a, b in zip(opening, opening[1:] + opening[:1])) / 2
    rise = d["dose_ml"] / area
    levels = [zero + i * rise for i in range(d["doses"] + 1)]
    tape_depth = 0.6
    if levels[-1] >= h - tape_depth:
        raise ValueError("The third dose must stay below the rim tape")
    amber = material("Paper tape", (0.95, 0.64, 0.12), (9, 9, 9), 0.005)
    _vessel(
        "Covered cut rim",
        [(r + 0.04, h - tape_depth), (r + 0.04, h + 0.03), (bore - 0.03, h + 0.03), (bore - 0.03, h - tape_depth)],
        amber,
        ring=True,
    )
    ink = material("Marker", (0.021, 0.025, 0.028), (1, 1, 1), 0)
    box("Scale tape", (0, -r, (zero + levels[-1]) / 2), (1.2, 0.115, levels[-1] - zero + 1), amber, 0.035)
    marks = [box("Level mark", (0, -r - 0.067, z), (0.86, 0.033, 0.059), ink, 0.009) for z in levels]
    for low, high in pairwise(marks):
        volume = (high.location.z - low.location.z) * area
        if not isclose(volume, d["dose_ml"], abs_tol=0.001):
            raise ValueError(f"Marked interval encloses {volume:.3f} ml")
    blue = material("Water in bottle", (0.072, 0.42, 0.65), (1, 1, 1), 0, 0.18)
    water = _vessel(
        "Three doses", [(0.8 * r - wall - 0.01, wall), (bore - 0.01, foot), (bore - 0.01, levels[-1])], blue
    )
    if not isclose(max(vertex.co.z for vertex in water.data.vertices), marks[-1].location.z, abs_tol=0.001):
        raise ValueError("The final water surface must align with the third mark")
    print(f"Dose rise {10 * rise:.2f} mm × 3, cylindrical area {area:.2f} cm², rim clearance {h - levels[-1]:.2f} cm.")

    table = material("Oat laminate", (0.66, 0.58, 0.48), (9, 9, 9), 0.005)
    box("Table", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-12, -16, 24), (0, 0, 6), 5200, 14)
    light((15, 11, 20), (0, 0, 5), 3900, 15)
