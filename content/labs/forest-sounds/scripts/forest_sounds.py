"""Build the sketch map used to record the apparent location of forest sounds.

Purpose: Show a complete example of the paper listening map with two circles that divide it into three distance bands.
Scope: Draw the rings, orientation arrow and example marks in the shared Blender studio using
    centimetres. The radii are page dimensions. They have no conversion to distances on the ground.
Usage: Run make model forest-sounds or make lab forest-sounds from the project root.
Outputs: Add paper, a pencil, the drawn map and a lit tabletop. Print measured ring diameters and edge margins.
Failure: Raise ValueError if the ring geometry differs from the plan or fails to fit the sheet.
Used by: tools/studio.py prepares the opening render and publication preview for the sound map activity.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _stroke(name, xy, z, width, ink, closed=False):
    """Draw a pencil stroke on the sheet as a thin rounded curve."""
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions = "3D"
    data.bevel_depth = width / 2
    data.materials.append(ink)
    spline = data.splines.new("POLY")
    spline.points.add(len(xy) - 1)
    for point, (x, y) in zip(spline.points, xy, strict=True):
        point.co = (x, y, z, 1)
    spline.use_cyclic_u = closed
    stroke = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(stroke)
    return stroke


def assemble() -> None:
    """Place the sketch and verify the three usable bands and their margins."""
    d = dimensions()
    width, depth, thickness = d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]
    paper = material("Warm sketch paper", (0.96, 0.94, 0.87), (12, 11, 12), 0.004)
    grain = material("Dark teal tabletop", (0.074, 0.24, 0.23), (2, 8, 8), 0.08)
    ink = material("Graphite", (0.039, 0.048, 0.045), (12, 12, 12), 0.003)
    orange = material("Ochre pencil lacquer", (0.89, 0.43, 0.025), (18, 18, 18), 0.006)
    wood = material("Sharpened pencil wood", (0.60, 0.33, 0.13), (13, 13, 4), 0.022)
    box("Tabletop", (0, 0, -0.5), (72, 72, 1), grain, 0)
    sheet = box("A4 sheet", (-2.5, 0, thickness / 2), (width, depth, thickness), paper, 0.006)
    center_x = sheet.location.x
    radii = d["ring_radii"]
    if len(radii) != 2 or not 0 < radii[0] < radii[1]:
        raise ValueError("The map needs two circles for its three bands")
    for radius in radii:
        ring = _stroke(
            "Distance band",
            [(center_x + radius * cos(i * pi / 48), radius * sin(i * pi / 48)) for i in range(96)],
            thickness + 0.013,
            0.09,
            ink,
            closed=True,
        )
        bpy.context.view_layer.update()
        evaluated = ring.evaluated_get(bpy.context.evaluated_depsgraph_get())
        points = [evaluated.matrix_world @ vertex.co for vertex in evaluated.to_mesh().vertices]
        evaluated.to_mesh_clear()
        actual = max(p.x for p in points) - min(p.x for p in points) - ring.data.bevel_depth * 2
        margin = sheet.dimensions.y / 2 - max(abs(p.y) for p in points)
        if not isclose(actual, radius * 2, abs_tol=0.005) or margin < 2:
            raise ValueError(f"Ring diameter {actual:g} cm for {radius:g} cm radius, margin {margin:g} cm")
        print(f"Map ring: {actual:.2f} cm diameter; {margin:.2f} cm minimum page margin")

    marks: list[list[tuple[float, float]]] = [
        [(0, 0), (0, 3.1), (-0.6, 2.3)],
        [(0, 3.1), (0.6, 2.3)],
        [(-0.12, 0), (0.12, 0)],
        *([(-2.9 + i / 8, y + 0.3 * sin(i * pi / 8)) for i in range(17)] for y in (-0.9, -1.7)),
        *([(x, -4.8), (x, -3.4)] for x in (3.2, 4.0, 4.8)),
        [(6.4 + i / 8, 7.2 + 0.8 * abs(sin(i * pi / 10))) for i in range(21)],
    ]
    for path in marks:
        _stroke("Example graphite mark", [(x + center_x, y) for x, y in path], thickness + 0.026, 0.16, ink)

    length = d["pencil_core_length"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.34, depth=length, location=(15.4, 0, 0.31))
    pencil = bpy.context.object
    pencil.name = "Pencil shaft"
    pencil.rotation_euler.x = pi / 2
    pencil.data.materials.append(orange)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6, radius1=0.34, radius2=0.064, depth=1.5, location=(15.4, -length / 2 - 0.75, 0.31)
    )
    point = bpy.context.object
    point.name = "Sharpened wood"
    point.rotation_euler.x = pi / 2
    point.data.materials.append(wood)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.064, depth=0.27, location=(15.4, -length / 2 - 1.635, 0.31))
    graphite = bpy.context.object
    graphite.name = "Graphite tip"
    graphite.rotation_euler.x = pi / 2
    graphite.data.materials.append(ink)
    light((-12, -16, 25), (0, 0, 0), 7600, 20)
    light((10, 14, 25), (0, 0, 0), 5200, 20)
