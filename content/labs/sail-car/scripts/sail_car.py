"""Assemble a toy car with one paper sail that turns about its straw mast.

Purpose: Check the mast seat, sail clearance and projected width of three positions on a single chassis.
Scope: Read centimetres from out/geometry.json and model the visible toy, clay, straw and decorated paper. The
    cardboard fan is hand-held behind the marked line and is omitted from the close vehicle view.
Usage: Run make model sail-car or make lab sail-car from the repository root.
Outputs: Add the car, its diagonal sail and a contrasting floor to the Blender opening scene. Report clearances
    and projected widths for all three variants.
Failure: Raise ValueError when the clay, mast or sail cannot fit at the marked height or rotation.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _solid(name: str, vertices: list, faces: list, color, bevel: float = 0) -> bpy.types.Object:
    """Create one flat-faced part from its corners."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(color)
    if bevel:
        edge = part.modifiers.new("Rounded edges", "BEVEL")
        edge.width, edge.segments = bevel, 4
    return part


def _disc(name: str, center: tuple, radius: float, depth: float, color, *, axle: bool = False) -> bpy.types.Object:
    """Add a round part standing upright or lying along the axle."""
    turn = (pi / 2, 0, 0) if axle else (0, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=center, rotation=turn, vertices=64)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(color)
    return part


def _car(d: dict) -> float:
    """Build the toy car and return the height of its flat roof."""
    length, width, height = d["body"]
    base, radius, tread = d["ground_clearance"], d["wheel_diameter"] / 2, d["wheel_width"]
    red = material("Red toy shell", (0.72, 0.055, 0.035), (12, 12, 12), 0.003)
    tyre = material("Rubber", (0.035, 0.034, 0.042), (24, 24, 24), 0.008)
    hub = material("Pale wheel hub", (0.82, 0.84, 0.85), (12, 12, 12), 0.002)
    window = material("Pale blue window", (0.55, 0.76, 0.85), (12, 12, 12), 0.002, 0.2)
    lamp = material("Yellow lamp", (0.96, 0.62, 0.08), (12, 12, 12), 0.002)
    box("Toy body", (0, 0, base + height / 2), d["body"], red, 0.3)
    for x in (-d["axle_spacing"] / 2, d["axle_spacing"] / 2):
        for side in (-1, 1):
            y = side * (width + tread) / 2
            _disc("Toy wheel", (x, y, radius), radius, tread, tyre, axle=True)
            _disc("Wheel hub", (x, y + side * tread / 2, radius), 0.62, 0.1, hub, axle=True)
    for y in (-1.6, 1.6):
        box("Front lamp", (length / 2, y, base + height * 0.62), (0.1, 0.8, 0.5), lamp, 0.04)

    # The cabin narrows towards a flat roof.
    deck = base + height
    long, wide, tall = d["cabin"]
    flat, across = d["flat_roof"]
    roof = deck + tall
    low = [
        (-long / 2 + 0.2, -wide / 2),
        (long / 2 + 0.2, -wide / 2),
        (long / 2 + 0.2, wide / 2),
        (-long / 2 + 0.2, wide / 2),
    ]
    high = [(-flat / 2, -across / 2), (flat / 2, -across / 2), (flat / 2, across / 2), (-flat / 2, across / 2)]
    corners = [(x, y, deck) for x, y in low] + [(x, y, roof) for x, y in high]
    sides = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    _solid("Flat cabin roof", corners, [(3, 2, 1, 0), (4, 5, 6, 7), *sides], red, 0.1)
    panes = [
        (0, ((0.1, 0.46), (0.54, 0.9))),
        (2, ((0.1, 0.46), (0.54, 0.9))),
        (1, ((0.14, 0.86),)),
        (3, ((0.14, 0.86),)),
    ]
    outward = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    for side, spans in panes:
        a, b, c, e = (corners[i] for i in sides[side])
        for left, right in spans:
            pane = []
            for u, w in ((left, 0.2), (right, 0.2), (right, 0.82), (left, 0.82)):
                point = [(1 - w) * ((1 - u) * p + u * q) + w * ((1 - u) * s + u * r) for p, q, r, s in zip(a, b, c, e)]
                pane.append((point[0] + 0.03 * outward[side][0], point[1] + 0.03 * outward[side][1], point[2] + 0.01))
            _solid("Toy window", pane, [(0, 1, 2, 3)], window)
    return roof


def assemble() -> None:
    """Check the sail on its vertical axis before parking it diagonally."""
    d = dimensions()
    mast_height, mast_radius = d["mast_height"], d["mast_radius"]
    sail_width, gauge, sail_height = d["sail"]
    seat_width, seat_height = d["clay"]
    roof = _car(d)
    paper = material("White paper sail", (0.93, 0.93, 0.9), (18, 18, 18), 0.002)
    pencil = material("Blue drawn emblem", (0.09, 0.36, 0.75), (18, 18, 18), 0.002)
    straw = material("Cream paper straw", (0.98, 0.9, 0.66), (12, 12, 12), 0.002)
    clay = material("Green clay", (0.05, 0.42, 0.18), (22, 22, 22), 0.008)
    if seat_width >= min(d["flat_roof"]) or 2 * mast_radius >= seat_width:
        raise ValueError("Seat the mast securely on the flat cabin roof")

    # Half of the squashed ball sits above the roof and hides its own flat base.
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, roof), segments=48, ring_count=24)
    seat = bpy.context.object
    seat.name = "Clay seat"
    seat.scale = (seat_width / 2, seat_width / 2, seat_height)
    seat.data.materials.append(clay)
    bpy.ops.object.shade_smooth()
    _disc("Paper straw", (0, 0, roof + mast_height / 2), mast_radius, mast_height, straw)

    middle = roof + mast_height - sail_height / 2
    sail = box("Sail", (0, 0, middle), (gauge, sail_width, sail_height), paper, 0)
    points = [((3.2 if i % 2 == 0 else 1.45), i * pi / 5) for i in range(10)]
    star = _solid(
        "Drawn star", [(-gauge / 2 - 0.01, r * sin(a), r * cos(a)) for r, a in points], [tuple(range(10))], pencil
    )
    bpy.context.view_layer.update()
    # At every turn, the sail stays on the same mast and clears the clay seat.
    for angle in (*d["sail_turns"], 45):
        turn = radians(angle)
        for part in (sail, star):
            part.rotation_euler.z = turn
            part.location = (-(mast_radius + gauge / 2) * cos(turn), -(mast_radius + gauge / 2) * sin(turn), middle)
        bpy.context.view_layer.update()
        vertices = [sail.matrix_world @ vertex.co for vertex in sail.data.vertices]
        width = max(v.y for v in vertices) - min(v.y for v in vertices)
        clearance = min(v.z for v in vertices) - (roof + seat_height)
        if clearance <= 0 or not isclose(width, sail_width * cos(turn) + gauge * sin(turn), abs_tol=0.0001):
            raise ValueError("The sail needs to turn without touching the clay")
        print(f"Turn {angle} degrees: frontal width {width:.2f} cm, clearance {clearance:.2f} cm")

    floorboards(cool=True)
    light((-20, -23, 35), (0, 0, 3), 6500, 18)
    light((-38, -34, 26), (0, 0, 9), 5200, 16)
    light((15, 20, 20), (0, 0, 5), 3300, 17)
