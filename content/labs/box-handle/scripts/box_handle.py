"""Build two paper box walls joined by a string loop for the box handle comparison.

Purpose: Let maintainers inspect the same string passing through matching holes in a bare and a reinforced wall.
Scope: Read dimensions in centimetres through the shared studio and lay both walls, their pencils and the loop on a table.
Usage: Run make model box-handle to measure the assembly or build the illustrated lab to render it.
Outputs: Provide a tabletop studio scene and report the hole, the strip, the gap and the paper left after rolling.
Failure: Raise an error if the strip cannot surround the hole, the roll hides the strip or the string does not fit.
Used by: Standalone proofing and opening artwork. The check cannot establish which hole tears or at what pull.
"""

from math import pi

import bpy
from geometry import check_length, mesh_extent, smooth_cylinder
from studio import box, dimensions, light, material


def lay_cord(name: str, coords: list, radius: float, finish: bpy.types.Material) -> None:
    """Lay a round string smoothly through a list of positions."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(coords) - 1)
    for point, position in zip(spline.bezier_points, coords, strict=True):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def lay_pencil(x: float, z: float, length: float, radius: float, finishes: tuple) -> None:
    """Lay one pencil across the wall with its tip towards the reader."""
    body, wood, graphite, rubber = finishes
    cone, cap = 1.6, 1.0
    shaft = smooth_cylinder("Pencil", (x, (cone - cap) / 2, z), radius, length - cone - cap, body, sides=6)
    end = smooth_cylinder("Eraser", (x, (length - cap) / 2, z), radius * 0.95, cap, rubber, sides=48)
    for part in (shaft, end):
        part.rotation_euler.x = pi / 2
    for name, near, far, start, stop, finish in (
        ("Sharpened wood", radius, 0.3 * radius, cone, 0.5, wood),
        ("Pencil lead", 0.3 * radius, 0.0, 0.5, 0.0, graphite),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=48,
            radius1=near,
            radius2=far,
            depth=start - stop,
            location=(x, -length / 2 + (start + stop) / 2, z),
            rotation=(pi / 2, 0, 0),
        )
        tip = bpy.context.object
        tip.name = name
        tip.data.materials.append(finish)


def assemble() -> None:
    """Join a bare wall and a wall with one strip and check their fit."""
    d = dimensions()
    width, height = d["wall"]
    strip_length, strip_height = d["strip"]
    paper, hole, centre = d["paper"], d["hole_diameter"], d["hole_centre"]
    pencil_length, pencil_width = d["pencil"]
    roll, cord = d["roll_diameter"], d["cord"]
    flat = height - d["turns"] * pi * pencil_width
    if not hole / 2 < centre < strip_height - hole / 2 or strip_length > width:
        raise ValueError("The strip must surround the hole and fit on the wall")
    if flat - roll / 2 <= strip_height or pencil_length <= width:
        raise ValueError("The roll must leave the strip free and the pencil must stick out on both sides")
    if 2 * cord >= hole:
        raise ValueError("The string must pass through the hole")

    sheet = material("Cream paper", (0.95, 0.78, 0.42), (12, 12, 12), 0.003)
    strip = material("Turquoise paper", (0.16, 0.55, 0.5), (12, 12, 12), 0.003)
    string = material("Blue string", (0.05, 0.16, 0.42), (20, 20, 20), 0.004)
    finishes = (
        material("Yellow painted pencil", (0.93, 0.6, 0.1), (9, 9, 9), 0.003),
        material("Bare wood", (0.86, 0.66, 0.42), (9, 9, 60), 0.004),
        material("Graphite", (0.05, 0.05, 0.06), (9, 9, 9), 0.002),
        material("Red rubber", (0.8, 0.22, 0.16), (9, 9, 9), 0.003),
    )
    table = material("Table", (0.16, 0.34, 0.42), (7, 7, 7), 0.005)

    half = d["gap"] / 2
    base = 0.08
    for side, layers in ((-1, 0), (1, 1)):
        parts = [box("Wall", (side * (half + flat / 2), 0, base), (flat, width, paper), sheet, 0)]
        if layers:
            place = (side * (half + strip_height / 2), 0, base + paper)
            parts.append(box("Strip", place, (strip_height, strip_length, paper), strip, 0))
            check_length("Strip height", mesh_extent(parts[1], 0)[1] - mesh_extent(parts[1], 0)[0], strip_height)
        cutter = smooth_cylinder("Hole", (side * (half + centre), 0, base), hole / 2, 1, sheet, sides=64)
        bpy.context.view_layer.update()
        check_length("Hole diameter", mesh_extent(cutter, 0)[1] - mesh_extent(cutter, 0)[0], hole)
        for part in parts:
            cut = part.modifiers.new("Punch hole", "BOOLEAN")
            cut.operation = "DIFFERENCE"
            cut.object = cutter
            bpy.context.view_layer.objects.active = part
            bpy.ops.object.modifier_apply(modifier=cut.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
        x = side * (half + flat)
        rolled = smooth_cylinder("Rolled paper", (x, 0, roll / 2), roll / 2, width, sheet, sides=64)
        rolled.rotation_euler.x = pi / 2
        lay_pencil(x, roll / 2, pencil_length, pencil_width / 2, finishes)

    # The loop runs over both walls, down through each hole and back underneath.
    reach, top, low = half + centre, base + 2.5 * paper + cord / 2, cord / 2
    lay_cord(
        "String loop",
        [
            (0, 0.1, top + 0.1),
            (-reach + 0.35, 0, top),
            (-reach, 0, base),
            (-half, -0.15, low),
            (0, -0.45, low),
            (half, -0.15, low),
            (reach, 0, base),
            (reach - 0.35, 0, top),
            (0, 0.1, top + 0.1),
        ],
        cord / 2,
        string,
    )
    for side in (-1, 1):
        lay_cord("String end", [(0, 0.1, top + 0.1), (side * 0.6, 0.7, 0.2), (side * 1.1, 1.5, low)], cord / 2, string)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.5 * cord, location=(0, 0.1, top + 0.1))
    bpy.context.object.name = "String knot"
    bpy.context.object.data.materials.append(string)
    print(f"Hole {hole:g} cm, {centre:g} cm from the edge, gap {d['gap']:g} cm, flat paper {flat:.1f} cm after rolling")

    box("Table", (0, 0, -0.5), (150, 100, 1), table, 0)
    light((-20, -18, 35), (0, 0, 0), 11500, 20)
    light((25, 16, 29), (0, 0, 0), 6200, 18)
