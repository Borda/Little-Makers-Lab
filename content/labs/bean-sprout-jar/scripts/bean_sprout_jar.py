"""Build the sprouting jar at the start and check that the beans, tape and water fit it.

Purpose: Check the bean bed height, the tape edge, the water depth and the headroom for swelling in a clear jar.
Scope: Work in centimetres from the prepared geometry. Beans are ellipsoids stacked in layers. The jar is open, the
    tape edge lies on the top of the dry beans and the ruler stands beside the glass. The model freezes the start. It does
    not simulate water uptake. Packing, swelling and the cover left after soaking are design estimates in
    dimensions.yaml and need a physical trial.
Usage: Run make model bean-sprout-jar or make render bean-sprout-jar from the project root.
Outputs: Print measurements and leave the jar with dry beans, tape and water in the shared Blender studio.
Failure: Reject beans that leave the jar, a tape edge off the bean top, a jar too short for the swollen bed and water.
Used by: The studio for the bean sprout jar card and the chapter preview.
"""

from math import cos, hypot, isclose, pi, sin, tau

import bmesh
import bpy
from geometry import mesh_bounds
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

_SEGMENTS = 96
_TAPE_ANGLE = -1.2


def _vessel(name, profile, finish):
    """Join circular sections into a closed vessel or a liquid column."""
    n = _SEGMENTS
    vertices = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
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
    """Bend a strip of tape around the front of the jar."""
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


def _ellipsoid(vertices, faces, centre, axes, yaw, u=14, v=8):
    """Append one closed bean to the shared lists; the long axis points along x before the yaw."""
    a, b, c = axes
    cx, cy, cz = centre
    base = len(vertices)
    rings = [(a * sin(pi * j / v), b * sin(pi * j / v), c * cos(pi * j / v)) for j in range(1, v)]
    vertices.append((cx, cy, cz + c))
    for ra, rb, z in rings:
        for i in range(u):
            x, y = ra * cos(tau * i / u), rb * sin(tau * i / u)
            vertices.append((cx + x * cos(yaw) - y * sin(yaw), cy + x * sin(yaw) + y * cos(yaw), cz + z))
    vertices.append((cx, cy, cz - c))
    first, last = base + 1, base + len(vertices) - base - 1
    faces.extend((base, first + i, first + (i + 1) % u) for i in range(u))
    for j in range(v - 2):
        top, low = first + j * u, first + (j + 1) * u
        faces.extend((top + i, low + i, low + (i + 1) % u, top + (i + 1) % u) for i in range(u))
    ring = first + (v - 2) * u
    faces.extend((last, ring + (i + 1) % u, ring + i) for i in range(u))


def _inside(x, y, yaw, half_long, half_wide, limit):
    """Test that the whole plan outline of a bean lies inside the jar."""
    for k in range(32):
        t = tau * k / 32
        px, py = half_long * cos(t), half_wide * sin(t)
        if hypot(x + px * cos(yaw) - py * sin(yaw), y + px * sin(yaw) + py * cos(yaw)) > limit:
            return False
    return True


def _beans(d, finish):
    """Stack the dry beans in alternating layers and return the object, the count and the solid volume."""
    r, wall, t = d["jar_radius"], d["wall"], d["bean_thickness"]
    half_long, half_wide = d["bean_length"] / 2, d["bean_width"] / 2
    long_pitch, short_pitch = d["pitch_long"], d["pitch_short"]
    vertices, faces = [], []
    count = 0
    for layer in range(d["layers"]):
        along_x = layer % 2 == 0
        yaw = 0 if along_x else pi / 2
        px, py = (long_pitch, short_pitch) if along_x else (short_pitch, long_pitch)
        z = wall + (layer + 0.5) * t
        rows = int(2 * r / py) + 1
        for row in range(rows):
            y = (row - (rows - 1) / 2) * py
            shift = (px / 2) * (row % 2)
            for col in range(-int(r / px) - 1, int(r / px) + 2):
                x = col * px + shift
                if _inside(x, y, yaw, half_long, half_wide, r - 0.03):
                    _ellipsoid(vertices, faces, (x, y, z), (half_long, half_wide, t / 2), yaw)
                    count += 1
    mesh = bpy.data.meshes.new("Dry beans")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    obj = bpy.data.objects.new("Dry beans", mesh)
    bpy.context.collection.objects.link(obj)
    solid = bmesh.new()
    try:
        solid.from_mesh(mesh)
        volume = solid.calc_volume()
    finally:
        solid.free()
    return obj, count, volume


def _headroom(d, area, bean_top, level):
    """Check that a bed swollen by the design estimate still fits under the water and the rim."""
    wall, height = d["wall"], d["jar_height"]
    dry = bean_top - wall
    swollen_top = wall + dry * d["swell_volume"]
    bulk_ml = area * dry
    solid_ml = bulk_ml * d["real_packing"]
    pour = area * (level - wall) - solid_ml
    absorbed = solid_ml * (d["swell_volume"] - 1)
    voids_after = area * dry * d["swell_volume"] - solid_ml * d["swell_volume"]
    cover = (pour - absorbed - voids_after) / area
    if height - (swollen_top + d["cover_min"]) < d["headroom"]:
        raise ValueError("The jar must hold the swollen bed, the cover and the headroom")
    if level > height - d["headroom"]:
        raise ValueError("Leave headroom under the rim at the start")
    if cover < d["cover_min"]:
        raise ValueError("The first pour must still cover the swollen beans")
    print(
        f"Design estimate: dry bed {dry:.1f} cm, swollen to {swollen_top - wall:.1f} cm; first pour {pour:.0f} ml "
        f"({absorbed:.0f} ml taken up), cover after soaking {cover:.1f} cm, headroom {height - swollen_top - cover:.1f} cm"
    )


def _ruler(d, x, wood, ink):
    """Stand a centimetre ruler beside the jar with zero on the table."""
    width, length = d["ruler_width"], d["ruler_length"]
    box("Ruler", (x, 0, length / 2), (width, 0.2, length), wood, 0.05)
    for cm in range(int(length) + 1):
        size = width * (0.5 if cm % 5 == 0 else 0.3)
        box("Ruler tick", (x - width / 2 + size / 2, -0.11, max(cm, 0.03)), (size, 0.03, 0.07), ink, 0)


def assemble() -> None:
    """Check the dry bed, the tape and the first pour, then keep the jar for the opening view."""
    d = dimensions()
    r, height, wall = d["jar_radius"], d["jar_height"], d["wall"]
    clear = material("Clear glass", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.09)
    clear_wall(clear)
    water = material("Water", (0.60, 0.85, 0.92), (1, 1, 1), 0, 0.06)
    liquid(water)
    bean = material("White beans", (0.95, 0.88, 0.70), (30, 30, 30), 0.012, 0.5)
    tape_finish = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    wood = material("Pale bamboo", (0.77, 0.67, 0.32), (14, 0.1, 12), 0.011)
    ink = material("Blue black marker", (0.023, 0.067, 0.10), (28, 28, 28), 0.004)
    table = material("Pale limestone", (0.74, 0.73, 0.66), (3, 3, 3), 0.014)

    outer = r + wall
    _vessel(
        "Clear jar",
        [
            (outer - 0.13, 0),
            (outer - 0.04, 0.04),
            (outer, 0.12),
            (outer, height - 0.27),
            (outer + 0.10, height - 0.17),
            (outer + 0.10, height - 0.08),
            (outer + 0.04, height),
            (r + 0.05, height),
            (r, height - 0.06),
            (r, wall),
        ],
        clear,
    )
    beans, count, solid = _beans(d, bean)
    (_, _), (_, _), (z0, z1) = mesh_bounds(beans)
    top = round(z1, 4)
    dry = d["layers"] * d["bean_thickness"]
    if abs(top - (wall + dry)) > 0.0002 or z0 < wall - 0.0002:
        raise ValueError(f"Beans span {z0:.3f} to {z1:.3f} cm, expected {wall:g} to {wall + dry:g} cm")
    (bx0, bx1), (by0, by1), _ = mesh_bounds(beans)
    reach = max(abs(bx0), abs(bx1), abs(by0), abs(by1))
    if reach >= r:
        raise ValueError("The beans must stay inside the jar wall")
    area = pi * r**2
    bulk = area * dry
    print(
        f"{count} beans in {d['layers']} layers, dry bed {dry:g} cm ({bulk:.0f} ml bulk, {solid:.0f} ml of bean), clearance {r - reach:.2f} cm"
    )

    level = top + d["water_above"]
    fill = _vessel("Water", [(r - 0.002, wall), (r - 0.002, level)], water)
    liquid_mesh = bmesh.new()
    try:
        liquid_mesh.from_mesh(fill.data)
        measured = liquid_mesh.calc_volume()
    finally:
        liquid_mesh.free()
    expected = area * (level - wall)
    if not isclose(measured, expected, rel_tol=0.01):
        raise ValueError(f"Water mesh measures {measured:.1f} ml, expected {expected:.1f} ml")
    print(f"Water {d['water_above']:g} cm above the beans, level {level - wall:.1f} cm; column {measured:.0f} ml")

    tape_top = top
    strip = _strip("Tape strip", outer + 0.015, d["tape_width"], tape_top - d["tape_height"], tape_top, tape_finish)
    tape_z = [v.co.z for v in strip.data.vertices]
    if not isclose(max(tape_z), top, abs_tol=0.00001) or min(tape_z) < wall:
        raise ValueError("The top edge of the tape must lie on the top of the dry beans")
    print(f"Tape {d['tape_width']:g} by {d['tape_height']:g} cm, top edge at {top - wall:.2f} cm above the jar floor")
    _headroom(d, area, top, level)

    ruler_x = outer + d["ruler_width"] / 2
    _ruler(d, ruler_x, wood, ink)
    box("Table", (0, 0, -1), (140, 130, 2), table, 0.1)
    target = (1.6, 0, 5)
    light((-20, -11, 24), target, 7200, 15)
    light((14, 15, 22), target, 6500, 14)
    light((17, -15, 10), target, 2600, 12)
