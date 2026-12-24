"""Build the common ramp and check the toy car's release position.

Purpose: Check the fixed starting geometry used for the comparison of rollout over two floor surfaces.
Scope: Read centimetres from out/geometry.json and place an unpowered toy car, stiff board, supporting book,
    release mark and a carpet patch. The carpet depicts one run and represents the visible section near the ramp.
Usage: Run make model surface-race or make lab surface-race from the repository root.
Outputs: Add the carpet setup and surface reference to the studio and report the rise, ramp width and wheel span.
Failure: Raise ValueError if the low ramp edge misses the surface or the starting wheel positions miss the ramp.
Used by: tools/studio.py during local model checks and illustrated opening builds.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def assemble() -> None:
    """Seat the toy car on a marked ramp over a short carpet patch."""
    d = dimensions()
    length, width, thickness = d["ramp"]
    radius, tyre_width = d["wheel"]
    body_length, body_width, body_height = d["car"]
    painted = material("Red toy paint", (0.78, 0.055, 0.04), (16, 16, 16), 0.003)
    glass = material("Dark teal glazing", (0.018, 0.20, 0.26), (10, 10, 10), 0.002, 0.35)
    rubber = material("Black rubber", (0.03, 0.04, 0.055), (30, 30, 30), 0.005)
    rim = material("Silver moulded hub", (0.60, 0.65, 0.69), (16, 16, 16), 0.003)
    birch = material("Birch board", (0.77, 0.54, 0.29), (1.3, 24, 20), 0.012)
    tape = material("Yellow masking tape", (0.93, 0.56, 0.08), (20, 20, 20), 0.004)
    binding = material("Blue book cover", (0.038, 0.23, 0.42), (15, 15, 18), 0.012)
    pile = material("Teal carpet", (0.10, 0.47, 0.47), (15, 10, 25), 0.09)
    surface = d["sample"][2]
    floorboards()
    box("Carpet patch", (0, 0, surface / 2), d["sample"], pile, 0.075)

    angle = asin(d["rise"] / length)
    angle_cos = cos(angle)
    ramp_frame = Matrix.Translation(Vector((-10, 0, surface + length * sin(angle) / 2)))
    ramp_frame = ramp_frame @ Matrix.Rotation(angle, 4, "Y")
    before = set(bpy.context.scene.objects)
    ramp = box("Ramp board", (0, 0, -thickness / 2), d["ramp"], birch, 0)
    release = d["release_x"]
    release_axle = release + d["axle_spacing"] / 2
    box("Axle release mark", (release_axle, 0, 0.014), (0.30, width, 0.027), tape, 0.006)
    deck_bottom = radius * 1.17
    box("Toy car chassis", (release, 0, deck_bottom + body_height / 2), d["car"], painted, 0.18)
    box("Toy car body", (release, 0, deck_bottom + body_height + 0.42), (body_length, body_width, 1.1), painted, 0.45)
    box("Cab glazing", (release - 0.8, 0, deck_bottom + body_height + 1.18), (4.4, 3.25, 1.34), glass, 0.42)
    box("Cab roof", (release - 1.0, 0, deck_bottom + body_height + 1.87), (3.4, 2.85, 0.24), painted, 0.10)
    wheels = []
    for axle in (release_axle, release - d["axle_spacing"] / 2):
        for side in (-1, 1):
            y = side * (body_width + tyre_width) / 2
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=64, radius=radius, depth=tyre_width, location=(axle, y, radius), rotation=(pi / 2, 0, 0)
            )
            wheel = bpy.context.object
            wheel.name = "Toy tyre"
            wheel.data.materials.append(rubber)
            wheels.append(wheel)
            bpy.ops.mesh.primitive_cylinder_add(
                radius=radius * 0.60,
                depth=0.07,
                location=(axle, y + side * tyre_width / 2, radius),
                rotation=(pi / 2, 0, 0),
            )
            bpy.context.object.name = "Moulded wheel hub"
            bpy.context.object.data.materials.append(rim)
    bpy.context.view_layer.update()
    wheel_points = [wheel.matrix_world @ vertex.co for wheel in wheels for vertex in wheel.data.vertices]
    span = max(v.y for v in wheel_points) - min(v.y for v in wheel_points)
    if span >= width or max(abs(v.x) for v in wheel_points) >= length / 2:
        raise ValueError("Both pairs of wheels must fit on the ramp at the release mark")
    if not isclose(min(v.z for v in wheel_points), 0, abs_tol=0.0001):
        raise ValueError("The wheels must sit on the rolling surface")
    for obj in set(bpy.context.scene.objects) - before:
        obj.matrix_world = ramp_frame @ obj.matrix_world
    top_edges = [ramp.matrix_world @ v.co for v in ramp.data.vertices if abs(v.co.z - thickness / 2) < 0.0001]
    if not isclose(min(v.z for v in top_edges), surface, abs_tol=0.0001):
        raise ValueError("The low rolling edge must meet the floor without a step")
    measured_rise = max(v.z for v in top_edges) - surface
    if not isclose(measured_rise, d["rise"], abs_tol=0.0001):
        raise ValueError("The ramp rise differs from the stated rise")
    # The book's inner edge supports the ramp 1 cm from its upper end.
    support_edge = min(v.x for v in top_edges) + 1
    book_height = measured_rise - (thickness + sin(angle)) / angle_cos
    book_x = support_edge - d["book_length"] / 2
    box("Supporting book", (book_x, 0, surface + book_height / 2), (d["book_length"], 16, book_height), binding, 0.10)
    bottom_edges = [ramp.matrix_world @ v.co for v in ramp.data.vertices if v.co.z < 0]
    upper_bottom = max(bottom_edges, key=lambda v: v.z)
    bottom_at_support = upper_bottom.z - (support_edge - upper_bottom.x) * sin(angle) / angle_cos
    if not isclose(surface + book_height, bottom_at_support, abs_tol=0.0001):
        raise ValueError("The book must meet the underside of the ramp")
    # One strip holds the upper end to the book.
    book_top = surface + book_height
    head = min(v.x for v in top_edges)
    head_top = surface + measured_rise
    box("Head tape on book", (head - 0.8, 0, book_top + 0.015), (1.6, 4, 0.03), tape, 0.01)
    box(
        "Head tape over edge", (head - 0.015, 0, (book_top + head_top) / 2), (0.03, 4, head_top - book_top), tape, 0.005
    )
    grip = box("Head tape on board", (0.7 - length / 2, 0, 0.014), (1.4, 4, 0.027), tape, 0.006)
    grip.matrix_world = ramp_frame @ grip.matrix_world
    # Two tabs hold the foot outside the wheel tracks. The rolling edge stays free of tape.
    foot = max(v.x for v in top_edges)
    tab_width = 2
    tab_y = width / 2 - tab_width / 2 - 0.3
    if tab_y - tab_width / 2 <= span / 2:
        raise ValueError("The foot tape must stay outside the wheel tracks")
    for side in (-1, 1):
        box("Foot tape", (foot + 0.75, side * tab_y, surface + 0.015), (1.5, tab_width, 0.03), tape, 0.01)
        tab = box("Foot tape on board", (length / 2 - 0.6, side * tab_y, 0.014), (1.2, tab_width, 0.027), tape, 0.006)
        tab.matrix_world = ramp_frame @ tab.matrix_world
    print(f"Ramp {length:g} x {width:g} cm rises {measured_rise:.2f} cm over the surface. Wheel span {span:.2f} cm.")
    light((-20, -24, 37), (0, 0, 1), 9000, 25)
    light((18, 19, 31), (0, 0, 1), 6500, 22)
