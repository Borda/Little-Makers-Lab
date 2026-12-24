"""Build the tray, taped ruler, paper strip, dropper and cup used in the rain comparison.

Purpose: Give the paper-motion trial a dimensioned tabletop scene and measurable positions for the drawings.
Scope: Place the crease of the strip beside the middle of the ruler and check both travel directions.
    One dark mark on the crease shows the first drop only, so the scene does not reveal the result.
Usage: Run make model rain-streaks or make render rain-streaks from the repository root.
Outputs: Add the tray, ruler, tape, paper, dropper, cup and laboratory lights to the local Blender scene.
Failure: Raise a fit error if a paper position leaves the tray, the ruler overlaps the paper or a drop misses it.
Used by: The shared studio for the weather activity. The scene depicts positions and does not model fluid motion.
"""

from math import isclose, pi

import bpy
from geometry import box_bounds
from studio import box, dimensions, light, material


def _round(name, position, radii, length, finish, turn=(0, 0, 0)):
    """Add a smooth cone or cylinder whose first radius lies at its lower or left end."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=48, radius1=radii[0], radius2=radii[1], depth=length, location=position, rotation=turn
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _dropper(position, length, finishes):
    """Lay a dropper on the tray with its tip on the left and its rubber bulb on the right."""
    x, y, floor = position
    glass, rubber, collar = finishes
    z = floor + 0.85
    along = (0, pi / 2, 0)
    _round("Dropper tip", (x + length * 0.1, y, z), (0.16, 0.5), length * 0.2, glass, along)
    _round("Dropper barrel", (x + length * 0.38, y, z), (0.5, 0.5), length * 0.36, glass, along)
    _round("Dropper collar", (x + length * 0.6, y, z), (0.85, 0.85), length * 0.09, collar, along)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(x + length * 0.8, y, z))
    bulb = bpy.context.object
    bulb.name = "Dropper bulb"
    bulb.scale = (length * 0.2, 0.84, 0.84)
    bulb.data.materials.append(rubber)
    for face in bulb.data.polygons:
        face.use_smooth = True


def _cup(position, size, finishes):
    """Stand a tapered cup on the tray, with a rolled rim and water just below it."""
    x, y, floor = position
    radius, height = size
    enamel, water = finishes
    _round("Cup", (x, y, floor + height / 2), (radius * 0.76, radius), height, enamel)
    _round("Water in the cup", (x, y, floor + height + 0.02), (radius * 0.9, radius * 0.9), 0.05, water)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=radius * 0.96, minor_radius=0.17, major_segments=64, location=(x, y, floor + height + 0.05)
    )
    rim = bpy.context.object
    rim.name = "Cup rim"
    rim.data.materials.append(enamel)
    for face in rim.data.polygons:
        face.use_smooth = True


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
    tray_c = d["tray_center_y"]
    ruler_x, ruler_y, ruler_z = d["ruler"]
    paper_finish = material("Brown absorbent paper", (0.68, 0.42, 0.19), (9, 9, 9), 0.014)
    tray_finish = material("Pale enamel", (0.66, 0.76, 0.81), (1, 1, 1), 0.009)
    maple = material("Maple ruler", (0.7, 0.46, 0.22), (0.3, 5, 5), 0.02)
    crease_finish = material("Crease", (0.34, 0.18, 0.07), (1, 1, 1), 0)
    tape_finish = material("Paper tape", (0.86, 0.79, 0.58), (9, 9, 9), 0.008)
    graphite = material("Graphite", (0.05, 0.049, 0.042), (1, 1, 1), 0)
    glass = material("Clear dropper", (0.62, 0.8, 0.9), (1, 1, 1), 0, 0.12)
    rubber = material("Red rubber", (0.75, 0.1, 0.07), (1, 1, 1), 0.002, 0.45)
    cup_finish = material("Blue cup enamel", (0.09, 0.36, 0.68), (1, 1, 1), 0.002, 0.3)
    wet = material("Wet kraft", (0.31, 0.14, 0.048), (9, 9, 9), 0.004, 0.38)
    water = material("Water", (0.12, 0.43, 0.67), (1, 1, 1), 0, 0.13)
    floor = box("Tray floor", (0, tray_c, -0.25), (tray_x, tray_y, 0.5), tray_finish, 0.19)
    for side in (-1, 1):
        box("Tray end", (side * (tray_x / 2 - 0.25), tray_c, lip / 2), (0.5, tray_y, lip), tray_finish, 0.15)
        box("Tray side", (0, tray_c + side * (tray_y / 2 - 0.25), lip / 2), (tray_x - 1, 0.5, lip), tray_finish, 0.15)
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
    tape_x, tape_y, tape_z = d["tape"]
    for side in (-1, 1):
        box("Tape", (side * ruler_x / 2, ruler_center_y, ruler_z + 0.04), (tape_x, tape_y, tape_z), tape_finish, 0.01)
        box(
            "Tape end",
            (side * (ruler_x / 2 + tape_x / 4), ruler_center_y, ruler_z / 2),
            (tape_x / 2, tape_y, ruler_z),
            tape_finish,
            0.05,
        )
    box("Crease", (0, 0, thickness + 0.004), (0.09, paper_y, 0.008), crease_finish, 0)
    bpy.context.view_layer.update()
    (left, right), (near, far), (base, top) = box_bounds(paper)
    if not isclose(right - left, paper_x, abs_tol=0.0001):
        raise ValueError("The sliding strip does not match the nominal length")
    if not isclose(base, box_bounds(floor)[2][1], abs_tol=0.0001) or not isclose(
        near, box_bounds(ruler)[1][1], abs_tol=0.0001
    ):
        raise ValueError("The paper needs to rest on the tray with its long edge against the ruler")
    if box_bounds(ruler)[1][0] < tray_c - tray_y / 2 + 0.5 or ruler_x / 2 + tape_x / 2 > tray_x / 2 - 0.5:
        raise ValueError("The taped ruler needs to lie inside the tray rim")
    for direction in (0, 1, -1):
        positions = [direction * drop * d["step"] for drop in range(d["drops"])]
        for slide in positions:
            if not (-tray_x / 2 + 0.5 < left + slide < 0 < right + slide < tray_x / 2 - 0.5 and near < 0 < far):
                raise ValueError(f"Paper travel {slide} cm misses the fixed drop or crosses the tray edge")
        print(f"Paper centres: {positions} cm; mark positions: {[-x for x in positions]} cm")
    _spot("First wet mark", (0, 0, top + 0.009), d["spot_radius"], 0.022, wet)
    _dropper((1, 9, base), d["dropper_length"], (glass, rubber, rubber))
    _cup((-11, 9.5, base), d["cup"], (cup_finish, water))
    table = material("Muted stone tabletop", (0.38, 0.45, 0.49), (1, 1, 1), 0.028)
    box("Table", (0, 0, -1.08), (160, 160, 1.16), table, 0)
    light((-30, -32, 60), (0, 0, 1), 3800, 29)
    light((25, 16, 40), (0, 0, 3), 2100, 20)
