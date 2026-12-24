"""Lay out three practice rain maps with a paper cloud and check which town each cloud covers.

Purpose: Model a desk exercise where one rain map lies face up and two later maps lie face down.
Scope: Read centimetres from the geometry configured for this lab. Use the same towns and cloud size on each map.
Usage: Run make model tilted-rain to check the placement or make render tilted-rain to open the model in the shared studio.
Outputs: Add the first map, the two blank backs and the loose cloud to the studio and print the map checks.
Failure: Raise ValueError if a cloud leaves its map, covers another town or moves by an unequal step.
Used by: The checked Blender model and the illustrated Czech and English lab openings.
"""

import bpy
from studio import box, dimensions, light, material


def cloud(name: str, x: float, y: float, z: float, radii: list[float], surface: bpy.types.Material) -> None:
    """Add one flat oval cloud with its middle at the given place."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1, depth=1, location=(x, y, z))
    item = bpy.context.object
    item.name = name
    item.scale = (*radii, 0.03)
    item.data.materials.append(surface)


def write(body: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Add flat lettering centred on the given place."""
    bpy.ops.object.text_add(location=(x, y, z))
    sign = bpy.context.object
    sign.data.body = body
    sign.data.size = 1.15
    sign.data.align_x = "CENTER"
    sign.data.align_y = "CENTER"
    sign.data.materials.append(ink)


def covered(towns: list[list[float]], centre: list[float], radii: list[float]) -> list[int]:
    """List the towns under a cloud."""
    return [
        i for i, (x, y) in enumerate(towns) if ((x - centre[0]) / radii[0]) ** 2 + ((y - centre[1]) / radii[1]) ** 2 < 1
    ]


def check(data: dict) -> None:
    """Check the town under each cloud, the equal steps and the half step."""
    width, height = data["frame_size"]
    radii, centres, towns = data["band_radius"], data["band_centres"], data["towns"]
    for index, centre in enumerate(centres):
        if covered(towns, centre, radii) != [index]:
            raise ValueError("Each cloud must cover just its own town")
        if abs(centre[0]) + radii[0] >= width / 2 or abs(centre[1]) + radii[1] >= height / 2:
            raise ValueError("Each cloud must lie on the map")
        print(f"Map {index + 1}: cloud centre {centre} cm; town {data['town_names'][index]} under the cloud.")
    first, second, third = centres
    if any(abs((b - a) - (c - b)) > 1e-6 for a, b, c in zip(first, second, third, strict=True)):
        raise ValueError("Both steps must have the same length and direction")
    half = [(b + c) / 2 for b, c in zip(second, third, strict=True)]
    if covered(towns, half, radii) != [3]:
        raise ValueError("Half a step must bring the cloud over the fourth town only")


def assemble() -> None:
    """Check the maps, then lay out the face-up map, the pile of backs and the loose cloud."""
    data = dimensions()
    check(data)
    width, height = data["frame_size"]
    radii = data["band_radius"]

    paper = material("Pale green map", (0.62, 0.74, 0.50), (8, 8, 8), 0.004)
    river = material("Pale blue river", (0.20, 0.49, 0.68), (8, 8, 8), 0.004)
    rain = material("Blue cloud", (0.24, 0.55, 0.82), (8, 8, 8), 0.004)
    dark = material("Town ink", (0.02, 0.03, 0.05), (8, 8, 8), 0)
    white = material("Blank paper back", (0.89, 0.88, 0.84), (8, 8, 8), 0.004)
    table = material("Light desk", (0.62, 0.42, 0.24), (0.8, 9, 8), 0.018)

    left = -(width + data["frame_gap"] + data["pile_shift"][0]) / 2
    right = left + width + data["frame_gap"]
    frame = box("First map", (left, 0, 0.04), (width, height, 0.06), paper, 0.02)
    if abs(frame.dimensions.x - width) > 0.01:
        raise ValueError("The map mesh must match its configured width")
    for x, y, angle in ((0.2, -3.0, 0.45), (1.6, -2.7, 0.05), (3.0, -2.55, 0.15), (4.2, -2.4, 0.05)):
        bend = box("River segment", (left + x, y, 0.08), (1.55, 0.26, 0.02), river, 0.01)
        bend.rotation_euler.z = angle
    centre = data["band_centres"][0]
    cloud("Printed cloud", left + centre[0], centre[1], 0.09, radii, rain)
    for index, (x, y) in enumerate(data["towns"]):
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.17, depth=0.03, location=(left + x, y, 0.13))
        bpy.context.object.data.materials.append(dark)
        below = index == 3
        write(data["town_names"][index], left + x + (0 if below else 0.75), y - (0.75 if below else 0), 0.14, dark)
    write("14:00", left - 3.2, -2.75, 0.10, dark)

    shift_x, shift_y = data["pile_shift"]
    box("Last map, face down", (right + shift_x, shift_y, 0.04), (width, height, 0.06), white, 0.02)
    write("14:20", right + shift_x, shift_y - 2.7, 0.09, dark)
    box("Second map, face down", (right, 0, 0.12), (width, height, 0.06), white, 0.02)
    write("14:10", right, -2.7, 0.17, dark)
    cloud("Paper cloud", left, -5, 0.04, radii, rain)

    box("Desk", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-20, -14, 33), (0, 0, 0), 11000, 25)
    light((17, 15, 30), (0, 0, 0), 7600, 20)
