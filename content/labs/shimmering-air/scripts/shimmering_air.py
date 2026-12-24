"""Build the shaded courtyard and check two views of one stationary edge.

Purpose: Give the heat-shimmer observation a realistic view of the same low target
    and sunlit paving seen from a sheltered position.
Scope: Make a static courtyard in centimetres. The checked lines are geometric
    sightlines from crouching and standing eye heights to the same fixed gate edge.
Usage: Run make model shimmering-air or make render shimmering-air from the repository root.
Outputs: Add shade, pavers and a closed gate to the shared studio scene.
Failure: Stop Blender if the viewpoints leave the shelter or the lines cross the paving.
Used by: Standalone and publication builds through the local Blender studio.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, material


def assemble() -> None:
    """Check that both eye heights have a clear view of the same gate edge."""
    spec = dimensions()
    distance, width = spec["viewing_distance"], spec["paving_width"]
    shade_depth, roof_height = spec["shade_depth"], spec["roof_height"]
    edge_height = spec["gate_bottom"]
    eye_x, gate_x = -distance / 2, distance / 2
    distance_from_step = 90

    plaster = material("Sage plaster", (0.32, 0.41, 0.31), (0.3, 0.3, 0.21), 0.18)
    paving = material("Warm paving", (0.46, 0.31, 0.20), (0.22, 0.18, 0.16), 0.27)
    grout = material("Warm grout", (0.22, 0.19, 0.14), (0.35, 0.42, 0.31), 0.08)
    timber = material("Covered patio timber", (0.34, 0.16, 0.073), (0.26, 0.31, 0.07), 0.12)
    gate_green = material("Dark green gate", (0.051, 0.19, 0.15), (3, 3, 2), 0.08)
    sand = material("Garden earth", (0.32, 0.26, 0.17), (0.14, 0.18, 0.19), 0.32)

    box("Courtyard ground", (0, 0, -9), (9000, 9000, 10), sand, 0)
    box("Paving base", (0, 0, -3), (distance + 200, width, 4), grout, 0)
    columns, rows = 12, 5
    tile_width, tile_depth = (distance + 200) / columns, width / rows
    for column in range(columns):
        for row in range(rows):
            x = -distance / 2 - 100 + (column + 0.5) * tile_width
            y = -width / 2 + (row + 0.5) * tile_depth
            box("Terracotta paver", (x, y, -0.5), (tile_width - 1.1, tile_depth - 1.1, 1), paving, 0.4)
    for y in (-90, 90):
        for x in (eye_x - distance_from_step, eye_x - distance_from_step + shade_depth):
            box("Shelter post", (x, y, roof_height / 2), (10, 10, roof_height), timber, 1)
    shade_centre = eye_x - distance_from_step + shade_depth / 2
    shade = box("Shade canopy", (shade_centre, 0, roof_height), (shade_depth + 24, 208, 12), timber, 2)
    for y in (-82, -41, 0, 41, 82):
        box("Canopy plank", (shade_centre, y, roof_height + 7), (shade_depth + 24, 39, 3), plaster, 0.6)
    for y in (-131, 131):
        box("Gate pillar", (gate_x + 12, y, 85), (31, 26, 170), plaster, 2)

    edge = box("Low gate rail", (gate_x + 2, 0, edge_height + 6), (4, 240, 12), gate_green, 0)
    box("Top gate rail", (gate_x + 2, 0, 140), (4, 240, 9), gate_green, 0.6)
    for y in range(-112, 113, 16):
        box("Gate picket", (gate_x + 5, y, 83), (4, 11, 126), gate_green, 0.6)

    # Work in world coordinates so positions reflect the actual mesh used in the render.
    bpy.context.view_layer.update()
    lower_edge = [edge.matrix_world @ vertex.co for vertex in edge.data.vertices]
    target = Vector((min(v.x for v in lower_edge), 0, min(v.z for v in lower_edge)))
    bounds = [shade.matrix_world @ vertex.co for vertex in shade.data.vertices]
    eyes = [Vector((eye_x, 0, height)) for height in spec["eye_heights"]]
    if not (
        isclose(target.x - eye_x, distance, abs_tol=0.01)
        and isclose(target.z, edge_height, abs_tol=0.01)
        and min(p.x for p in bounds) < eye_x < max(p.x for p in bounds)
        and 0 < target.z < eyes[0].z < eyes[1].z < min(p.z for p in bounds)
    ):
        raise ValueError("Both viewpoints must be under the canopy and see the gate above the paving")
    # Check that the solid canopy shades both eyes while the middle of the paving gets direct light.
    scene = bpy.context.scene
    depsgraph = bpy.context.evaluated_depsgraph_get()
    # The sun stands behind the viewer, as the card asks.
    to_sun = Vector((-0.45, -0.25, 1)).normalized()
    for eye in eyes:
        in_shade = scene.ray_cast(depsgraph, eye, to_sun)[0]
        sightline = target - eye
        blocked = scene.ray_cast(depsgraph, eye, sightline.normalized(), distance=sightline.length - 0.02)[0]
        if not in_shade or blocked:
            raise ValueError("Both viewpoints must be shaded with an unobstructed view of the same edge")
    if scene.ray_cast(depsgraph, Vector((0, 0, 0.1)), to_sun)[0]:
        raise ValueError("The paving midpoint should be in sunlight")
    print("Both viewpoints shaded and clear; paving midpoint sunlit")
    print(f"Gate edge {target.z:g} cm high at {distance:g} cm; eye heights {eyes[0].z:g} and {eyes[1].z:g} cm")
    midpoint = [eye.lerp(target, 0.5).z for eye in eyes]
    print(f"Midpoint clearance above paving: {midpoint[0]:g} and {midpoint[1]:g} cm")

    bpy.ops.object.light_add(type="SUN")
    sun = bpy.context.object
    sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.8
    sun.data.angle = 0.023
