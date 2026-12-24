"""Build two marked paper cliffs and measure their layer shapes.

Purpose: Illustrate how fossil shapes link bands across a gap in a paper drawing.
Scope: Build a static tabletop scene in centimetres from out/geometry.json.
Usage: Run make model fossil-record from the repository root.
Outputs: Add the drawing, fossil marks and lighting to the shared Blender scene.
Failure: Raise if layers do not fit the paper or a fossil mark crosses a boundary.
Used by: The fossil-record lab model and print opening.
"""

from math import cos, isclose, sin

import bpy
from studio import box, dimensions, light, material

COLOURS = {
    "gold": (0.79, 0.51, 0.14),
    "green": (0.24, 0.39, 0.17),
    "brown": (0.54, 0.28, 0.16),
    "pale": (0.95, 0.94, 0.90),
}
DIGIT_STROKES = {
    "1": [[(-0.19, 0.18), (0, 0.36), (0, -0.37)], [(-0.22, -0.37), (0.22, -0.37)]],
    "2": [[(-0.23, 0.18), (-0.12, 0.35), (0.17, 0.35), (0.25, 0.18), (-0.22, -0.37), (0.25, -0.37)]],
    "3": [[(-0.22, 0.27), (0.2, 0.36), (0.22, 0.17), (-0.03, 0), (0.23, -0.1), (0.2, -0.31), (-0.22, -0.37)]],
    "4": [[(0.07, 0.36), (-0.25, -0.1), (0.28, -0.1)], [(0.12, 0.28), (0.12, -0.37)]],
}
FOSSILS = {
    "spiral": [[(i / 80 * cos(i / 5), i / 80 * sin(i / 5)) for i in range(49)]],
    "shell": [
        [(0, -0.53), (-0.66, 0.13), (-0.48, 0.4), (0, 0.54), (0.48, 0.4), (0.66, 0.13), (0, -0.53)],
        *[[(0, -0.46), (x, y)] for x, y in ((-0.39, 0.40), (0, 0.53), (0.39, 0.40))],
    ],
    "leaf": [
        [(-0.65, -0.38), (-0.38, 0.13), (0.07, 0.39), (0.64, 0.44), (0.42, 0), (0.02, -0.32), (-0.65, -0.38)],
        [(-0.65, -0.38), (0.64, 0.44)],
        [(-0.13, -0.05), (-0.21, 0.23)],
        [(0.13, 0.11), (0.43, -0.01)],
        [(0.29, 0.23), (0.22, 0.39)],
    ],
}


def _draw(name: str, strokes: list, x: float, y: float, z: float, ink: bpy.types.Material) -> bpy.types.Object:
    """Draw adjacent points with round ink strokes just above the paper."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.035
    curve.bevel_resolution = 2
    for stroke in strokes:
        line = curve.splines.new("POLY")
        line.points.add(len(stroke) - 1)
        for point, (dx, dy) in zip(line.points, stroke):
            point.co = (x + dx, y + dy, z, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)
    return obj


def _bounds(obj: bpy.types.Object, axis: int) -> tuple[float, float]:
    """Measure world bounds from the finished object's evaluated geometry."""
    measured = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    # Curve bounding boxes include padding. Measure the rendered ink stroke itself.
    mesh = measured.to_mesh()
    positions = [(measured.matrix_world @ vertex.co)[axis] for vertex in mesh.vertices]
    measured.to_mesh_clear()
    return min(positions), max(positions)


def assemble() -> None:
    """Place equal-width cliffs on the paper and verify the fossil and band fit."""
    d = dimensions()
    paper_width, paper_depth, thickness = d["paper"]
    width, gap = d["cliff_width"], d["cliff_gap"]
    ink = material("Dark pencil", (0.05, 0.030, 0.023), (15, 15, 8), 0.002)
    paper = material("Drawing paper", (0.91, 0.87, 0.77), (22, 22, 5), 0.009)
    box("Landscape A4 paper", (0, 0, thickness / 2), (paper_width, paper_depth, thickness), paper, 0)
    colours = {key: material(key, value, (9, 60, 2), 0.014) for key, value in COLOURS.items()}

    # Keep both cliff stacks intact but change layer colour and thickness across the gap.
    measured_inner_edges = []
    fossil_orders = []
    for side, sign in (("left", -1), ("right", 1)):
        layers = d[side]
        height = sum(layer[0] for layer in layers)
        centre = sign * (width + gap) / 2
        top = height / 2
        fossils = []
        for number, (layer_height, colour, fossil) in enumerate(layers, start=1):
            y = top - layer_height / 2
            layer = box(
                f"{side} band {number}",
                (centre, y, thickness + 0.001),
                (width, layer_height, 0.002),
                colours[colour],
                0,
            )
            x0, x1 = _bounds(layer, 0)
            y0, y1 = _bounds(layer, 1)
            if not (
                isclose(y1, top, abs_tol=0.0001)
                and abs(y0) < paper_depth / 2
                and max(abs(x0), abs(x1)) < paper_width / 2
            ):
                raise ValueError(f"{side} band {number} does not meet its neighbour or fit the sheet")
            marks = [
                _draw(f"{side} {number}", DIGIT_STROKES[str(number)], centre + 1.5 * sign, y, thickness + 0.034, ink)
            ]
            if fossil:
                fossils.append(fossil)
                marks.append(_draw(f"{side} {fossil}", FOSSILS[fossil], centre - 0.9 * sign, y, thickness + 0.034, ink))
            bpy.context.view_layer.update()
            for mark in marks:
                mx0, mx1 = _bounds(mark, 0)
                my0, my1 = _bounds(mark, 1)
                if not (x0 < mx0 < mx1 < x1 and y0 < my0 < my1 < y1):
                    raise ValueError(
                        f"{mark.name} bounds {mx0:g}, {mx1:g}, {my0:g}, {my1:g} extend outside band {x0:g}, {x1:g}, {y0:g}, {y1:g}"
                    )
            top = y0
        measured_inner_edges.append(x1 if sign < 0 else x0)
        fossil_orders.append(fossils)
    actual_gap = measured_inner_edges[1] - measured_inner_edges[0]
    if not isclose(actual_gap, gap, abs_tol=0.0001) or fossil_orders[0] != fossil_orders[1]:
        raise ValueError("Both drawing columns must meet the specified gap and fossil order")
    print(f"Cliff fit: {width:g} cm bands, {actual_gap:g} cm gap, three matching fossils inside their bands")
    table = material("Blue tabletop", (0.10, 0.26, 0.34), (11, 9, 5), 0.018)
    box("Table", (0, 0, -1), (120, 100, 2), table, 0.12)
    light((-20, 10, 38), (0, 0, 0), 18000, 25)
    light((25, -20, 32), (0, 0, 0), 7000, 24)
