"""Build the tray, moving paper and stationary spoon used in the rain comparison.

Purpose: Give the paper-motion trial a dimensioned tabletop scene and measurable positions for the drawings.
Scope: Place the paper at the starting point, check both travel directions and show one illustrative water drop
    between the spoon and the paper. Dark marks in the scene represent wet paper from the rightward trial.
Usage: Run make model rain-streaks or make render rain-streaks from the repository root.
Outputs: Add the tray, ruler, paper, pencil marks, spoon and laboratory lights to the local Blender scene.
Failure: Raise a fit error if a paper position leaves the tray, the ruler overlaps the paper or a drop misses it.
Used by: The shared studio for the weather activity. The scene depicts positions and does not model fluid motion.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the mesh envelope in the tabletop frame."""
    return [
        (min(values), max(values)) for values in zip(*(obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box))
    ]


def _spoon(radius, length, height, steel):
    """Make a shallow oval bowl with a rolled edge and a continuous rounded grip."""
    rx, ry, depth = radius
    rim = height
    rings = [(0.01, -depth), (0.52, -depth * 0.83), (0.89, -depth * 0.34), (1, 0), (0.985, 0.06)]
    segments = 48
    vertices = [
        (rx + rx * scale * cos(2 * pi * index / segments), ry * scale * sin(2 * pi * index / segments), rim + z)
        for scale, z in rings
        for index in range(segments)
    ]
    faces = [tuple(reversed(range(segments)))]
    for ring in range(len(rings) - 1):
        for index in range(segments):
            a = ring * segments + index
            b = ring * segments + (index + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    mesh = bpy.data.meshes.new("Oval spoon bowl")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bowl = bpy.data.objects.new("Spoon bowl", mesh)
    bpy.context.collection.objects.link(bowl)
    bowl.data.materials.append(steel)
    for face in mesh.polygons:
        face.use_smooth = True
    solid = bowl.modifiers.new("Metal thickness", "SOLIDIFY")
    solid.thickness = 0.07
    box("Spoon handle", (2 * rx + length / 2 - 0.2, 0, rim - 0.05), (length, 1.2, 0.18), steel, 0.085)
    return bowl


def _spot(name, position, radius, depth, finish):
    """Place a rounded drop or flattened wet patch with its own aspect ratio."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=position)
    drop = bpy.context.object
    drop.name = name
    drop.scale = (radius, radius, depth)
    drop.data.materials.append(finish)
    for face in drop.data.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Check all three trajectories of paper positions under one fixed release point."""
    d = dimensions()
    paper_x, paper_y, thickness = d["paper"]
    tray_x, tray_y, lip = d["tray"]
    ruler_x, ruler_y, ruler_z = d["ruler"]
    paper_finish = material("Brown absorbent paper", (0.68, 0.42, 0.19), (9, 9, 9), 0.014)
    tray_finish = material("Blue enamel", (0.023, 0.22, 0.32), (1, 1, 1), 0.009)
    maple = material("Maple ruler", (0.7, 0.46, 0.22), (0.3, 5, 5), 0.02)
    graphite = material("Graphite", (0.05, 0.049, 0.042), (1, 1, 1), 0)
    steel = material("Brushed spoon steel", (0.45, 0.49, 0.52), (0.8, 24, 24), 0.012, 0.23)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.84
    wet = material("Wet kraft", (0.31, 0.14, 0.048), (9, 9, 9), 0.004, 0.38)
    water = material("Drop glint", (0.12, 0.43, 0.67), (1, 1, 1), 0, 0.13)
    floor = box("Tray floor", (0, 0, -0.25), (tray_x, tray_y, 0.5), tray_finish, 0.19)
    for side in (-1, 1):
        box("Tray end", (side * (tray_x / 2 - 0.25), 0, lip / 2), (0.5, tray_y, lip), tray_finish, 0.15)
        box("Tray side", (0, side * (tray_y / 2 - 0.25), lip / 2), (tray_x - 1, 0.5, lip), tray_finish, 0.15)
    paper = box("Sliding paper", (0, 0, thickness / 2), d["paper"], paper_finish, 0.012)
    ruler_center_y = -paper_y / 2 - ruler_y / 2
    ruler = box("Thirty centimetre ruler", (0, ruler_center_y, ruler_z / 2), d["ruler"], maple, 0.07)
    for i in range(1 - int(ruler_x / 2), int(ruler_x / 2)):
        tick_length = 1.1 if i % 5 == 0 else 0.64
        box(
            "Centimetre mark",
            (i, -paper_y / 2 - tick_length / 2 - 0.13, ruler_z + 0.013),
            (0.044, tick_length, 0.026),
            graphite,
            0.007,
        )
    bpy.context.view_layer.update()
    (left, right), (near, far), (base, top) = _bounds(paper)
    if not isclose(right - left, paper_x, abs_tol=0.0001):
        raise ValueError("The sliding strip does not match the nominal length")
    if not isclose(base, _bounds(floor)[2][1], abs_tol=0.0001) or not isclose(
        near, _bounds(ruler)[1][1], abs_tol=0.0001
    ):
        raise ValueError("The paper needs to rest on the tray with its long edge against the ruler")
    bowl = _spoon(d["spoon_bowl_radius"], d["spoon_handle_length"], top + d["drop_height"], steel)
    bpy.context.view_layer.update()
    (tip, _), _, _ = _bounds(bowl)
    tip_z = min(v.co.z for v in bowl.data.vertices if isclose(v.co.x, tip, abs_tol=0.0001))
    if not isclose(tip, 0, abs_tol=0.0001) or not isclose(tip_z - top, d["drop_height"], abs_tol=0.0001):
        raise ValueError("Spoon tip needs to stay over the centre at the starting position")
    for direction in (0, 1, -1):
        positions = [direction * drop * d["step"] for drop in range(d["drops"])]
        for slide in positions:
            if not (-tray_x / 2 + 0.5 < left + slide < 0 < right + slide < tray_x / 2 - 0.5 and near < 0 < far):
                raise ValueError(f"Paper travel {slide} cm misses the fixed drop or crosses the tray edge")
        print(f"Paper centres: {positions} cm; mark positions: {[-x for x in positions]} cm")
    _spot("Drop in the air", (0, 0, top + d["drop_height"] * 0.62), 0.19, 0.245, water)
    for i in range(d["drops"]):
        _spot("Wet paper mark", (-i * d["step"], 0, top + 0.009), d["spot_radius"], 0.022, wet)
    table = material("Muted stone tabletop", (0.38, 0.45, 0.49), (1, 1, 1), 0.028)
    box("Table", (0, 0, -1.08), (160, 160, 1.16), table, 0)
    light((-30, -32, 60), (0, 0, 1), 3800, 29)
    light((25, 16, 40), (0, 0, 3), 2100, 20)
