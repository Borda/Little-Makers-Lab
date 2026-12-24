"""Build the loose overhand knot and two slipped-knot trials for the lab opening.

Purpose: Show the working loop and identify whether a tip or a fold goes through it before tension is applied.
Scope: Read the cord diameter, target centre-line length, tape width and spacing from the lab geometry. The fibre material is
    illustrative and the routed strands show loose configurations on a tabletop.
Usage: Run make model knot-strength to check the arrangement and make render knot-strength to produce its opening.
Outputs: Add the three checked cords with a taped tying end, a matte surface and lights to the scene used by the shared studio.
Failure: Raise an error if the three centre lines differ in length, extend below the table or overlap adjacent rows.
Used by: The lab's standalone models and the local Blender rendering pipeline.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

_LOOP = [
    (-1.9, -0.5, 0.16),
    (-0.55, -0.4, 0.16),
    (0.25, -0.20, 0.52),
    (1.1, 0, 0.16),
    (1.43, 0.7, 0.16),
    (0.75, 1.55, 0.16),
    (-0.40, 1.55, 0.16),
    (-0.96, 0.80, 0.16),
    (-0.55, -0.40, 0.55),
    (0.0, -0.92, 0.16),
    (0.25, -0.20, 0.16),
]

_END = [(0.56, 0.35, 0.35), (1.43, 0.7, 0.55), (2.12, 0.8, 0.16)]
_FOLD = [(0.61, 0.56, 0.24), (0.97, 0.39, 0.27), (0.80, -0.06, 0.16), (0.64, -0.47, 0.16), (1.90, -0.65, 0.16)]


def _cord(
    label: str,
    points: list[tuple[float, float, float]],
    length: float,
    radius: float,
    y: float,
    fiber: bpy.types.Material,
    tape: bpy.types.Material,
) -> tuple[float, float]:
    """Route one cord and use equal terminal extensions to match its specified length."""
    curve = bpy.data.curves.new(label, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.resolution_u = 32
    curve.materials.append(fiber)
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) + 1)

    def set_centres(ends: float) -> None:
        """Place path controls with the specified extra length at each free end."""
        left = (points[0][0] - ends, points[0][1], points[0][2])
        right = (points[-1][0] + ends, points[-1][1], points[-1][2])
        for node, (x, offset, z) in zip(spline.bezier_points, [left, *points, right]):
            node.co = (x, y + offset, z)
            node.handle_left_type = "AUTO"
            node.handle_right_type = "AUTO"
        # Match the extension and the adjoining tangent, leaving the central knot unchanged.
        for terminal, adjoining in ((0, 1), (-1, -2)):
            for idx in (terminal, adjoining):
                node = spline.bezier_points[idx]
                node.handle_left_type = "FREE"
                node.handle_right_type = "FREE"
                distance = min(0.35, ends / 3)
                node.handle_left = node.co - Vector((distance, 0, 0))
                node.handle_right = node.co + Vector((distance, 0, 0))

    set_centres(1)
    extension = 1 + (length - spline.calc_length()) / 2
    if extension <= 0.4:
        raise ValueError(f"{label}: cord too short to leave free ends")
    set_centres(extension)
    obj = bpy.data.objects.new(label, curve)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.update()
    measured = spline.calc_length()
    if not isclose(measured, length, abs_tol=0.03):
        raise ValueError(f"{label}: centre line is {measured:.3f} cm")
    bounds = [Vector(point) for point in obj.bound_box]
    if min(point.z for point in bounds) < -0.04:
        raise ValueError(f"{label}: cord penetrates the tabletop")
    end = spline.bezier_points[-1].co
    tape_length = dimensions()["tape_length"]
    bpy.ops.mesh.primitive_cylinder_add(
        radius=radius * 1.2,
        depth=tape_length,
        location=end - Vector((0.3 + tape_length / 2, 0, 0)),
        rotation=(0, pi / 2, 0),
    )
    wrap = bpy.context.object
    wrap.name = f"{label} tape"
    wrap.data.materials.append(tape)
    return measured, max(point.y for point in bounds) - min(point.y for point in bounds)


def assemble() -> None:
    """Check three equal cords and light the loose knots from above."""
    d = dimensions()
    turquoise = material("Turquoise cotton", (0.035, 0.49, 0.44), (25, 22, 27), 0.026)
    tape = material("Yellow sticky tape", (0.9, 0.52, 0.05), (1, 1, 1), 0.002)
    gap = d["row_gap"]
    for label, tail, y, fiber in (
        ("Overhand knot", _END, gap, turquoise),
        ("Slipped knot", _FOLD, 0, turquoise),
        ("Slipped knot repeat", _FOLD, -gap, turquoise),
    ):
        length, footprint = _cord(label, _LOOP + tail, d["cord_length"], d["cord_radius"], y, fiber, tape)
        if footprint >= gap:
            raise ValueError("Knot rows are too close for inspection")
        print(f"{label}: centre line {length:.2f} cm, footprint {footprint:.2f} cm, row gap {gap:g} cm")
    surface = material("Warm matte worktop", (0.47, 0.41, 0.30), (5, 7, 9), 0.009)
    box("Table", (0, 0, -0.6), (64, 46, 1.2), surface, 0.1)
    light((-12, -8, 20), (0, 0, 0), 4000, 13)
    light((10, 4, 14), (0, 0, 0), 1900, 10)
