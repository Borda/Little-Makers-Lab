"""Build the three-hole sorter and check the paper ball fit for each trial.

Purpose: Give the lab opening a dimensioned view of the hinged sorter plate and catch box.
Scope: Read centimetres from the isolated lab's out/geometry.json. Cut three apertures in a corrugated plate,
    measure their walls with mesh rays and compare them with three evaluated ball meshes.
Usage: Run make model diameter-sorter or make render diameter-sorter from the repository root.
Outputs: Populate the shared Blender scene with the assembled sorter and print the ordered pass results.
Failure: Raise an error on inconsistent measured openings, insufficient box clearance or incorrect sorting order.
Used by: Standalone lab proof and chapter cover preparation in the shared build workflow.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _openings(plate: bpy.types.Object, centres: list[float], sizes: list[float]) -> list[float]:
    """Cut each opening and verify its measured diameter along both plate axes."""
    measured = []
    for x, size in zip(centres, sizes):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=size / 2, depth=2, location=(x, 0, plate.location.z))
        cutter = bpy.context.object
        bpy.context.view_layer.objects.active = plate
        opening = plate.modifiers.new("Circular cut", "BOOLEAN")
        opening.operation = "DIFFERENCE"
        opening.object = cutter
        bpy.ops.object.modifier_apply(modifier=opening.name)
        bpy.data.objects.remove(cutter, do_unlink=True)

        origin = Vector((x, 0, 0))
        walls = []
        for direction in (Vector((1, 0, 0)), Vector((-1, 0, 0)), Vector((0, 1, 0)), Vector((0, -1, 0))):
            hit, contact, _, _ = plate.ray_cast(origin, direction)
            if not hit or not isclose((contact - origin).dot(direction), size / 2, abs_tol=0.0001):
                raise ValueError(f"Unverified aperture wall for hole {size:g} cm")
            walls.append((contact - origin).dot(direction))
        measured.append(walls[0] + walls[1])
    return measured


def assemble() -> None:
    """Check that the plate spans the bin and each ball reaches its first fitting hole."""
    d = dimensions()
    plate_width, plate_depth, plate_thickness = d["plate"]
    width, depth, height = d["bin_inside"]
    wall = d["bin_wall"]
    cardboard = material("Natural corrugated carton", (0.50, 0.26, 0.11), (20, 6, 28), 0.022)
    panel = material("Honey brown lid", (0.64, 0.38, 0.16), (20, 6, 28), 0.014)
    tape = material("Paper masking tape", (0.91, 0.72, 0.29), (15, 15, 15), 0.009)
    box("Box floor", (0, 0, wall / 2), (width + 2 * wall, depth + 2 * wall, wall), cardboard, 0.035)
    for sign in (-1, 1):
        z = height / 2 + wall
        box("Long box wall", (0, sign * (depth + wall) / 2, z), (width, wall, height), cardboard, 0.025)
        box("Short box wall", (sign * (width + wall) / 2, 0, z), (wall, depth + 2 * wall, height), cardboard, 0.025)
    rim = height + wall
    plate = box("Cardboard sorter plate", (0, 0, rim + plate_thickness / 2), tuple(d["plate"]), panel, 0)
    if plate_width < width + 2 * wall or plate_depth < depth + 2 * wall:
        raise ValueError("The lid must span and rest on all the walls")
    centres = d["hole_centres"]
    openings = _openings(plate, centres, d["hole_diameters"])

    # Align the rear edge with the box so one tape hinge can bridge both surfaces.
    back = depth / 2 + wall
    plate.location.y = back - plate_depth / 2
    box("Masking tape along lid hinge", (0, back - 0.485, rim + plate_thickness + 0.015), (16, 1, 0.03), tape, 0)
    box("Masking tape on rear wall", (0, back + 0.015, rim - 0.35), (16, 0.03, 1.36), tape, 0)
    for x, opening in zip(centres, openings):
        if abs(x) + opening / 2 >= width / 2 or abs(plate.location.y) + opening / 2 >= depth / 2:
            raise ValueError(f"Box wall obstructs aperture {opening:g} cm")
    margins = [width / 2 - abs(x) - opening / 2 for x, opening in zip(centres, openings)]
    near_wall = (depth - max(openings)) / 2 - abs(plate.location.y)
    print(f"Smallest side clearance beneath an aperture: {min(*margins, near_wall):.2f} cm")

    colours = [(0.96, 0.26, 0.04), (0.13, 0.47, 0.23), (0.04, 0.25, 0.63)]
    for index, (x, size, colour) in enumerate(zip(d["ball_x"], d["ball_diameters"], colours)):
        pulp = material(f"Scrap paper ball {index + 1}", colour, (5, 5, 5), 0.09)
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=64, ring_count=32, radius=size / 2, location=(x, d["ball_y"], size / 2)
        )
        ball = bpy.context.object
        ball.name = f"Paper ball {size:g} cm"
        ball.data.materials.append(pulp)
        for face in ball.data.polygons:
            face.use_smooth = True
        diameter = max(ball.dimensions)
        passes = [diameter < opening for opening in openings]
        if not isclose(diameter, size, abs_tol=0.0001) or passes != [step >= index for step in range(len(openings))]:
            raise ValueError(f"Unexpected pass pattern {passes} for ball {size:g} cm")
        if height <= diameter:
            raise ValueError("The largest ball must fit fully below the plate")
        print(
            f"Ball {diameter:g} cm first fits hole {openings[index]:g} cm; diametral clearance {openings[index] - diameter:g} cm"
        )
    surface = material("Blue grey laminate", (0.22, 0.39, 0.48), (9, 9, 9), 0.007)
    box("Table", (0, 0, -1), (135, 120, 2), surface, 0.08)
    light((-20, -14, 33), (0, 0, 5), 19000, 25)
    light((20, 17, 26), (0, 0, 5), 8000, 22)
