"""Assemble three practice radar maps and check their revealed town sequence.

Purpose: Model a desk exercise where a sheet hides the third of three matching maps.
Scope: Read centimetres from the geometry configured for this lab. Use the same town pattern and band dimensions on each map.
Usage: Run make model tilted-rain to check the placement or make render tilted-rain to open the model in the shared studio.
Outputs: Add the model maps, town signs, precipitation bands and concealing sheet to the studio and print the map checks.
Failure: Raise ValueError if the cover cannot conceal the third frame or the frames do not meet the one-town rule.
Used by: The checked Blender model and the illustrated Czech and English lab openings.
"""

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that each band covers only the intended town and hide the final map."""
    data = dimensions()
    width, height = data["frame_size"]
    gap = data["frame_gap"]
    radii = data["band_radius"]
    cover_w, cover_h = data["cover_size"]
    if not width < cover_w < width + gap or cover_h <= height:
        raise ValueError("The sheet must hide the last map and clear the previous map")

    paper = material("Sage paper", (0.50, 0.66, 0.44), (8, 8, 8), 0.008)
    river = material("Pale blue river", (0.20, 0.49, 0.68), (8, 8, 8), 0.005)
    rain = material("Blue rain band", (0.025, 0.31, 0.66), (8, 8, 8), 0.008)
    dark = material("Town ink", (0.043, 0.057, 0.078), (8, 8, 8), 0)
    white = material("Blank covering paper", (0.89, 0.87, 0.79), (8, 8, 8), 0.005)
    table = material("Warm desk", (0.43, 0.20, 0.085), (0.8, 9, 8), 0.018)

    for index, centre in enumerate(data["band_centres"]):
        offset = (index - 1) * (width + gap)
        enclosed = [
            i for i, (x, y) in enumerate(data["towns"]) if ((x - centre) / radii[0]) ** 2 + (y / radii[1]) ** 2 < 1
        ]
        if enclosed != [index] or abs(centre) + radii[0] >= width / 2 or radii[1] >= height / 2:
            raise ValueError("Each band must lie on the map and cover just its target town")
        frame = box("Map card", (offset, 0, 0.08), (width, height, 0.16), paper, 0.04)
        if abs(frame.dimensions.x - width) > 0.01:
            raise ValueError("The map mesh must match its configured width")
        for a, b in ((-3.1, 0.5), (-2.3, 1.4), (-1.6, 2.5), (1.3, 3.5), (2.5, 4.1)):
            road = box("River segment", (offset + a, b - 3.4, 0.17), (1.65, 0.16, 0.02), river, 0.01)
            road.rotation_euler.z = 0.78
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=12, location=(offset + centre, 0, 0.18))
        band = bpy.context.object
        band.name = "Rain band"
        band.scale = (*radii, 0.07)
        band.data.materials.append(rain)
        for town, (x, y) in zip("ABCD", data["towns"], strict=True):
            bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.16, depth=0.04, location=(offset + x, y, 0.28))
            bpy.context.object.data.materials.append(dark)
            bpy.ops.object.text_add(location=(offset + x + 0.25, y + 0.10, 0.28))
            sign = bpy.context.object
            sign.data.body = town
            sign.data.size = 1.0
            sign.data.materials.append(dark)
        print(f"Map {index + 1}: band centre {centre:g} cm; town {'ABCD'[enclosed[0]]} under band.")

    cover = box("Covering sheet", (width + gap, 0, 0.38), (cover_w, cover_h, 0.13), white, 0.035)
    if cover.location.z - cover.dimensions.z / 2 <= 0.30:
        raise ValueError("The hiding paper must clear the markings")
    print(f"Frame {width:g} × {height:g} cm; hiding sheet overlaps {0.5 * (cover_w - width):.2f} cm on both sides.")
    box("Desk", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-20, -14, 33), (0, 0, 0), 11000, 25)
    light((17, 15, 30), (0, 0, 0), 7600, 20)
