"""Build the tabletop water clock and check the outlet and collection geometry.

Purpose: Give the illustrator the vessel, supports, marks and catching bowl at their working scale.
Scope: Read centimetres from out/geometry.json and place a notional water stream. The stream and marks show
    assembly and reading position. Outlet flow, timing and the shape of the emerging jet need a physical trial.
Usage: Run make model water-clock or make render water-clock from the project root.
Outputs: Add the clock, bowl and support to the shared studio and print the opening and mark clearances.
Failure: Raise ValueError if the outlet does not clear the vessel wall or the bowl and support do not fit.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, sqrt, tau

import bpy
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material

_SEGMENTS = 96


def _vessel(name, x, profile, finish):
    """Join profile rings to make a vessel with a solid floor and an open top."""
    n = _SEGMENTS
    vertices = [(x + r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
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
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _outlet(body, x, z, diameter, wall):
    """Bore a side outlet and verify that the evaluated mesh has a clear opening."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=diameter / 2, depth=4 * wall, location=(x, 0, z))
    cutter = bpy.context.object
    cutter.rotation_euler.y = pi / 2
    modifier = body.modifiers.new("Outlet", "BOOLEAN")
    modifier.object = cutter
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    along = Vector((1, 0, 0))
    start = Vector((x - 2 * wall, 0, z))
    if body.ray_cast(start, along, distance=4 * wall)[0]:
        raise ValueError("The outlet must pass through the wall")
    if not body.ray_cast(start + Vector((0, diameter, 0)), along, distance=4 * wall)[0]:
        raise ValueError("Keep the wall beside the outlet")
    bore = [v.co.z for v in body.data.vertices if abs(v.co.x - x) <= wall + 0.01 and abs(v.co.z - z) < diameter]
    if not isclose(max(bore) - min(bore), diameter, abs_tol=0.005):
        raise ValueError("The bore diameter differs from the intended drill size")


def assemble() -> None:
    """Check all four levels and show the clock at the start line."""
    d = dimensions()
    r, h, wall = d["body_diameter"] / 2, d["body_height"], d["wall"]
    stand_w, stand_d, base = d["stand"]
    outlet_z = base + d["opening_height"]
    bowl_r, bowl_h = d["bowl_radius"], d["bowl_height"]
    levels = d["water_levels"]
    x, bowl_x = -10.0, 6.0
    # The vessel stands at the edge of the box, so the stream clears it.
    edge = x + r + 0.25
    stand_x = edge - stand_w / 2
    outlet_x = x + r
    if min(stand_w, stand_d) < 2 * r or bowl_x - bowl_r - 0.1 <= edge:
        raise ValueError("Keep the container on its stand and the bowl clear of the stand")
    if not h > levels[0] > levels[1] > levels[2] > levels[3] > d["opening_height"] > wall:
        raise ValueError("Each level must fit inside the vessel and above the outlet")
    # Use the long reach of an ideal horizontal stream to check where the bowl sits.
    ideal_hits = [outlet_x + 2 * sqrt((v - d["opening_height"]) * (outlet_z - bowl_h)) for v in levels]
    clearance = min(bowl_r - abs(hit - bowl_x) for hit in ideal_hits)
    if clearance < 1:
        raise ValueError("The bowl must cover the illustrative stream at each marked level")
    if pi * (bowl_r - 0.4) ** 2 * (bowl_h - 0.45) < 2000:
        raise ValueError("The bowl must hold at least 2 litres")
    plastic = material("Clear molded plastic", (0.53, 0.86, 1), (1, 1, 1), 0)
    clear_wall(plastic)
    water = material("Water", (0.08, 0.51, 0.83), (1, 1, 1), 0)
    # A stronger tint keeps the waterline and the stream legible at card size.
    liquid(water, (0.3, 0.7, 0.92), ripple=0.02, transmission=0.6)
    top = base + h
    body = _vessel(
        "Clear plastic clock",
        x,
        [
            (r - 0.10, base),
            (r, base + 0.15),
            (r, top - 0.28),
            (r + 0.11, top - 0.14),
            (r + 0.08, top),
            (r - wall, top),
            (r - wall, base + wall),
        ],
        plastic,
    )
    _outlet(body, outlet_x, outlet_z, d["opening_diameter"], wall)
    fill = _vessel("Water", x, [(r - wall - 0.01, base + wall), (r - wall - 0.01, base + levels[0])], water)
    if not isclose(max(v.co.z for v in fill.data.vertices) - base, levels[0], abs_tol=0.001):
        raise ValueError("The opening scene must show the starting level")

    teal = material("Deep teal plastic", (0.012, 0.27, 0.25), (1, 1, 1), 0, 0.18)
    _vessel(
        "Molded plastic catch bowl",
        bowl_x,
        [
            (bowl_r - 0.25, 0),
            (bowl_r, 0.35),
            (bowl_r, bowl_h - 0.32),
            (bowl_r + 0.10, bowl_h - 0.16),
            (bowl_r + 0.06, bowl_h),
            (bowl_r - 0.4, bowl_h),
            (bowl_r - 0.4, 0.45),
        ],
        teal,
    )
    _vessel("Collected water", bowl_x, [(bowl_r - 0.41, 0.46), (bowl_r - 0.41, 0.65)], water)
    kraft = material("Kraft stand", (0.68, 0.41, 0.18), (18, 8, 3), 0.01)
    box("Stand", (stand_x, 0, base / 2), (stand_w, stand_d, base), kraft, 0.1)
    tape = material("Masking tape", (0.98, 0.82, 0.35), (9, 9, 9), 0.002)
    ink = material("Marker ink", (0.028, 0.045, 0.06), (1, 1, 1), 0)
    box("Marking strip", (x, -r, base + 6.5), (1.9, 0.1, 12.4), tape, 0.04)
    # Only the start line is visible. Later marks would give the answer away before the test.
    box("Start line", (x, -r - 0.07, base + levels[0]), (1.6, 0.032, 0.13), ink, 0.01)
    gaps = [a - b for a, b in pairwise(levels)]
    print(
        f"Outlet {d['opening_diameter'] * 10:g} mm. Mark gaps {[round(g * 10) for g in gaps]} mm. Catch margin {clearance:.2f} cm."
    )

    # The curve shows the stream's direction and the bowl that catches it. It is drawn thicker than the real one.
    stream = bpy.data.curves.new("Water jet", "CURVE")
    stream.dimensions = "3D"
    stream.bevel_depth = 0.14
    stream.bevel_resolution = 4
    stream.use_fill_caps = True
    route = stream.splines.new("POLY")
    route.points.add(32)
    for i, point in enumerate(route.points):
        u = i / 32
        point.co = (outlet_x + 14 * u, 0, outlet_z * (1 - u**2) + 0.65 * u**2, 1)
    obj = bpy.data.objects.new("Water jet", stream)
    bpy.context.collection.objects.link(obj)
    stream.materials.append(water)
    surface = material("Warm off-white table", (0.82, 0.74, 0.57), (4, 4, 4), 0.006)
    box("Table", (0, 0, -0.5), (300, 300, 1), surface, 0)
    light((-20, -32, 45), (0, 0, 9), 11800, 25)
    light((25, 16, 40), (0, 0, 10), 7200, 22)
