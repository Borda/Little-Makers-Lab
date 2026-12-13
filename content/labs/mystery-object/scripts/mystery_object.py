"""Build the three toy choices on a branching question map.

Purpose: Give the lab opening a model of the paper map and its three reachable objects.
Scope: Read centimetres from the staged out/geometry.json and place a sphere, a cube and a rectangular block where the paper branches end. The marks indicate the branching structure and leave the written questions to the activity.
Usage: Run make model mystery-object or make render mystery-object from the repository root.
Outputs: Link the paper, its paths, the toy pieces and the lighting to the shared Blender scene and report fit measurements.
Failure: Any scene creation or label placement error stops the model before export.
Used by: Standalone lab proof and chapter cover preparation in the shared build workflow.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(points: list[tuple], ink: bpy.types.Material) -> None:
    """Lay down rounded marker lines that follow the paper surface."""
    path = bpy.data.curves.new("Marker stroke", type="CURVE")
    path.dimensions = "3D"
    path.bevel_depth = 0.045
    path.bevel_resolution = 2
    coordinates = path.splines.new("POLY")
    coordinates.points.add(len(points) - 1)
    for node, (x, y) in zip(coordinates.points, points):
        node.co = (x, y, 0.065, 1)
    path.materials.append(ink)
    bpy.context.collection.objects.link(bpy.data.objects.new("Decision map mark", path))


def assemble() -> None:
    """Place the three objects and verify they occupy distinct leaves on the sheet."""
    d = dimensions()
    width, length, thickness = d["sheet"]
    paper = material("Cream paper", (0.85, 0.76, 0.56), (15, 15, 15), 0.003)
    ink = material("Blue marker", (0.025, 0.16, 0.28), (10, 10, 10), 0.002)
    orange = material("Orange ball", (0.94, 0.25, 0.035), (16, 16, 16), 0.02)
    mint = material("Painted green wood", (0.06, 0.42, 0.19), (1.3, 12, 12), 0.03)
    blue = material("Painted blue wood", (0.04, 0.29, 0.68), (1.3, 12, 12), 0.03)
    box("A4 question map", (0, 0, thickness / 2), (width, length, thickness), paper, 0.004)
    left, middle, right = d["leaf_positions"]
    y = d["leaf_y"]
    radius = d["ball_diameter"] / 2
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=48, ring_count=32, radius=radius, location=(left, y, radius + thickness)
    )
    ball = bpy.context.object
    ball.name = "Round ball"
    ball.data.materials.append(orange)
    for face in ball.data.polygons:
        face.use_smooth = True
    edge = d["cube_edge"]
    cube = box("Cube", (middle, y, edge / 2 + thickness), (edge,) * 3, mint, 0.12)
    block_height = d["block"][2]
    block = box("Long block", (right, y, block_height / 2 + thickness), tuple(d["block"]), blue, 0.13)

    strokes: list[list[tuple[float, float]]] = [
        [(-5, 6), (-10, 2), (-10, -2)],
        [(-5, 6), (5, 2)],
        [(5, 2), (0, -1), (0, -2.5)],
        [(5, 2), (9.5, -1), (9.5, -3.1)],
        [(-10.6, -1.3), (-10, -2), (-9.4, -1.3)],
        [(-0.6, -1.8), (0, -2.5), (0.6, -1.8)],
        [(8.9, -2.4), (9.5, -3.1), (10.1, -2.4)],
        [(-5, 7.3), (-5, 7.8), (-4.2, 8.3), (-4.2, 9.0), (-5.1, 9.25), (-5.8, 8.8)],
        [(-5, 6.9), (-5, 6.83)],
        [(5, 3.5), (5, 4), (5.8, 4.5), (5.8, 5.2), (4.9, 5.45), (4.2, 5.0)],
        [(5, 3.1), (5, 3.03)],
    ]
    for points in strokes:
        _stroke(points, ink)

    graph = bpy.context.evaluated_depsgraph_get()
    previous_right = -width / 2
    for toy, expected in zip((ball, cube, block), ((2 * radius,) * 3, (edge,) * 3, d["block"])):
        fitted = toy.evaluated_get(graph)
        corners = [fitted.matrix_world @ Vector(vertex) for vertex in fitted.bound_box]
        bounds = [(min(axis), max(axis)) for axis in zip(*corners)]
        (start, end), (front, back), (base, _) = bounds
        if not (previous_right < start < end < width / 2 and -length / 2 < front < back < length / 2):
            raise ValueError(f"{toy.name} overlaps another leaf or leaves the paper")
        if not isclose(base, thickness, abs_tol=0.0001) or any(
            not isclose(high - low, size, abs_tol=0.0001) for (low, high), size in zip(bounds, expected)
        ):
            raise ValueError(f"{toy.name} has an unexpected size or vertical position")
        previous_right = end
        print(f"{toy.name} on sheet: {' × '.join(f'{size:g}' for size in expected)} cm, leaf x={toy.location.x:g} cm")
    surface = material("Muted teal desk", (0.18, 0.37, 0.39), (10, 10, 10), 0.013)
    box("Table", (0, 0, -1), (140, 110, 2), surface, 0.1)
    light((-20, -8, 35), (0, 0, 0), 18000, 25)
    light((22, 16, 26), (0, 0, 0), 7500, 29)
