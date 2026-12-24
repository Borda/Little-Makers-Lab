"""Model a plastic-bag octopus lying limp on a table beside a woollen sock.

Purpose: Show the finished toy before it is stroked and check that the strip fits the tube.
Scope: Read centimetres from dimensions.yaml. Eight film arms leave one end of a cardboard tube and come to rest on
    the table. The scene checks sizes, contacts and clearances only, never electric charge or movement.
Usage: Run make model bristling-plastic-octopus or make render bristling-plastic-octopus from the repository root.
Outputs: Add the tube, the film band and arms, tape, a drawn face, a sock and a table to the shared studio.
Failure: Raise ValueError when the strip does not close around the tube, an arm has the wrong length, sinks into the
    table or touches the sock.
Used by: The local studio workflow for the bristling-plastic-octopus opening.
"""

from math import cos, hypot, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _mesh(name: str, points: list, faces: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Add one smooth surface made from given points."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return part


def _pipe(name: str, ends: tuple, radii: tuple, height: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Add an open pipe along the x axis with a visible wall."""
    n = 96
    rings = [(ends[0], radii[0]), (ends[1], radii[0]), (ends[1], radii[1]), (ends[0], radii[1])]
    points = [(x, r * sin(2 * pi * j / n), height + r * cos(2 * pi * j / n)) for x, r in rings for j in range(n)]
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % 4 * n + (j + 1) % n, (k + 1) % 4 * n + j)
        for k in range(4)
        for j in range(n)
    ]
    return _mesh(name, points, faces, finish)


def _arm(d: dict, start: tuple, rest: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Lay one film ribbon from the ring to the table without stretching it."""
    length, width = d["strip_length"] - d["joined_edge"], d["strip_width"] / d["arms"]
    n, drop = 120, 10.0
    x, y, z = 0.0, start[0], start[1]
    rows = []
    travelled = 0.0
    for k in range(n + 1):
        s = min(1.0, k * length / n / drop)
        blend = s * s * (3 - 2 * s)
        ny, nz = start[0] + (rest[0] - start[0]) * blend, start[1] + (rest[1] - start[1]) * blend
        if k:
            side = hypot(ny - y, nz - z)
            forward = sqrt((length / n) ** 2 - side**2)
            x += forward
            travelled += hypot(forward, side)
        y, z = ny, nz
        turn = start[2] * (1 - blend)
        ripple = 0.03 * sin(x * 1.3 + start[2]) ** 2 * blend
        half = 0.96 * width / 2
        rows += [(x, y + half * e * cos(turn), z + ripple - half * e * sin(turn)) for e in (-1, 0, 1)]
    if not isclose(travelled, length, abs_tol=0.01):
        raise ValueError("An arm must keep the length cut from the strip")
    # The lowest arms start beside the table, so their edges may only rest on it.
    rows = [(px, py, max(pz, d["film"])) for px, py, pz in rows]
    faces = [(3 * k + e, 3 * k + e + 1, 3 * k + e + 4, 3 * k + e + 3) for k in range(n) for e in (0, 1)]
    return _mesh("Thin plastic arm", rows, faces, finish)


def _octopus(d: dict) -> list[bpy.types.Object]:
    """Assemble the tube, its film and its face with the rim of the tube at x = 0."""
    film, radius, length = d["film"], d["tube_diameter"] / 2, d["tube_length"]
    ring = radius + film
    lap = d["strip_width"] - 2 * pi * radius
    if not 0.5 <= lap <= 3:
        raise ValueError("The strip must close around the tube with a small overlap")
    if not 0 < d["joined_edge"] < length / 2:
        raise ValueError("The band must leave room for a face and a hand on the tube")
    card = material("Brown cardboard", (0.62, 0.4, 0.21), (3, 14, 14), 0.006)
    clear = material("Thin plastic film", (0.78, 0.9, 0.96), (5, 5, 5), 0.002, 0.3)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.72
    gold = material("Yellow sticky tape", (0.93, 0.6, 0.09), (5, 5, 5), 0.002)
    ink = material("Dark pen ink", (0.02, 0.04, 0.09), (8, 8, 8), 0)
    _pipe("Cardboard tube", (-length, 0), (radius, radius - 0.12), ring, card)
    _pipe("Plastic film band", (-d["joined_edge"], 0), (ring, radius), ring, clear)
    _pipe("Sticky tape ring", (-d["joined_edge"] - 0.8, -d["joined_edge"] + 0.7), (ring + 0.02, radius), ring, gold)

    def on_tube(x: float, around: float) -> tuple:
        """Return a point on the outside of the tube, measured along its skin from the top."""
        return x, radius * sin(around / radius), ring + radius * cos(around / radius)

    for side in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=32, ring_count=16, radius=0.36, location=on_tube(-6.8, side * 0.85 - 1)
        )
        eye = bpy.context.object
        eye.name = "Pen ink eye"
        eye.scale.z = 0.12
        eye.rotation_euler.x = -(side * 0.85 - 1) / radius
        eye.data.materials.append(ink)
    smile = bpy.data.curves.new("Pen ink smile", "CURVE")
    smile.dimensions = "3D"
    smile.bevel_depth = 0.09
    line = smile.splines.new("POLY")
    line.points.add(24)
    for k, node in enumerate(line.points):
        around = -1.0 + k / 12
        node.co = (*on_tube(-5.0 - 0.6 * around**2, around - 1), 1)
    smile.materials.append(ink)
    bpy.context.collection.objects.link(bpy.data.objects.new("Pen ink smile", smile))

    count = d["arms"]
    angles = [2 * pi * (i + 0.5) / count for i in range(count)]
    angles = [a - 2 * pi if a > pi else a for a in angles]
    order = sorted(angles, key=lambda a: (round(sin(a), 6), -cos(a)))
    return [
        _arm(
            d,
            (ring * sin(a), ring + ring * cos(a), a),
            ((k - (count - 1) / 2) * d["arm_pitch"], film + 0.03 * k),
            clear,
        )
        for k, a in enumerate(order)
    ]


def _sock(x: float, y: float) -> list[bpy.types.Object]:
    """Lay a knitted sock flat, with the outline and colours of the printed symbol."""
    red = material("Red wool sock", (0.8, 0.13, 0.08), (14, 14, 14), 0.02, finish="fabric")
    gold = material("Yellow wool sock", (0.93, 0.55, 0.08), (14, 14, 14), 0.02, finish="fabric")
    leg = [
        (27, 12),
        (50, 12),
        (50, 36),
        (50, 44),
        (43, 51.5),
        (25, 58.5),
        (12, 59),
        (8, 51),
        (15, 39.5),
        (24, 35.5),
        (27, 29),
    ]
    toe = [(16, 39), (22, 44), (25.5, 51), (25, 58.7), (12, 59.6), (7.5, 51)]
    heel = [(50.5, 34), (43, 36), (38, 44), (38, 53.6), (45, 51.5), (51, 43)]
    cuff = [(24.5, 5), (52.5, 5), (52.5, 16), (24.5, 16)]
    parts = []
    for name, outline, finish, thick in (
        ("leg", leg, red, 0.35),
        ("toe", toe, gold, 0.4),
        ("heel", heel, gold, 0.4),
        ("cuff", cuff, gold, 0.45),
    ):
        curve = bpy.data.curves.new(f"Wool sock {name}", "CURVE")
        curve.dimensions = "2D"
        curve.fill_mode = "BOTH"
        curve.extrude = thick / 2
        curve.bevel_depth = thick / 2
        curve.bevel_resolution = 5
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(outline) - 1)
        spline.use_cyclic_u = True
        for node, (px, py) in zip(spline.bezier_points, outline):
            node.co = ((px - 30) * 0.25, (32 - py) * 0.25, 0)
            node.handle_left_type = node.handle_right_type = "VECTOR" if name == "cuff" else "AUTO"
        curve.materials.append(finish)
        part = bpy.data.objects.new(f"Wool sock {name}", curve)
        part.location = (x, y, thick)
        bpy.context.collection.objects.link(part)
        parts.append(part)
    return parts


def assemble() -> None:
    """Lay the octopus and the sock on the table and check every clearance."""
    d = dimensions()
    arms = _octopus(d)
    if len(arms) != 8:
        raise ValueError("The octopus on the card has eight arms")
    tips = max(v.co.x for arm in arms for v in arm.data.vertices)
    low = min(v.co.z for arm in arms for v in arm.data.vertices)
    spread = max(v.co.y for arm in arms for v in arm.data.vertices) * 2
    sock = _sock(tips + d["table_gap"], 0)
    bpy.context.view_layer.update()
    near = min((part.matrix_world @ v.co).x for part in sock for v in part.to_mesh().vertices)
    if low < d["film"] - 0.001 or not isclose(low, d["film"], abs_tol=0.01):
        raise ValueError("The arms must rest on the table")
    if near <= tips:
        raise ValueError("The sock must not touch the arms before the test")
    maple = material("Maple tabletop", (0.72, 0.5, 0.3), (0.2, 9, 6), 0.008)
    box("Maple tabletop", (7, 0, -1.5), (120, 80, 3), maple, 0.3)
    light((-25, -35, 60), (5, 0, 0), 15000, 30)
    light((45, 20, 50), (5, 0, 0), 5000, 30)
    print(
        f"{len(arms)} arms of {d['strip_length'] - d['joined_edge']:g} × {d['strip_width'] / d['arms']:g} cm, "
        f"overlap {d['strip_width'] - pi * d['tube_diameter']:.1f} cm, lying width {spread:.1f} cm, "
        f"sock {near - tips:.1f} cm from the tips"
    )
