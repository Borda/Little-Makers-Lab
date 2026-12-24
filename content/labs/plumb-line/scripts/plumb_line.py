"""Build the box house and measure its wall against a hanging thread.

Purpose: Check the supports and the clearance for a clay weight in a tabletop plumb-line experiment.
Scope: Work in centimetres from the prepared dimensions. Model a rigid closed box, a straight straw and a
    stationary vertical thread. Its fold sits at the centre of the clay. The model assumes equilibrium
    and cannot establish how well the tape and knots hold or how quickly the weight settles.
Usage: Run make model plumb-line or make render plumb-line from the project root.
Outputs: Print the two gaps for each position and leave the upright house in the Blender scene.
Failure: Invalid dimensions, lost contact or clearance errors halt the build before the scene is saved.
Used by: The shared studio for the illustrated plumb-line lab and its chapter preview.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _facade(house, d):
    """Draw pencil windows, a door and the two support marks on the cardboard front."""
    pencil = material("Graphite", (0.036, 0.041, 0.056), (19, 19, 19), 0.013)
    y = -d["depth"] / 2

    def stroke(x, z, width, height):
        """Keep the graphite flush with the front panel."""
        box("Pencil mark", (x, y, z - d["height"]), (width, 0.02, height), pencil, 0.008).parent = house

    for x in (-5.8, 0, 5.8):
        for z in [10.5] if x == 0 else [4, 10.5]:
            for offset in (-1.9, 0, 1.9):
                stroke(x + offset, z, 0.13, 3.93)
                stroke(x, z + offset, 3.93, 0.13)
    for x in (-1.9, 1.9):
        stroke(x, 3, 0.13, 6)
    stroke(0, 6, 3.93, 0.13)
    stroke(1.2, 2.8, 0.4, 0.2)
    # The book reaches each of these marks at the bottom edge.
    for side in (1, -1):
        stroke(side * (d["width"] / 2 - d["overlap"]), 0.7, 0.16, 1.4)


def _roof(house, d):
    """Lay the straw near the front edge with two bands of tape over it."""
    r, length = d["straw_diameter"] / 2, d["straw_length"]
    end = d["width"] / 2 + d["overhang"]
    y = -d["depth"] / 2 + 1.5
    teal = material("Teal straw", (0.005, 0.4, 0.39), (10, 10, 10), 0.004)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=r, depth=length, location=(end - length / 2, y, r), rotation=(0, pi / 2, 0), end_fill_type="NOTHING"
    )
    straw = bpy.context.object
    straw.name = "Straw"
    straw.parent = house
    straw.data.materials.append(teal)
    straw.modifiers.new("Tube wall", "SOLIDIFY").thickness = 0.035

    tape = material("Masking tape", (1, 0.64, 0.008), (18, 18, 18), 0.005)
    # Follow the upper semicircle, leaving a flat tab on either side.
    profile = [(-1.4, 0), (-r, 0)]
    profile.extend((-r * cos(i * pi / 16), r + r * sin(i * pi / 16)) for i in range(17))
    profile.extend([(r, 0), (1.4, 0)])
    for centre in (end - length + 2, d["width"] / 2 - 2):
        mesh = bpy.data.meshes.new("Tape")
        vertices = [(centre + dx, y + dy, z) for dy, z in profile for dx in (-0.8, 0.8)]
        mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
        mesh.update()
        strip = bpy.data.objects.new("Roof tape", mesh)
        bpy.context.collection.objects.link(strip)
        strip.parent = house
        mesh.materials.append(tape)
        paper = strip.modifiers.new("Paper", "SOLIDIFY")
        paper.thickness = 0.02
        paper.offset = 1
    return straw


def _vertices(part):
    """Read mesh vertices in centimetres in the room, including the parent tilt."""
    mesh = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [mesh.matrix_world @ v.co for v in mesh.data.vertices]


def _check_fit(d, house, straw, thread, ball, book, angle, thickness):
    """Compare horizontal gaps at the top and bottom of the visible thread."""

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    base = _vertices(house)
    check("Floor contact", min(p.z for p in base), 0)
    # Project onto the house axes to check contacts on the sloping roof and base.
    up = Vector((sin(angle), 0, cos(angle)))
    across = Vector((cos(angle), 0, -sin(angle)))
    roof = max(p.dot(up) for p in base)
    right = max(p.dot(across) for p in base)
    tube = _vertices(straw)
    check("Straw on roof", min(p.dot(up) for p in tube), roof)
    check("Overhang", max(p.dot(across) for p in tube) - right, d["overhang"])
    if thickness:
        support = _vertices(book)
        check("Book on table", min(p.z for p in support), 0)
        check("Book thickness", max(p.z for p in support), thickness)
        check("Book under base", max(p.dot(up) for p in support), min(p.dot(up) for p in base))

    cord, clay = _vertices(thread), _vertices(ball)
    top = max(p.z for p in cord)
    low = max(p.z for p in clay)
    x = sum(p.x for p in cord) / len(cord)
    check("Thread length", top - min(p.z for p in cord), d["drop"])
    check("Thread at straw tip", min((p - Vector((x, thread.location.y, top))).length for p in tube), 0)
    check("Thread fold inside clay", (min(p.z for p in clay) + low) / 2, min(p.z for p in cord))
    check("Ball centred", (min(p.x for p in clay) + max(p.x for p in clay)) / 2, x)
    clearance = min(p.dot(across) for p in clay) - right
    if clearance <= 0 or min(p.z for p in clay) <= thickness or low >= top:
        raise ValueError("The clay must hang freely below the straw and clear the wall, book and table")

    # Read the upper gap at the roof corner, then sight across just above the ball.
    corner = right * across + roof * up
    upper = x - corner.x
    lower = x - (right + low * sin(angle)) / cos(angle)
    if upper <= 0 or (angle and (lower - upper) * angle <= 0):
        raise ValueError("A right lean must widen the lower gap and a left lean must narrow it")
    if not angle:
        check("Upright wall", lower, upper)
    print(
        f"Book {thickness:g} cm, angle {angle:+.4f} rad: gaps {upper:.2f}/{lower:.2f} cm, wall clearance {clearance:.2f} cm"
    )


def assemble() -> None:
    """Check both directions with each book and keep the upright reference for the opening."""
    d = dimensions()
    width, height, depth = d["width"], d["height"], d["depth"]
    if not 0 < d["overlap"] < width / 2 or not 0 < d["thin_book"] < d["book_thickness"] < width - d["overlap"]:
        raise ValueError("The book must support one edge and leave the opposite edge on the table")
    kraft = material("Kraft board", (0.72, 0.42, 0.17), (8, 14, 14), 0.017)
    house = box("House", (0, 0, 0), (width, depth, height), kraft, 0)
    # Use the roof centre as the local origin for the straw and suspension point.
    for vertex in house.data.vertices:
        vertex.co.z -= height / 2
    straw = _roof(house, d)
    yarn = material("Dark cotton", (0.015, 0.012, 0.032), (18, 18, 18), 0.006)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.065, depth=d["drop"])
    thread = bpy.context.object
    thread.name = "Thread"
    thread.data.materials.append(yarn)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=d["straw_diameter"] / 2 + 0.04,
        minor_radius=0.055,
        rotation=(0, pi / 2, 0),
        location=(d["width"] / 2 + d["overhang"] - 0.07, straw.location.y, straw.location.z),
    )
    loop = bpy.context.object
    loop.name = "Thread wrapped around straw"
    loop.parent = house
    loop.data.materials.append(yarn)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=d["straw_diameter"] / 2 + 0.12,
        depth=0.8,
        rotation=(0, pi / 2, 0),
        location=(d["width"] / 2 + d["overhang"] - 0.3, straw.location.y, straw.location.z),
    )
    cuff = bpy.context.object
    cuff.name = "Tape over the knot"
    cuff.parent = house
    cuff.data.materials.append(bpy.data.materials["Masking tape"])
    clay = material("Red clay", (0.76, 0.034, 0.012), (5, 5, 5), 0.031)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["clay_diameter"] / 2)
    ball = bpy.context.object
    ball.name = "Plumb bob"
    ball.data.materials.append(clay)
    bpy.ops.object.shade_smooth()
    book = box("Book", (0, 0, 0), (d["book_width"], d["book_depth"], 1), kraft, 0)
    tip = Vector((width / 2 + d["overhang"], straw.location.y, 0))
    for thickness in (d["book_thickness"], d["thin_book"], 0):
        for side in (1, -1) if thickness else (0,):
            angle = side * asin(thickness / (width - d["overlap"]))
            house.rotation_euler.y = angle
            house.location.z = height * cos(angle) + width / 2 * abs(sin(angle))
            # The book's inner top edge touches the base at the specified overlap.
            bpy.context.view_layer.update()
            contact = house.matrix_world @ Vector((-side * (width / 2 - d["overlap"]), 0, -height))
            book.location = (contact.x - side * d["book_width"] / 2, 0, thickness / 2)
            book.scale.z = thickness
            anchor = house.matrix_world @ tip
            thread.location = anchor - Vector((0, 0, d["drop"] / 2))
            ball.location = anchor - Vector((0, 0, d["drop"]))
            _check_fit(d, house, straw, thread, ball, book, angle, thickness)
    bpy.data.objects.remove(book, do_unlink=True)
    _facade(house, d)
    floor = material("Blue tabletop", (0.27, 0.52, 0.74), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (250, 320, 2), floor, 0.1)
    for pos, power, size in [((-28, -24, 34), 9300, 22), ((24, 0, 26), 5600, 28)]:
        light(pos, (0, 0, 7), power, size)
