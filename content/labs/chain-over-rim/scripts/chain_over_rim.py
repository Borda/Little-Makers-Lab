"""Check the staged bead-chain drop and render the initial configuration.

Purpose: Fit the storage tub, measuring wall, starting tail and catch bowl at both test heights.
Scope: Dimensions are centimetres. The layout represents the coiled chain with
its tail clipped to the rim immediately before release. It does not simulate
chain motion, establish fountain height or model contact forces.
Usage: Run make model chain-over-rim or make render chain-over-rim from the repository root.
Outputs: Add the table, tub, chain, clothespin, ruled wall, stool, bowl and studio lights.
Failure: Raise ValueError when the chain or tub does not fit, the wall can tip,
the tail meets the table edge or the raised bowl reaches the suspended end.
Used by: The shared Blender studio for this lab's geometry check and rendered cover.
"""

from itertools import pairwise
from math import cos, dist, pi, sin

import bpy
from studio import box, dimensions, light, material


def coil(d: dict) -> list[tuple]:
    """Lay the chain in flat spirals, alternately inwards and outwards, and end on top."""
    pitch, r = d["pitch"], d["bead"] / 2
    outer = d["dish"][0] / 2 - d["wall"] - 2 * r
    inner, gap = 1.2, 1.1 * d["bead"]
    centre = d["dish_edge"] - d["dish"][0] / 2
    beads: list[tuple] = []
    radius, turn, way, layer = outer, 0.0, -1, 0
    while len(beads) < int((d["chain_length"] - d["tail"]) / pitch):
        height = d["table_top"] + d["wall"] + r + layer * 2 * r
        beads.append((centre + radius * cos(turn), radius * sin(turn), height))
        turn += pitch / radius
        radius += way * gap * pitch / (2 * pi * radius)
        if not inner <= radius <= outer:
            radius, way, layer = min(max(radius, inner), outer), -way, layer + 1
    return beads


def check(d: dict) -> list[tuple]:
    """Measure every clearance the instructions rely on and return the packed chain."""
    rim = d["table_top"] + d["dish"][2]
    beads = coil(d)
    bowl_width, bowl_height = d["bowl"]
    if d["pitch"] <= d["bead"] or beads[-1][2] + d["bead"] / 2 > rim - 1:
        raise ValueError("The coiled chain needs a free centimetre below the rim")
    if d["dish_edge"] <= d["bead"] / 2 or rim - d["tail"] <= d["stand"] + bowl_height:
        raise ValueError("The table edge and the raised bowl must clear the initial tail")
    if d["back_edge"] >= d["back"][0] / 2 or d["stand_top"] > bowl_width:
        raise ValueError("The measuring wall must stand on the table and the bowl must cover the stool")
    if abs(d["bowl_offset"] - d["dish_edge"]) > bowl_width / 4:
        raise ValueError("The tail must point into the middle of the bowl")
    for floor in (0, d["stand"]):
        print(f"Rim to bowl base: {rim - floor:g} cm; tail to bowl rim: {rim - d['tail'] - floor - bowl_height:g} cm")
    top = d["line_step"] * int((d["sheet"][1] - d["dish"][2]) / d["line_step"])
    print(f"Coiled chain top below the rim: {rim - beads[-1][2] - d['bead'] / 2:.1f} cm")
    print(f"Highest ruled line above the rim: {top} cm")
    return beads


def basin(d: dict, bottom: float, finish: bpy.types.Material) -> None:
    """Turn the round catch bowl from its inner and outer profile."""
    radius, height = d["bowl"][0] / 2, d["bowl"][1]
    profile = [
        (0, 0),
        (0.45, 0),
        (0.75, 0.3),
        (0.94, 0.7),
        (1, 1),
        (0.96, 1),
        (0.9, 0.7),
        (0.71, 0.33),
        (0.42, 0.06),
        (0, 0.06),
    ]
    turns = 72
    points = [
        (
            d["bowl_offset"] + r * radius * cos(2 * pi * i / turns),
            r * radius * sin(2 * pi * i / turns),
            bottom + z * height,
        )
        for i in range(turns)
        for r, z in profile
    ]
    n = len(profile)
    faces = [
        (i * n + k, (i + 1) % turns * n + k, (i + 1) % turns * n + k + 1, i * n + k + 1)
        for i in range(turns)
        for k in range(n - 1)
    ]
    mesh = bpy.data.meshes.new("Catch bowl")
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new("Catch bowl", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Check both bowl positions and depict the clipped tail before release."""
    d = dimensions()
    beads = check(d)
    top, wall, edge, tail, stand = d["table_top"], d["wall"], d["dish_edge"], d["tail"], d["stand"]
    length, width, height = d["dish"]
    rim, r = top + height, d["bead"] / 2

    wood = material("Table wood", (0.53, 0.30, 0.13), (3, 10, 12), 0.01)
    stool = material("Stool wood", (0.62, 0.40, 0.20), (3, 10, 12), 0.01)
    coral = material("Coral plastic", (0.72, 0.16, 0.10), (8, 8, 8), 0)
    clear = material("Clear plastic", (0.66, 0.92, 0.96), (12, 12, 12), 0, 0.1)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.96
    steel = material("Steel", (0.46, 0.51, 0.56), (8, 8, 8), 0, 0.27)
    paper = material("White paper", (0.91, 0.91, 0.86), (7, 7, 7), 0)
    card = material("Yellow cardboard", (0.75, 0.48, 0.12), (7, 7, 7), 0)
    ink = material("Blue ink", (0.05, 0.18, 0.42), (8, 8, 8), 0)
    tape = material("Yellow tape", (0.92, 0.61, 0.11), (8, 8, 8), 0)
    peg = material("Peg wood", (0.78, 0.55, 0.30), (3, 10, 12), 0.005)

    box("Tabletop", (-34, 0, top - 1), (68, 52, 2), wood, 0.13)
    for x in (-62, -5):
        for y in (-22, 22):
            box("Table leg", (x, y, (top - 2) / 2), (4, 4, top - 2), wood, 0.12)
    seat, offset = d["stand_top"], d["bowl_offset"]
    box("Stool seat", (offset, 0, stand - 1), (seat, seat, 2), stool, 0.3)
    for x in (-1, 1):
        for y in (-1, 1):
            box(
                "Stool leg",
                (offset + x * (seat / 2 - 2), y * (seat / 2 - 2), (stand - 2) / 2),
                (2.6, 2.6, stand - 2),
                stool,
                0.15,
            )
    basin(d, stand, coral)

    middle = edge - length / 2
    box("Tub floor", (middle, 0, top + wall / 2), (length, width, wall), clear, 0.01)
    for side in (-1, 1):
        box("Tub end", (middle + side * (length - wall) / 2, 0, top + height / 2), (wall, width, height), clear, 0.01)
        box("Tub side", (middle, side * (width - wall) / 2, top + height / 2), (length, wall, height), clear, 0.01)
    box("Front tape", (middle, -width / 2 - 1.2, top + 0.03), (4, 2.8, 0.05), tape, 0)
    box("Front tape on tub", (middle, -width / 2 - 0.03, top + 0.8), (4, 0.05, 1.6), tape, 0)
    box("Rear tape on tub", (edge - length - 0.03, 0, top + 0.8), (0.05, 4, 1.6), tape, 0)
    box("Rear tape", (edge - length - 1.2, 0, top + 0.03), (2.8, 4, 0.05), tape, 0)

    # The ruled sheet stands behind the tub with line zero level with its rim.
    back_x, back_y, back_z = d["back"]
    front = width / 2 + 0.6
    centre = d["back_edge"] - back_x / 2
    box("Cereal box", (centre, front + back_y / 2, top + back_z / 2), (back_x, back_y, back_z), card, 0.1)
    sheet_x, sheet_z = d["sheet"]
    box("Ruled sheet", (centre, front - 0.02, top + sheet_z / 2), (sheet_x, 0.04, sheet_z), paper, 0)
    for i in range(int((sheet_z - height) / d["line_step"]) + 1):
        thick = 0.34 if i == 0 else 0.13
        box("Ruled line", (centre - 1, front - 0.05, rim + i * d["line_step"]), (sheet_x - 4, 0.03, thick), ink, 0)
    for value in (0, 10, 20):
        bpy.ops.object.text_add(
            location=(centre + sheet_x / 2 - 1.1, front - 0.06, rim + value - 0.6), rotation=(pi / 2, 0, 0)
        )
        label = bpy.context.object
        label.data.body, label.data.size, label.data.align_x = str(value), 1.9, "CENTER"
        label.data.materials.append(ink)

    # The clothespin holds the chain on the rim until the adult lifts it off.
    for x in (edge - wall - 0.35, edge + d["bead"] + 0.35):
        box("Clothespin jaw", (x, 0, rim + 1.6), (0.6, 1.1, 7), peg, 0.12)
    bpy.ops.mesh.primitive_torus_add(
        location=(edge + 0.13, 0, rim + 2.2), rotation=(pi / 2, 0, 0), major_radius=0.75, minor_radius=0.13
    )
    bpy.context.object.data.materials.append(steel)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=16, ring_count=10)
    bead = bpy.context.object
    bead.data.materials.append(steel)
    for face in bead.data.polygons:
        face.use_smooth = True
    # Lead the last coil up the inner wall, over the rim and down outside.
    route = [
        beads[-1],
        (edge - wall - r, 0, rim - 1),
        (edge - wall / 2, 0, rim + r),
        (edge + r, 0, rim),
        (edge + r, 0, rim - tail),
    ]
    positions = list(beads)
    for start, stop in pairwise(route):
        steps = max(1, round(dist(start, stop) / d["pitch"]))
        positions += [
            tuple(a + (b - a) * k / steps for a, b in zip(start, stop, strict=True)) for k in range(1, steps + 1)
        ]
    for location in positions:
        copy = bead.copy()
        copy.location = location
        bpy.context.collection.objects.link(copy)
    bpy.data.objects.remove(bead, do_unlink=True)

    floor = material("Linoleum", (0.56, 0.67, 0.62), (8, 8, 11), 0.01)
    box("Floor", (-15, 0, -0.5), (180, 160, 1), floor, 0)
    for position, power in [((-16, -32, 125), 11000), ((38, -7, 110), 8000)]:
        light(position, (0, 0, 70), power * 1.5, 29)
