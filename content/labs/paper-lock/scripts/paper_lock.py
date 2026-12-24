"""Model the paper lock and check which settings leave a path through it.

Purpose: Give the cover artist a dimensioned assembly and verify the four settings used in the guide.
Scope: Dimensions are centimetres from the isolated lab's out/geometry.json. A cardboard mat rests on two books;
    two independently movable card bolts sit above it and a T-shaped paper key travels vertically. The fit checks
    cover the rigid mesh and the intended straight path. They do not model bending, friction or hand placement.
Usage: Run make model paper-lock or make lab paper-lock from the repository root.
Outputs: Populate the shared Blender studio with the checked paper parts and supports, and report passage by setting.
Failure: Invalid dimensions and a measured obstruction or clearance inconsistent with the guide stop the build.
Used by: The local paper-lock model and illustrated export workflows.
"""

from itertools import product
from math import isclose, pi

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _plate(name, size, opening, thickness, level, stock):
    """Make a continuous card mesh with a cut-through square opening."""
    width, length = size
    if not 0 < opening < min(size):
        raise ValueError(f"{name} opening must fit inside the card.")
    rings = [(width / 2, length / 2), (opening / 2, opening / 2)]
    vertices = [(x, y, z) for z in (0, thickness) for a, b in rings for x, y in ((-a, -b), (a, -b), (a, b), (-a, b))]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.extend(
            [
                (j, i, 4 + i, 4 + j),
                (8 + i, 8 + j, 12 + j, 12 + i),
                (i, j, 8 + j, 8 + i),
                (4 + j, 4 + i, 12 + i, 12 + j),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location.z = level
    obj.data.materials.append(stock)
    return obj


def _bounds(obj):
    """Measure world bounds from the current evaluated mesh."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners, strict=True))


def _settings(d, mat, across, along, shaft, books):
    """Check the stack and test the rigid shaft's straight path through the evaluated cards."""
    west, east = map(_bounds, books)
    support = west[2][1]
    thickness = d["thickness"]
    mat_x, mat_y, mat_z = _bounds(mat)
    if not (
        isclose(east[0][0] - west[0][1], d["gap"], abs_tol=0.00001)
        and isclose(east[2][1], support, abs_tol=0.00001)
        and west[0][0] < mat_x[0] < west[0][1] < east[0][0] < mat_x[1] < east[0][1]
        and west[1][0] < mat_y[0] < mat_y[1] < west[1][1]
        and isclose(mat_z[0], support, abs_tol=0.00001)
        and d["gap"] > d["mat_window"]
    ):
        raise ValueError("The mat must rest flat on both books with its window over the measured gap.")

    # The key handle rests on the upper bolt only after the tip clears the full paper stack.
    lip = _bounds(along)[2][1]
    shaft_x, shaft_y, shaft_z = _bounds(shaft)
    if not (
        isclose(lip - shaft_z[0], d["key_insertion"], abs_tol=0.00001)
        and 0 < shaft_z[0] < support
        and isclose(shaft_z[1], lip, abs_tol=0.00001)
        and isclose(lip - support, 3 * thickness, abs_tol=0.00001)
    ):
        raise ValueError("The key handle must rest on the top bolt with the tip clear of the base and table.")

    rays = tuple(Vector((x, y, lip + 0.1)) for x, y in product(shaft_x, shaft_y))
    down = Vector((0, 0, -1))
    # For these axis-aligned rectangular plates, the shaft corners distinguish the fully clear and fully blocked states.
    for a, b in product((1, 2), repeat=2):
        across.location.x = d["bolt_travel"] if a == 2 else 0
        along.location.y = -d["bolt_travel"] if b == 1 else 0
        bpy.context.view_layer.update()
        for plate, blocked in ((mat, False), (across, a == 2), (along, b == 1)):
            evaluated = plate.evaluated_get(bpy.context.evaluated_depsgraph_get())
            inverse = evaluated.matrix_world.inverted()
            hits = [evaluated.ray_cast(inverse @ ray, down, distance=d["key_insertion"] + 0.1)[0] for ray in rays]
            if hits != [blocked] * len(rays):
                raise ValueError(f"{plate.name} has unexpected key clearance for A{a}/B{b}: {hits}")
        print(f"A{a}/B{b}: {'pass' if (a, b) == (1, 2) else 'blocked'}")
    across.location.x = along.location.y = 0


def _letter(body, center, size, stock, rotation=(0, 0, 0)):
    """Mark the cardboard part and return the mark, so that it can move with the part."""
    text = bpy.data.curves.new(body, "FONT")
    text.body = body
    text.size = size
    text.align_x = "CENTER"
    obj = bpy.data.objects.new(body, text)
    bpy.context.collection.objects.link(obj)
    obj.location = center
    obj.rotation_euler = rotation
    obj.data.materials.append(stock)
    return obj


def assemble() -> None:
    """Build and measure a full lock before dressing the tabletop scene."""
    d = dimensions()
    book_width, book_depth, height = d["book"]
    thickness = d["thickness"]
    teal = material("Slate book cloth", (0.055, 0.25, 0.30), (19, 19, 13), 0.006)
    parchment = material("Page edges", (0.8, 0.73, 0.62), (0.4, 0.4, 38), 0.012)
    cream = material("Cream card", (0.89, 0.83, 0.72), (24, 24, 8), 0.004)
    honey = material("Honey card", (0.93, 0.51, 0.13), (30, 30, 8), 0.004)
    sky = material("Sky blue card", (0.20, 0.59, 0.75), (30, 30, 8), 0.004)
    clay = material("Rose card", (0.73, 0.27, 0.22), (28, 16, 24), 0.004)
    ink = material("Ink", (0.032, 0.04, 0.053), (20, 20, 13), 0.001)
    tape = material("Paper tape", (0.94, 0.72, 0.38), (30, 30, 6), 0.001)
    books = []
    for side in (-1, 1):
        x = side * (d["gap"] + book_width) / 2
        box("Pages", (x, 0, height / 2), (book_width - 0.16, book_depth - 0.18, height - 0.22), parchment, 0.045)
        box("Spine", (x - 0.49 * book_width, 0, height / 2), (0.20, book_depth, height - 0.12), teal, 0.055)
        box("Lower cover", (x, 0, 0.08), (book_width, book_depth, 0.16), teal, 0.04)
        books.append(box("Upper cover", (x, 0, height - 0.08), (book_width, book_depth, 0.16), teal, 0.04))

    mat = _plate("Mat M", d["mat"], d["mat_window"], thickness, height, cream)
    across = _plate("Bolt A", d["bolt"], d["bolt_window"], thickness, height + thickness, honey)
    along = _plate("Bolt B", d["bolt"], d["bolt_window"], thickness, height + 2 * thickness, sky)
    along.rotation_euler.z = -pi / 2
    top = height + 3 * thickness
    tip = top - d["key_insertion"]
    width, length = d["key_shaft"]
    grip_width, grip_height = d["key_grip"]
    shaft = box("Key blade", (0, 0, tip + length / 2), (width, thickness, length), clay, 0)
    handle = box("Key handle", (0, 0, tip + length + grip_height / 2), (grip_width, thickness, grip_height), clay, 0)
    bpy.context.view_layer.update()
    _settings(d, mat, across, along, shaft, books)
    # The opening shows both bolts at mark 1 and the key beside the lock, so it does not give a passing pair away.
    shift = -d["bolt_travel"]
    along.location.y = shift

    for x, y in product((-6.5, 6.5), (-6.0, 6.0)):
        box("Paper tape", (x, y, height + thickness), (1.1, 0.52, 0.016), tape, 0.004)
    _letter("M", (5.9, -5.9, height + 1.1 * thickness), 0.66, ink)
    _letter("A", (4.5, 0.6, height + 2.1 * thickness), 0.68, ink)
    _letter("B", (0.7, -4.7 + shift, top + 0.004), 0.71, ink)
    mark = _letter("K", (0, -thickness / 2 - 0.004, tip + length + 0.56), 0.79, ink, (pi / 2, 0, 0))
    bpy.context.view_layer.update()
    middle = Vector((0, 0, tip + length))
    lay = (
        Matrix.Translation((4.7, -9.4, thickness)) @ Matrix.Rotation(-pi / 2, 4, "Z") @ Matrix.Rotation(-pi / 2, 4, "X")
    )
    for part in (shaft, handle, mark):
        part.matrix_world = lay @ Matrix.Translation(-middle) @ part.matrix_world
    # Centre lines extend along the visible ends of both strips to identify the key path even when a window is covered.
    for end in (-1, 1):
        box("A centre line", (end * 3.8, 0, height + 2.1 * thickness), (2.8, 0.045, 0.003), ink, 0)
        box("B centre line", (0, end * 3.8 + shift, top + 0.004), (0.045, 2.8, 0.003), ink, 0)
    surface = material("Warm grey tabletop", (0.62, 0.60, 0.56), (9, 9, 9), 0.009, 0.87)
    box("Table", (0, 0, -1), (160, 140, 2), surface, 0.1)
    target = Vector((0, 0, height))
    light((-20, -14, 28), target, 14000, 25)
    light((17, 7, 23), target, 7000, 26)
    print(
        f"Paper lock fit verified: book gap {d['gap']:g} cm, windows {d['mat_window']:g}/{d['bolt_window']:g} cm, "
        f"key {width:g} cm across, {d['bolt_travel']:g} cm travel per bolt, {d['key_insertion']:g} cm insertion."
    )
