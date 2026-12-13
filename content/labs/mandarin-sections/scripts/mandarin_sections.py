"""Arrange an opened mandarin and show two conditions of one isolated juice sac.

Purpose: Model how an opened mandarin, plate and observation napkin sit on the same table.
Scope: Illustrative centimetre geometry read through the shared studio. The remaining fruit has a gap where three
    segments were removed. The cut-open segment carries visible juice sacs and the napkin shows a static wet mark.
Usage: Run make model mandarin-sections or make lab mandarin-sections from the repository root.
Outputs: Add the fruit, plate, napkin, sacs and lights to the scene and log their checked dimensions and clearances.
Failure: Raise ValueError if any of the separated pieces touches another piece or overhangs its support.
Used by: Standalone model validation and the shared render process for lab and chapter art.
"""

from itertools import combinations
from math import acos, cos, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _mesh(name, points, faces, surface):
    """Add a rounded mesh in world coordinates."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(surface)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _rings(name, rows, surface):
    """Join successive cross-sections into one model and cap the two ends."""
    n = len(rows[0])
    faces = [
        (level * n + i, level * n + (i + 1) % n, (level + 1) * n + (i + 1) % n, (level + 1) * n + i)
        for level in range(len(rows) - 1)
        for i in range(n)
    ]
    faces.extend((tuple(reversed(range(n))), tuple(range((len(rows) - 1) * n, len(rows) * n))))
    return _mesh(name, [point for row in rows for point in row], faces, surface)


def _plate(center, radius, height, surface):
    """Turn a shallow rim around a flat support for the fruit."""
    cx, cy = center
    section = [
        (0.01, 0),
        (radius - 0.9, 0),
        (radius - 0.1, 0.18),
        (radius, height + 0.16),
        (radius - 0.15, height + 0.22),
        (radius - 0.68, height + 0.12),
        (radius - 1.0, height),
        (0.01, height),
    ]
    return _rings(
        "Shallow plate",
        [[(cx + rr * cos(i * pi / 48), cy + rr * sin(i * pi / 48), z) for i in range(96)] for rr, z in section],
        surface,
    )


def _remaining_fruit(d, surfaces):
    """Model the group of rounded sections left after three pieces were pulled away."""
    cx, cy = d["fruit_center"]
    radius, height = d["fruit_radius"], d["fruit_height"]
    count = d["fruit_segments"]
    base = d["plate_thickness"]
    parts = []
    step = 2 * pi / count
    for index in range(3, count):
        start = (index - 1) * step - pi / 2 + 0.022
        end = start + step - 0.044
        rows = []
        for j in range(33):
            t = j / 32
            r = radius * max(0.055, sqrt(1 - (2 * t - 1) ** 2))
            arc = [(r, start + (end - start) * k / 12) for k in range(13)]
            row = [(r * 0.08, start), *arc, (r * 0.08, end)]
            rows.append([(cx + rr * cos(a), cy + rr * sin(a), base + height * t) for rr, a in row])
        parts.append(_rings("Remaining segment", rows, surfaces[index % len(surfaces)]))
    return parts


def _sac(name, centre, length, width, angle, surface):
    """Place one lustrous juice sac with a small flattened base."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, location=centre)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (length / 2, width / 2, width * 0.41)
    obj.rotation_euler.z = angle
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return obj


def _segment(centre, d, opened, outer, juicy):
    """Lay a single wedge on its side and reveal a cluster of sacs when opened."""
    cx, cy = centre
    length, width, height = d["segment_size"]
    base = d["plate_thickness"]
    if opened:
        height *= 0.74

    def point(t, angle):
        """Map one spot in the crescent-shaped cross-section onto the piece."""
        taper = max(0.064, (1 - t**2) ** 0.66)
        y = cy + taper * (0.38 + width * cos(angle) / 2)
        z = base + height * taper * (0.5 + 0.5 * sin(angle))
        return cx + length * t / 2, y, z

    rows = [[point(2 * i / 36 - 1, a * pi / 16) for a in range(32)] for i in range(37)]
    obj = _rings("Open orange wedge" if opened else "Intact orange wedge", rows, outer)
    if opened:
        # Put the visible sacs on the exposed upper skin, leaving a membrane border.
        for i in range(-4, 5):
            for j in range(-2, 3):
                if abs(i) + abs(j) > 5:
                    continue
                x, y, z = point(i * 0.16 + j * 0.024, acos(j * 0.23))
                short = 1 - abs(i) * 0.048
                _sac(
                    "Juice sac inside the opened wedge",
                    (x, y, z + d["sac_width"] * 0.13),
                    d["sac_length"] * short,
                    d["sac_width"] * (0.97 + 0.13 * cos(i + j)),
                    -0.37 + i * 0.13,
                    juicy[(i + j) % len(juicy)],
                )
    return obj


def assemble() -> None:
    """Check that the fruit and napkin samples fit their supports and have separate positions."""
    d = dimensions()
    plate_h = d["plate_thickness"]
    plate_r = d["plate_radius"]
    plate_c = d["plate_center"]
    ceramic = material("Sage ceramic", (0.61, 0.76, 0.66), (8, 8, 8), 0.008, 0.27)
    _plate(plate_c, plate_r, plate_h, ceramic)
    pale = material("Mandarin membrane", (0.98, 0.45, 0.098), (10, 14, 14), 0.024, 0.48)
    deep = material("Mandarin membrane in shade", (0.89, 0.275, 0.024), (9, 12, 12), 0.022, 0.53)
    flesh = material("Opened orange flesh", (0.79, 0.28, 0.023), (12, 12, 12), 0.012, 0.35)
    sacs = (
        material("Juice sacs", (1.0, 0.48, 0.037), (15, 15, 15), 0.017, 0.29),
        material("Dark orange juice sacs", (0.96, 0.355, 0.018), (15, 15, 15), 0.017, 0.29),
    )
    remaining = _remaining_fruit(d, (pale, deep, pale))
    wedges = [_segment(c, d, i == 2, flesh if i == 2 else pale, sacs) for i, c in enumerate(d["segment_positions"])]
    groups = [remaining, *[[w] for w in wedges]]

    def bounds(vertices, axis):
        """Get the contact or separation interval along one world axis."""
        return min(p[axis] for p in vertices), max(p[axis] for p in vertices)

    vertices = [[v.co for obj in group for v in obj.data.vertices] for group in groups]
    clearance = plate_r - max(sqrt((v.x - plate_c[0]) ** 2 + (v.y - plate_c[1]) ** 2) for g in vertices for v in g)
    if clearance < 1.0 or any(not isclose(bounds(g, 2)[0], plate_h, abs_tol=0.00001) for g in vertices):
        raise ValueError(f"Fruit must rest on the flat part of the plate, rim clearance {clearance:.2f} cm")
    lengths = [bounds(g, 0)[1] - bounds(g, 0)[0] for g in vertices[1:]]
    if any(not isclose(length, d["segment_size"][0], abs_tol=0.00001) for length in lengths):
        raise ValueError(f"Wedge lengths did not match the model dimensions: {lengths}")
    for a, b in combinations(vertices, 2):
        separation = []
        for axis in (0, 1):
            a_min, a_max = bounds(a, axis)
            b_min, b_max = bounds(b, axis)
            separation.append(max(a_min - b_max, b_min - a_max))
        if max(separation) <= 0:
            raise ValueError("Separated segments overlap another piece")

    nx, ny = d["napkin_center"]
    nw, depth, nh = d["napkin_size"]
    napkin = material("White paper napkin", (0.89, 0.86, 0.73), (16, 16, 16), 0.026)
    box("Folded napkin", (nx, ny, nh / 2), (nw, depth, nh), napkin, 0.035)
    napkin_margin = nx - nw / 2 - (plate_c[0] + plate_r)
    sac_width = d["sac_width"]
    sac_length = d["sac_length"]
    # The wet mark is an example of a post-press observation, separate from the intact sac.
    dry = _sac(
        "Intact isolated sac", (nx - 1.25, ny + 0.65, nh + sac_width * 0.41), sac_length, sac_width, -0.31, sacs[0]
    )
    damp = material("Wet napkin", (0.62, 0.43, 0.21), (16, 16, 16), 0.021)
    mark = [
        (
            nx + 1.26 + 0.62 * cos(a * pi / 36) * (1 + 0.14 * sin(a * pi / 9)),
            ny - 0.62 + 0.38 * sin(a * pi / 36),
            nh + 0.003,
        )
        for a in range(72)
    ]
    _mesh("Visible juice spot", mark, [tuple(range(len(mark)))], damp)
    if napkin_margin <= 0 or nw / 2 <= 1.26 + 0.71 or depth / 2 <= 0.65 + sac_length / 2:
        raise ValueError("Plate and napkin must be separate, with both samples within the paper")
    if not isclose(dry.dimensions.x, sac_length, abs_tol=0.04):
        raise ValueError("Isolated sac has the wrong length")
    print(
        f"Three separated {lengths[0]:.1f} cm wedges, minimum plate clearance {clearance:.2f} cm, intact sac {sac_length:g} cm."
    )

    table = material("Dark blue kitchen table", (0.072, 0.19, 0.28), (8, 8, 8), 0.018)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0)
    light((-8, -8, 14), (0, 0, 0), 3300, 12)
    light((10, 8, 12), (0, 0, 0), 1300, 11)
