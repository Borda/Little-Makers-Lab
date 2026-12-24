"""Assemble the folded mountain and the rain-shadow counters.

Purpose: Show the start of the tabletop route with all six counters in a low tub beside foot A.
Scope: Read centimetres from the prepared geometry record. A single folded sheet forms the mountain. The
    counters follow the activity's rules and carry no prediction about how much rain a real mountain receives.
Usage: Run make model rain-shadow or make render rain-shadow from the repository root.
Outputs: Add the paper model, removable tape, blue counters and cup to the studio.
Failure: Reject a sheet that cannot span the required base or a cup that cannot carry all six counters.
Used by: The local standalone model and publication render workflow.
"""

from math import atan2, cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cup(centre: tuple[float, float], d: dict, clay: bpy.types.Material) -> bpy.types.Object:
    """Build the base, inner wall and outer wall of the cup as one profile mesh."""
    radius = d["cup_inner_diameter"] / 2
    wall = d["cup_wall"]
    height = d["cup_height"]
    radius_at_foot = radius - 0.12
    profile = [
        (radius_at_foot, 0),
        (radius + wall, 0.17),
        (radius + wall, height - 0.09),
        (radius + wall / 2, height),
        (radius, height - 0.08),
        (radius, wall),
    ]
    count = 64
    vertices = [
        (centre[0] + r * cos(2 * pi * k / count), centre[1] + r * sin(2 * pi * k / count), z)
        for r, z in profile
        for k in range(count)
    ]
    faces: list[tuple[int, ...]] = [
        (row * count + k, row * count + (k + 1) % count, (row + 1) * count + (k + 1) % count, (row + 1) * count + k)
        for row in range(len(profile) - 1)
        for k in range(count)
    ]
    faces.extend((tuple(reversed(range(count))), tuple(range((len(profile) - 1) * count, len(profile) * count))))
    mesh = bpy.data.meshes.new("Cup walls and base")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup carrying the moisture counters", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(clay)
    for face in mesh.polygons[:-2]:
        face.use_smooth = True
    return cup


def _counter(x: float, y: float, base: float, d: dict, blue: bpy.types.Material) -> bpy.types.Object:
    """Place one broad round moisture counter on its supporting surface."""
    radius = d["counter_diameter"] / 2
    height = d["counter_thickness"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=height, location=(x, y, base + height / 2))
    token = bpy.context.object
    token.name = "Moisture counter"
    token.data.materials.append(blue)
    edge = token.modifiers.new("Soft edge", "BEVEL")
    edge.width = height * 0.16
    edge.segments = 3
    return token


def _letter(name: str, side: int, half_base: float, height: float, lift: float, ink: bpy.types.Material) -> None:
    """Write the name of a slope on its middle, readable from the front."""
    location = (side * half_base / 2, 3, height / 2 + lift)
    bpy.ops.object.text_add(location=location, rotation=(0, side * atan2(height, half_base), 0))
    label = bpy.context.object
    label.name = f"Slope letter {name}"
    label.data.body = name
    label.data.size = 5
    label.data.extrude = 0.005
    label.data.offset = 0.06
    label.data.align_x = "CENTER"
    label.data.align_y = "CENTER"
    label.data.materials.append(ink)


def assemble() -> None:
    """Check the fold length and stack capacity before placing the rain counters."""
    d = dimensions()
    span, width, thickness = d["paper"]
    half_base = d["feet_spacing"] / 2
    if half_base >= span / 2:
        raise ValueError("The folded sheet must rise above the table")
    height = sqrt((span / 2) ** 2 - half_base**2)
    profile = [(-half_base, thickness / 2), (0, height + thickness / 2), (half_base, thickness / 2)]
    vertices = [(x, y, z) for x, z in profile for y in (-width / 2, width / 2)]
    mesh = bpy.data.meshes.new("Single A4 mountain sheet")
    mesh.from_pydata(vertices, [], [(0, 2, 3, 1), (2, 4, 5, 3)])
    mesh.update()
    mountain = bpy.data.objects.new("Folded paper mountain", mesh)
    bpy.context.collection.objects.link(mountain)
    sheet = material("Green pastel cardstock", (0.18, 0.43, 0.28), (10, 10, 10), 0.02)
    mountain.data.materials.append(sheet)
    solidify = mountain.modifiers.new("Cardstock thickness", "SOLIDIFY")
    solidify.thickness = thickness
    solidify.offset = 0

    yellow = material("Masking tape", (0.92, 0.62, 0.13), (11, 11, 11), 0.01)
    pencil = material("Graphite stop marks", (0.08, 0.11, 0.09), (13, 13, 13), 0.01)
    for side in (-1, 1):
        for y in (-width / 2 + 2, width / 2 - 2):
            box("Anchor tape across foot", (side * half_base, y, 0.037), (1.7, 2.3, 0.074), yellow, 0.013)
        for distance in d["stop_distances"]:
            fraction = distance / (span / 2)
            marker = box(
                "Uphill stop",
                (
                    side * half_base * fraction,
                    -width / 2 + d["marker_inset"] + d["marker_length"] / 2,
                    height * (1 - fraction) + thickness,
                ),
                (0.28, d["marker_length"], 0.02),
                pencil,
                0.007,
            )
            marker.rotation_euler.y = side * atan2(height, half_base)
        _letter("A" if side < 0 else "B", side, half_base, height, thickness, pencil)

    first_slope = (mesh.vertices[2].co - mesh.vertices[0].co).length
    second_slope = (mesh.vertices[4].co - mesh.vertices[2].co).length
    if not all(isclose(slope, span / 2, abs_tol=0.0001) for slope in (first_slope, second_slope)):
        raise ValueError("The assembled mountain must use both halves of the original sheet")
    print(
        f"Fold fit verified: {d['feet_spacing']:g} cm across the feet, {height:.2f} cm peak, two {first_slope:.2f} cm slopes"
    )

    blue = material("Water-blue discs", (0.025, 0.26, 0.73), (11, 11, 11), 0.024)
    pale = material("Pale water-blue discs", (0.22, 0.55, 0.9), (11, 11, 11), 0.024)
    clay = material("Golden reusable cup", (0.91, 0.52, 0.08), (11, 11, 11), 0.011, 0.36)
    x, y = -half_base - 6.5, -8
    _cup((x, y), d, clay)
    # Two loose layers of three spread across the floor, so that all six stay in view.
    for index in range(d["counter_count"]):
        angle = 2 * pi * index / 3 + (pi / 3 if index > 2 else 0)
        reach = 1.55 if index > 2 else 1.6
        base = d["cup_wall"] + index * (d["counter_thickness"] + 0.01)
        token = _counter(x + reach * cos(angle), y + reach * sin(angle), base, d, pale if index % 2 else blue)
    bpy.context.view_layer.update()
    stack_height = d["counter_count"] * token.dimensions.z
    if token.dimensions.x >= d["cup_inner_diameter"] or stack_height >= d["cup_height"] - d["cup_wall"]:
        raise ValueError("All six counters must fit flat in the cup")
    print(
        f"Cup fit verified: {token.dimensions.x:.2f} cm discs, {stack_height:.2f} cm stacked, {d['cup_inner_diameter']:g} cm inside"
    )
    table = material("Pale sand worktop", (0.78, 0.73, 0.63), (9, 9, 9), 0.014)
    box("Table", (0, 0, -0.6), (150, 150, 1.2), table, 0.12)
    light((-24, -16, 29), Vector((0, 0, 3)), 11800, 24)
    light((16, 13, 26), Vector((0, 0, 3)), 6500, 18)
