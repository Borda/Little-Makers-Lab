"""Build matching stainless mugs for the ice and ice-plus-salt comparison.

Purpose: Show where the child can observe the outside wall with the mugs standing on the same tray.
Scope: Turn measured single-layer shells, check the inner chilled volume and make each mug's open handle.
    Sparse droplets and little crystals illustrate two kinds of exterior deposit for identification.
Usage: Run make model frost-patterns or make render frost-patterns from the repository root.
Outputs: Add two mugs, their tray, illustrated surface deposits and room lighting to the studio.
Failure: Raise a fit error if the ice crosses the shell, a handle misses the wall or either foot misses the tray.
Used by: The shared studio for the frost card. Surface details are examples and do not predict when frost appears.
"""

from math import cos, hypot, isclose, pi, sin
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mug(x, side, d, metal):
    """Turn an open steel shell with a solid base and add an outward-facing curved handle."""
    radius, h = d["cup_outer_radius"], d["cup_height"]
    wall, floor = d["cup_wall"], d["cup_floor"]
    section = [
        (radius - 0.22, 0),
        (radius, 0.19),
        (radius, h - 0.15),
        (radius + 0.07, h - 0.06),
        (radius + 0.065, h),
        (radius - wall, h),
        (radius - wall, floor),
    ]
    segments = 64
    vertices = [
        (x + r * cos(2 * pi * i / segments), r * sin(2 * pi * i / segments), z)
        for r, z in section
        for i in range(segments)
    ]
    faces = [tuple(reversed(range(segments)))]
    for ring in range(len(section) - 1):
        for i in range(segments):
            a = ring * segments + i
            b = ring * segments + (i + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    faces.append(tuple(range((len(section) - 1) * segments, len(section) * segments)))
    mesh = bpy.data.meshes.new("Single-wall steel mug")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mug = bpy.data.objects.new("Single-wall mug", mesh)
    bpy.context.collection.objects.link(mug)
    mesh.materials.append(metal)
    for face in mesh.polygons[1:-1]:
        face.use_smooth = True

    curve = bpy.data.curves.new("Open steel handle", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["handle_tube"]
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    arclength_steps = 24
    arc = curve.splines.new("POLY")
    arc.points.add(arclength_steps + 2)
    for i, point in enumerate(arc.points[1:-1]):
        angle = pi * (i / arclength_steps - 0.5)
        radial = d["handle_offset"] + d["handle_radius"] * cos(angle)
        point.co = (x + side * radial, 0, h * 0.54 + d["handle_radius"] * sin(angle), 1)
    join_x = x + side * (radius - wall / 2)
    for end, sign in ((0, -1), (-1, 1)):
        arc.points[end].co = (join_x, 0, h * 0.54 + sign * d["handle_radius"], 1)
    handle = bpy.data.objects.new("Open steel handle", curve)
    bpy.context.collection.objects.link(handle)
    curve.materials.append(metal)
    return mug, handle


def _ice(x, d, frozen, rng):
    """Scatter faceted chips inside each mug, reaching the same example fill height."""
    floor = d["cup_floor"]
    ice_top = floor + d["ice_fill"]
    radius = d["cup_outer_radius"] - d["cup_wall"]
    vertices, faces = [], []
    for i in range(96):
        theta = rng.uniform(0, 2 * pi)
        r = rng.uniform(0, radius - 0.7)
        px, py = r * cos(theta), r * sin(theta)
        z = ice_top if i < 38 else rng.uniform(floor + 1, ice_top)
        spread = rng.uniform(0.32, 0.53)
        angle = rng.uniform(0, pi)
        n = len(vertices)
        vertices.append((x + px, py, z - 0.9))
        for j in range(5):
            phi = angle + j * 2 * pi / 5
            vertices.append((x + px + spread * cos(phi), py + spread * sin(phi), z - rng.uniform(0.23, 0.44)))
        vertices.append((x + px + 0.13, py - 0.08, z))
        for j in range(5):
            a, b = n + j + 1, n + (j + 1) % 5 + 1
            faces.extend(((n, b, a), (a, b, n + 6)))
    mesh = bpy.data.meshes.new("Ice chips")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    chips = bpy.data.objects.new("Crushed ice", mesh)
    bpy.context.collection.objects.link(chips)
    for shade in frozen:
        mesh.materials.append(shade)
    for face in mesh.polygons:
        face.material_index = rng.randrange(len(frozen))
    return chips


def _surface(x, d, salt, finish, rng):
    """Make an illustrative wet or crystalline patch on the exterior facing the viewer."""
    base_radius = d["cup_outer_radius"]
    vertices, faces = [], []
    for _ in range(460 if salt else 68):
        angle = rng.uniform(-pi * 0.88, -pi * 0.04)
        z = rng.uniform(0.78, d["ice_fill"] + 0.35)
        n = len(vertices)
        size = rng.uniform(0.043, 0.13) if salt else rng.uniform(0.045, 0.105)
        for offset, up, radial in ((-size, 0, 0), (size, 0, 0), (0, -size, 0), (0, size, 0), (0, 0, size * 0.72)):
            a = angle + offset / base_radius
            r = base_radius + radial + 0.012
            vertices.append((x + r * cos(a), r * sin(a), z + up))
        faces.extend(((n, n + 2, n + 4), (n + 2, n + 1, n + 4), (n + 1, n + 3, n + 4), (n + 3, n, n + 4)))
    mesh = bpy.data.meshes.new("Exterior coating")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    dots = bpy.data.objects.new("Illustrative frost" if salt else "Illustrative dew", mesh)
    bpy.context.collection.objects.link(dots)
    mesh.materials.append(finish)


def assemble() -> None:
    """Check matching cup and ice dimensions and put the two examples side by side."""
    d = dimensions()
    tray_x, tray_y, lip = d["tray"]
    metal = material("Brushed stainless steel", (0.45, 0.48, 0.51), (2, 2, 49), 0.011, 0.28)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.91
    frozen = (
        material("Blue ice shadows", (0.33, 0.57, 0.69), (10, 10, 10), 0.012, 0.3),
        material("White ice facets", (0.78, 0.9, 0.95), (9, 9, 9), 0.015, 0.4),
    )
    crystals = material("White frost sparkles", (0.91, 0.97, 1), (20, 20, 20), 0.01, 0.23)
    dew = material("Water bead shadows", (0.11, 0.25, 0.31), (7, 7, 7), 0, 0.17)
    tray_mat = material("Terracotta tray", (0.49, 0.15, 0.069), (1, 1, 1), 0.01)
    table = material("Muted blue worktop", (0.26, 0.33, 0.4), (1, 1, 1), 0.026)
    tray = box("Tray floor", (0, 0, -0.24), (tray_x, tray_y, 0.48), tray_mat, 0.18)
    for side in (-1, 1):
        box("Tray side", (0, side * (tray_y / 2 - 0.26), lip / 2), (tray_x, 0.52, lip), tray_mat, 0.19)
        box("Tray end", (side * (tray_x / 2 - 0.26), 0, lip / 2), (0.52, tray_y - 1.04, lip), tray_mat, 0.19)
    box("Table", (0, 0, -0.98), (160, 160, 1), table, 0)
    rng = Random(43)
    radius, gap = d["cup_outer_radius"], d["cup_half_gap"]
    if gap <= radius + 0.07:
        raise ValueError("The two mug rims overlap")
    for side in (-1, 1):
        x = side * gap
        mug, handle = _mug(x, side, d, metal)
        ice = _ice(x, d, frozen, rng)
        _surface(x, d, side > 0, crystals if side > 0 else dew, rng)
        bpy.context.view_layer.update()
        foot = min(v.co.z for v in mug.data.vertices)
        top = max(v.co.z for v in mug.data.vertices)
        fill = max(v.co.z for v in ice.data.vertices) - d["cup_floor"]
        tray_top = max((tray.matrix_world @ Vector(v)).z for v in tray.bound_box)
        if not isclose(foot, tray_top, abs_tol=0.0001) or not isclose(top, d["cup_height"], abs_tol=0.0001):
            raise ValueError("The mug shell dimensions or footing do not match")
        if not (isclose(fill, d["ice_fill"], abs_tol=0.0001) and fill < top - d["cup_floor"]):
            raise ValueError("The ice fill must stay below the mug rim")
        if any(hypot(v.co.x - x, v.co.y) >= radius - d["cup_wall"] for v in ice.data.vertices):
            raise ValueError("Ice crosses the inner wall")
        inward = min(abs((handle.matrix_world @ Vector(v)).x - x) for v in handle.bound_box)
        outward = max(abs((handle.matrix_world @ Vector(v)).x) for v in handle.bound_box)
        if not (radius - d["cup_wall"] < inward < radius and outward < tray_x / 2 - 0.52):
            raise ValueError("Each handle must meet the side of its mug and stay above the tray")
        print(f"Mug {side:+}: {top - foot:.2f} cm high, {fill:.2f} cm ice depth, handle inset {radius - inward:.3f} cm")
    light((-21, -25, 40), (0, 0, 3), 2800, 22)
    light((17, 12, 31), (0, 0, 4), 1800, 21)
