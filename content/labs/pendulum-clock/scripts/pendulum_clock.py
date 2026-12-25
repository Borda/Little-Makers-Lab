"""Build a nut pendulum pinched between two weighted rulers.

Purpose: Check the pinch point and release distances and show the middle trial on the printed card.
Scope: Work in centimetres from dimensions.yaml as prepared by the shared studio. The origin is the pinch
    point, the lower edges of the rulers where the string leaves them. Check static positions at rest and at
    both ends of each small arc. Leave out the grip of the peg, forces and elapsed times.
Usage: Run make model pendulum-clock or make render pendulum-clock from the repository root.
Outputs: Print fit measurements and leave the middle pendulum hanging vertically in the Blender scene.
Failure: Reject a short string, a changed release distance or contact with the furniture before publication.
Used by: The shared Blender studio for the activity and chapter artwork.
"""

from math import asin, pi, sqrt

import bpy
from geometry import check_length, mesh_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def _line(name: str, points: list, radius: float, look: bpy.types.Material) -> bpy.types.Object:
    """Lay a smooth cord through the points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for spot, place in zip(spline.bezier_points, points, strict=True):
        spot.co = place
        spot.handle_left_type = spot.handle_right_type = "AUTO"
    cord = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(cord)
    curve.materials.append(look)
    return cord


def _stand(d: dict) -> tuple:
    """Lay both rulers over the table edge, weigh them down and add the peg."""
    r, (width, depth, thick) = d["string_radius"], d["ruler_size"]
    front, edge = -d["string_from_end"], d["overhang"] - d["string_from_end"]
    blue = material("Teal laminate", (0.012, 0.29, 0.33), (9, 9, 9), 0.007)
    table = box("Table", (0, edge + 40, -1.5), (140, 80, 3), blue, 0.19)
    wall = material("Sky blue wall", (0.45, 0.73, 0.94), (8, 8, 8), 0.013)
    box("Backdrop", (0, 88, 0), (260, 2, 200), wall, 0)

    wood = material("Beech ruler", (0.92, 0.56, 0.22), (4.0, 0.25, 4), 0.012)
    dark = material("Ruler marks", (0.05, 0.05, 0.06), (17, 17, 17), 0.001)
    rulers = []
    for side in (-1, 1):
        rulers.append(
            box("Wooden ruler", (side * (r + width / 2), front + depth / 2, thick / 2), d["ruler_size"], wood, 0.03)
        )
        for i in range(1, int(depth)):
            tick = 0.75 if i % 5 == 0 else 0.42
            box("Ruler mark", (side * (r + width - tick / 2 - 0.05), front + i, thick), (tick, 0.05, 0.012), dark, 0)

    paper = material("Paper", (0.93, 0.92, 0.88), (6, 6, 6), 0.01)
    long, deep, high = d["book_size"]
    y = edge + d["book_start"] + deep / 2
    for i, (name, colour) in enumerate((("Blue", (0.05, 0.27, 0.62)), ("Green", (0.2, 0.5, 0.13)))):
        z = thick + i * high
        cover = material(f"{name} book", colour, (8, 8, 8), 0.01)
        box(f"{name} pages", (0, y, z + high / 2), (long - 0.4, deep - 0.4, high - 0.4), paper, 0)
        for level in (z + 0.1, z + high - 0.1):
            box(f"{name} cover", (0, y, level), (long, deep, 0.2), cover, 0.05)
        box(f"{name} spine", (0, y - deep / 2 + 0.1, z + high / 2), (long, 0.2, high), cover, 0.05)

    gold = material("Yellow tape", (1.0, 0.71, 0.016), (18, 18, 18), 0.004)
    tape = box("Tape", (0, edge - 1.5, thick + 0.015), (d["tape_length"], d["tape_width"], 0.03), gold, 0)

    return table, rulers, _peg(d), tape


def _peg(d: dict) -> list:
    """Clip a clothes peg over the outer edge of the right ruler and the string that lies on it."""
    r, thick, y = d["string_radius"], d["ruler_size"][2], d["peg_from_string"]
    reach, across, tall = d["peg_size"]
    tip = r + d["ruler_size"][0] - d["peg_grip"]
    bite = tip + d["peg_grip"] + 0.2
    red = material("Red plastic clip", (0.82, 0.07, 0.04), (6, 6, 6), 0.004)
    # Outline of the upper jaw from the tip to the handle. The lower jaw is its mirror image.
    outline = [
        (tip, 0),
        (bite, 0),
        (tip + reach, 0.55),
        (tip + reach, tall),
        (bite + 1, 0.8),
        (tip + 0.5, 0.5),
        (tip, 0.3),
    ]
    jaws = []
    for face, sign in ((0, -1), (thick + 2 * r, 1)):
        mesh = bpy.data.meshes.new("Plastic peg arm")
        n = len(outline)
        spots = [(x, y + side * across / 2, face + sign * z) for side in (-1, 1) for x, z in outline]
        sides = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        mesh.from_pydata(spots, [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1)), *sides])
        jaw = bpy.data.objects.new("Plastic peg arm", mesh)
        bpy.context.collection.objects.link(jaw)
        mesh.materials.append(red)
        jaws.append(jaw)
    steel = material("Steel spring", (0.6, 0.62, 0.65), (6, 6, 6), 0.001)
    spring = (bite + 0.7, y, thick / 2 + r)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.62, depth=across + 0.25, location=spring, rotation=(pi / 2, 0, 0))
    bpy.context.object.name = "Steel spring"
    bpy.context.object.data.materials.append(steel)
    return jaws


def _bob(d: dict, cotton: bpy.types.Material) -> tuple:
    """Tie the nut under an anchor that turns about the pinch point."""
    width, half = d["nut_width"], d["nut_thickness"]
    steel = material("Zinc plated steel nut", (0.62, 0.65, 0.70), (8, 8, 8), 0.002)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=width / sqrt(3), depth=half, rotation=(pi / 2, 0, 0))
    nut = bpy.context.object
    nut.name = "Steel nut"
    nut.data.materials.append(steel)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    low, high = mesh_bounds(nut)[0]
    if abs(high - low - width) > 0.001:
        # Stand the hexagon on a corner, so its flats face left and right.
        nut.rotation_euler.y = pi / 6
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=d["nut_hole"] / 2, depth=3, rotation=(pi / 2, 0, 0))
    drill = bpy.context.object
    drill.hide_render = drill.hide_viewport = True
    cut = nut.modifiers.new("Hole", "BOOLEAN")
    cut.object = drill
    cut.operation = "DIFFERENCE"
    rim = (width / sqrt(3) + d["nut_hole"] / 2) / 2
    bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=d["string_radius"], rotation=(0, pi / 2, 0))
    loop = bpy.context.object
    loop.name = "String loop"
    loop.scale = (0.95, 1.5, 1)
    loop.data.materials.append(cotton)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2)
    knot = bpy.context.object
    knot.name = "String knot"
    knot.data.materials.append(cotton)
    return nut, drill, loop, knot, rim


def assemble() -> None:
    """Check all three pendulums on one support before framing the middle trial."""
    d = dimensions()
    long, middle, short = d["lengths"]
    if not 0 < short < middle < long or not 0 < d["string_from_end"] < d["overhang"] < d["ruler_size"][1] / 2:
        raise ValueError("Shorten the pendulum each time and keep most of the rulers on the table")
    r, thick = d["string_radius"], d["ruler_size"][2]
    table, rulers, jaws, tape = _stand(d)
    cotton = material("Navy string", (0.012, 0.018, 0.06), (17, 17, 17), 0.015)
    nut, drill, loop, knot, rim = _bob(d, cotton)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1)
    cord = bpy.context.object
    cord.name = "Hanging string"
    cord.data.materials.append(cotton)
    # The string turns over the right ruler, passes through the jaws and ends on the table.
    held = d["ruler_size"][0] - d["peg_grip"] / 2, d["peg_from_string"]
    above = thick + sqrt(held[0] ** 2 + held[1] ** 2) + d["peg_size"][1]
    box("String in the pinch", (0, 0, thick / 2), (2 * r, 2 * r, thick), cotton, 0)

    bpy.context.view_layer.update()
    (_, edge), base = mesh_bounds(table)[1][::-1], mesh_bounds(rulers[0])[2][0]
    front = mesh_bounds(rulers[0])[1][0]
    check_length("Rulers rest on the table", base, mesh_bounds(table)[2][1])
    check_length("Overhang", edge - front, d["overhang"])
    check_length("Gap between the rulers", mesh_bounds(rulers[1])[0][0] - mesh_bounds(rulers[0])[0][1], 2 * r)
    check_length("Lower jaw under the ruler", mesh_bounds(jaws[0])[2][1], base)
    check_length("Upper jaw on the string", mesh_bounds(jaws[1])[2][0], mesh_bounds(rulers[1])[2][1] + 2 * r)
    check_length("Grip on the ruler", mesh_bounds(rulers[1])[0][1] - mesh_bounds(jaws[1])[0][0], d["peg_grip"])
    if mesh_bounds(tape)[1][0] <= mesh_bounds(jaws[1])[1][1] or mesh_bounds(tape)[1][1] > edge:
        raise ValueError("Keep the tape between the peg and the table edge")
    # The leaning string of the shortest trial must miss the lower jaw.
    lean = max(d["offsets"]) / short
    if d["peg_size"][2] * lean >= mesh_bounds(jaws[0])[0][0]:
        raise ValueError("The swinging string must clear the lower jaw")

    trials = list(zip(d["lengths"], d["offsets"], strict=True))
    for length, offset in (trials[0], trials[2], trials[1]):
        check_length("Release one nut width aside", offset, d["nut_width"])
        tail = d["string_length"] - d["knot_allowance"] - length - above
        if tail < 2:
            raise ValueError("Leave enough string above the peg to hold")
        cord.scale.z = length - rim - 0.4
        for x in (-offset, offset, 0):
            tilt = -asin(x / length)
            down = Vector((x / length, 0, -sqrt(1 - (x / length) ** 2)))
            for part, along in ((nut, length), (drill, length), (loop, length - rim), (knot, length - rim - 0.55)):
                part.location = down * along
            nut.rotation_euler.y = tilt
            loop.rotation_euler.y = tilt + pi / 2
            cord.location = down * cord.scale.z / 2
            cord.rotation_euler.y = tilt
            bpy.context.view_layer.update()
            bounds = mesh_bounds(nut)
            centre = Vector([(low + high) / 2 for low, high in bounds])
            check_length("Length", centre.length, length)
            check_length("Offset", centre.x, x)
            if bounds[1][1] >= edge or bounds[2][1] >= base:
                raise ValueError("The nut must clear both the rulers and the table")
            if not x:
                check_length("Nut width", bounds[0][1] - bounds[0][0], d["nut_width"])
        print(
            f"Length {length:g} cm, offset ±{offset:g} cm, table gap {edge - bounds[1][1]:.2f} cm, free end {tail:.1f} cm"
        )
    path = [
        (0, 0, thick),
        (0.35, 0.3, thick + r),
        (*held, thick + r),
        (3.2, 4.4, thick + r),
        (5.4, edge + 1.5, r),
        (10, edge + 2.6, r),
        (15, edge + 1.6, r),
    ]
    _line("String end", path, r, cotton)
    for pos, power, size in [((-32, -34, 20), 21000, 25), ((28, -10, 28), 12500, 32)]:
        light(pos, (0, 0, -7), power, size)
