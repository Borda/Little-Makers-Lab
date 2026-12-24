"""Build the four poses of a tabletop float gauge and measure each assembly.

Purpose: Give the lab opening an editable scene and verify the clearances and spacing of the marks.
Scope: Read centimetres and millilitres from out/geometry.json. Use an illustrative draft and a tiny rendering gap
    between the clear vessel and the water. Geometry alone cannot determine how a real cap floats or how accurately
    a child can read the marks.
Usage: Run make model floating-gauge or make render floating-gauge from the repository root.
Outputs: Populate the shared studio with the 100 ml assembly, one mark and a jug holding the next pour.
    Print measured geometry for all four poses.
Failure: Raise ValueError before export when the water, cap or marks fail the fit and volume checks.
Used by: tools/studio.py during local geometry checks and illustrated builds.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, sin, tau

import bmesh
import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

_SEGMENTS = 128
_TAPE_ANGLE = -1.02


def _vessel(name, profile, finish):
    """Join circular sections into a closed vessel or a liquid with a recessed surface."""
    n = _SEGMENTS
    vertices = [(x + r * cos(tau * i / n), y + r * sin(tau * i / n), z) for r, z, x, y in profile for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4 and abs(face.normal.z) < 0.85
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _strip(name, radius, width, bottom, top, finish):
    """Bend a strip around the outside of the container without covering the viewing path."""
    angles = [_TAPE_ANGLE + (i / 12 - 0.5) * width / radius for i in range(13)]
    vertices = [(radius * cos(a), radius * sin(a), z) for a in angles for z in (bottom, top)]
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _measure(container, fill, cap, mark, volume, radius):
    """Measure clearances, the liquid volume and the mark aligned with the cap rim."""
    container_z = [v.co.z for v in container.data.vertices]
    water_z = [v.co.z for v in fill.data.vertices]
    cap_z = [v.co.z for v in cap.data.vertices]
    mark_z = [v.co.z for v in mark.data.vertices]
    floor = container.data.polygons[1].center.z
    base, rim = min(cap_z), max(cap_z)
    level = max(water_z)
    mark_height = (min(mark_z) + max(mark_z)) / 2
    clearance = radius - max(hypot(v.co.x, v.co.y) for v in cap.data.vertices)
    if clearance <= 0.01 or not floor < base < level < rim < max(container_z):
        raise ValueError("The float must clear the floor and wall, with its top above water and below the rim")
    if not isclose(floor, min(water_z), abs_tol=0.00001) or not isclose(rim, mark_height, abs_tol=0.00001):
        raise ValueError("Water must rest on the container floor and the mark must line up with the cap")
    # Measure the complete recessed liquid mesh to catch a cavity or level dimension error.
    liquid = bmesh.new()
    try:
        liquid.from_mesh(fill.data)
        measured = liquid.calc_volume()
    finally:
        liquid.free()
    if not isclose(measured, volume, abs_tol=0.7):
        raise ValueError(f"Water mesh measures {measured:.2f} ml, expected {volume} ml")
    print(
        f"{volume} ml pose: mesh {measured:.2f} ml, cap and mark {rim:.3f} cm, "
        f"side clearance {clearance:.3f} cm, floor clearance {base - floor:.3f} cm"
    )
    return mark_height


def _jug(place, radius, height, volume, clear, water, ink):
    """Stand a clear jug with the next pour on the table and draw its measuring line."""
    x, y, z = place
    wall = 0.15
    inside = radius - wall
    level = z + wall + volume / (pi * inside**2)
    if level > z + height - 1:
        raise ValueError("The jug must hold one pour below its rim")
    _vessel(
        "Clear measuring jug",
        [
            (radius, z, x, y),
            (radius, z + height, x, y),
            (inside, z + height, x, y),
            (inside, z + wall, x, y),
        ],
        clear,
    )
    _vessel("Next pour", [(inside - 0.002, z + wall, x, y), (inside - 0.002, level, x, y)], water)
    for step in range(1, 6):
        mark = z + wall + (level - z - wall) * step / 4
        line = _strip("Jug line", radius + 0.015, 1.9 if step == 4 else 0.9, mark - 0.04, mark + 0.04, ink)
        line.location = (x, y, 0)
    # A handle on the right makes the vessel read as a jug.
    handle = [(radius - 0.05, 6.3), (radius + 1.2, 6.3), (radius + 1.7, 5.8), (radius + 1.7, 3.2), (radius + 1.2, 2.7)]
    handle.append((radius - 0.05, 2.7))
    curve = bpy.data.curves.new("Jug handle", "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution = "3D", 0.22, 6
    line = curve.splines.new("POLY")
    line.points.add(len(handle) - 1)
    for point, (across, up) in zip(line.points, handle, strict=True):
        point.co = (x + across, y, z + up, 1)
    curve.materials.append(clear)
    bpy.context.collection.objects.link(bpy.data.objects.new("Jug handle", curve))


def assemble() -> None:
    """Check all four measured levels and keep the first one in the studio scene, so the picture hides the result."""
    d = dimensions()
    radius, height, wall = d["container_radius"], d["container_height"], d["wall"]
    cap_radius, cap_height, cap_wall = d["cap_radius"], d["cap_height"], d["cap_wall"]
    draft = d["illustrative_draft"]
    x, y = d["cap_offset"]
    clear = material("Clear reusable plastic", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.09)
    clear_wall(clear)
    # Weaken the mirror image of the cap on the rear wall, which reads as a second cap.
    for node in clear.node_tree.nodes:
        if node.type == "MATH" and node.operation == "MAXIMUM":
            node.inputs[1].default_value = 0.74
    water = material("Water", (0.60, 0.85, 0.92), (1, 1, 1), 0, 0.06)
    liquid(water)
    orange = material("Tangerine cap", (0.97, 0.24, 0.015), (20, 20, 1.0), 0.025, 0.34)
    tape = material("Paper tape", (0.96, 0.71, 0.27), (32, 32, 32), 0.018)
    ink = material("Blue black marker", (0.023, 0.067, 0.10), (28, 28, 28), 0.004)
    outer = radius + wall
    container = _vessel(
        "Clear measuring vessel",
        [
            (outer - 0.13, 0, 0, 0),
            (outer - 0.04, 0.04, 0, 0),
            (outer, 0.12, 0, 0),
            (outer, height - 0.27, 0, 0),
            (outer + 0.10, height - 0.17, 0, 0),
            (outer + 0.10, height - 0.08, 0, 0),
            (outer + 0.04, height, 0, 0),
            (radius + 0.05, height, 0, 0),
            (radius, height - 0.06, 0, 0),
            (radius, wall, 0, 0),
        ],
        clear,
    )
    tape_bottom = 0.6
    _strip("Masking tape", outer + 0.015, d["tape_width"], tape_bottom, tape_bottom + d["tape_height"], tape)

    volumes = d["volumes_ml"]
    marks = []
    for volume in volumes:
        level = wall + (volume + pi * cap_radius**2 * draft) / (pi * radius**2)
        base = level - draft
        rim = base + cap_height
        if not tape_bottom < rim - 0.045 < rim + 0.045 < tape_bottom + d["tape_height"]:
            raise ValueError("The mark must lie entirely on the tape")
        # Give the inner wall a submillimetre air gap for the clear render.
        water_radius = radius - 0.002
        fill = _vessel(
            "Water",
            [
                (water_radius, wall, 0, 0),
                (water_radius, level + 0.055, 0, 0),
                (water_radius - 0.035, level + 0.020, 0, 0),
                (water_radius - 0.11, level, 0, 0),
                (cap_radius, level, x, y),
                (cap_radius, base, x, y),
            ],
            water,
        )
        cap = _vessel(
            "Bottle cap",
            [
                (cap_radius, base, x, y),
                (cap_radius, rim, x, y),
                (cap_radius - cap_wall, rim, x, y),
                (cap_radius - cap_wall, base + cap_wall, x, y),
            ],
            orange,
        )
        mark = _strip(f"Mark for {volume} ml", outer + 0.025, 0.68, rim - 0.045, rim + 0.045, ink)
        marks.append(_measure(container, fill, cap, mark, volume, radius))
        if volume != volumes[0]:
            for part in (fill, cap, mark):
                bpy.data.objects.remove(part, do_unlink=True)
    gaps = [b - a for a, b in pairwise(marks)]
    if gaps[0] <= 0 or not all(isclose(gap, gaps[0], abs_tol=0.00001) for gap in gaps):
        raise ValueError("The marks must ascend with equal spacing")
    print(f"Mark spacing: {gaps[0]:.3f} cm; vessel headroom above top mark: {height - marks[-1]:.3f} cm")
    _jug((-13.6, -0.6, -0.36), d["jug_radius"], d["jug_height"], volumes[0], clear, water, ink)

    tray = material("Slate teal molded plastic tray", (0.12, 0.42, 0.44), (6, 6, 6), 0, 0.27)
    table = material("Pale limestone", (0.74, 0.73, 0.66), (3, 3, 3), 0.014)
    ruler = material("Pale bamboo", (0.77, 0.67, 0.32), (14, 0.1, 12), 0.011)
    molded_basin(16.8, 12.8, 0.36, 0.30, 0.52, 1.5, tray).location.z = -0.36
    box("Ruler", (6.1, 0, 0.14), (2, 12.4, 0.28), ruler, 0.11)
    for tick in range(-5, 6):
        box("Ruler centimetre tick", (5.49, tick, 0.282), (0.52, 0.055, 0.004), ink, 0)
    box("Table", (0, 0, -1.36), (140, 130, 2), table, 0.1)
    target = (0, 0, 5)
    light((-20, -11, 24), target, 7200, 15)
    light((14, 15, 22), target, 6500, 14)
    light((17, -15, 10), target, 2600, 12)
