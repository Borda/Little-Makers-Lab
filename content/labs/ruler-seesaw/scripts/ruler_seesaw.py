"""Model a ruler balanced on a taped pencil with three matching blocks.

Purpose: Check the card's three lever arrangements and illustrate the question of the middle one.
Scope: Read centimetres from the prepared geometry file. The ruler is symmetric, the pencil lies on a flat
    face and the three cubes have equal masses by design. The two-to-one distance ratio is an ideal target
    for the fit checks. The scene then shows the start, with the single cube still on the table. The model does not simulate tipping, friction or stability.
Usage: Run make model ruler-seesaw or make render ruler-seesaw from the repository root.
Outputs: Add the table, pencil, tape, ruler, blocks and lights to the current Blender scene.
Failure: Raise ValueError on an invalid fit before the studio saves the scene or either view.
Used by: The shared Blender studio when building the ruler seesaw card and its chapter illustration.
"""

from math import asin, isclose, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _support(d):
    """Rest a hexagonal pencil on a flat face and drape two tape strips over its ends."""
    height = d["pencil_height"]
    radius = height / sqrt(3)
    end = d["pencil_length"] / 2
    width = d["tape_width"]
    if end - 1.5 * width <= d["width"] / 2:
        raise ValueError("The tape must clear the ruler")
    lacquer = material("Vermilion pencil", (0.87, 0.075, 0.025), (18, 1, 18), 0.007)
    tape = material("Masking tape", (1, 0.87, 0.5), (14, 14, 14), 0.006)
    # Tape follows the top three faces, then drops vertically to each tab.
    tab = (d["tape_length"] - 3 * radius - height) / 2
    if tab <= 0:
        raise ValueError("The tape needs two tabs to stick to the table")
    crown = [(-radius, height / 2), (-radius / 2, height), (radius / 2, height), (radius, height / 2)]
    profile = [*crown, (radius / 2, 0), (-radius / 2, 0)]
    vertices = [(x, y, z) for y in (-end, end) for x, z in profile]
    faces = [tuple(reversed(range(6))), tuple(range(6, 12))]
    faces.extend((i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6))
    mesh = bpy.data.meshes.new("Hexagon")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    pencil = bpy.data.objects.new("Pencil", mesh)
    bpy.context.collection.objects.link(pencil)
    mesh.materials.append(lacquer)
    wood = material("Pencil ends", (0.82, 0.5, 0.23), (20, 2, 20), 0.01)
    mesh.materials.append(wood)
    for face in mesh.polygons[:2]:
        face.material_index = 1

    path = [(-radius - tab, 0), (-radius, 0), *crown, (radius, 0), (radius + tab, 0)]
    for y in (-end + width, end - width):
        mesh = bpy.data.meshes.new("Tape")
        vertices = [(x, y + dy, z + 0.005) for x, z in path for dy in (-width / 2, width / 2)]
        mesh.from_pydata(vertices, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)])
        mesh.update()
        strip = bpy.data.objects.new("Tape", mesh)
        bpy.context.collection.objects.link(strip)
        mesh.materials.append(tape)
    return pencil


def _ruler(d):
    """Print a centred millimetre scale along the front edge of the wooden ruler."""
    scale = d["scale_length"]
    width = d["width"]
    thickness = d["thickness"]
    height = d["pencil_height"]
    maple = material("Maple", (0.96, 0.53, 0.115), (0.4, 9, 15), 0.013)
    ruler = box("Ruler", (0, 0, height + thickness / 2), (scale + 2 * d["border"], width, thickness), maple, 0.045)
    ink = material("Scale ink", (0.015, 0.025, 0.04), (12, 12, 12), 0)
    y = -width / 2 + 0.055
    z = height + thickness + 0.002
    marks = []
    for mm in range(scale * 10 + 1):
        x = mm / 10 - scale / 2
        length = 0.46 if mm % 10 == 0 else 0.33 if mm % 5 == 0 else 0.18
        marks.extend([(x - 0.014, y, z), (x + 0.014, y, z), (x + 0.014, y + length, z), (x - 0.014, y + length, z)])
    mesh = bpy.data.meshes.new("Graduations")
    mesh.from_pydata(marks, [], [(i, i + 1, i + 2, i + 3) for i in range(0, len(marks), 4)])
    mesh.update()
    obj = bpy.data.objects.new("Scale", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(ink)
    return ruler


def _strip(name, corners, line, tape, ink):
    """Lay one flat strip of tape with a drawn line on a face, given in world centimetres."""
    for label, points, paint in ((name, corners, tape), (f"{name} line", line, ink)):
        mesh = bpy.data.meshes.new(label)
        mesh.from_pydata(points, [], [(0, 1, 2, 3)])
        mesh.update()
        obj = bpy.data.objects.new(label, mesh)
        bpy.context.collection.objects.link(obj)
        mesh.materials.append(paint)


def _marks(d, distance):
    """Mark the balance line on the ruler and the middle of the two cubes that are measured."""
    tape = bpy.data.materials["Masking tape"]
    ink = material("Red marker", (0.6, 0.04, 0.02), (12, 12, 12), 0)
    half, gauge = d["tape_width"] / 2, 0.05
    y = d["width"] / 2
    z = d["pencil_height"] + d["thickness"]
    if d["mark_length"] > d["width"] or d["mark_length"] > d["block"]:
        raise ValueError("The marking strips must fit the ruler and the cube")
    _strip(
        "Balance strip",
        [
            (-half, -y, z + 0.006),
            (half, -y, z + 0.006),
            (half, d["mark_length"] - y, z + 0.006),
            (-half, d["mark_length"] - y, z + 0.006),
        ],
        [
            (-gauge, -y, z + 0.009),
            (gauge, -y, z + 0.009),
            (gauge, d["mark_length"] - y, z + 0.009),
            (-gauge, d["mark_length"] - y, z + 0.009),
        ],
        tape,
        ink,
    )
    front = -d["block"] / 2
    reach = d["mark_length"] / 2
    top = z + d["tape_width"]
    for x in (-distance, 2 * distance):
        _strip(
            "Cube strip",
            [
                (x - reach, front - 0.006, z),
                (x + reach, front - 0.006, z),
                (x + reach, front - 0.006, top),
                (x - reach, front - 0.006, top),
            ],
            [
                (x - gauge, front - 0.009, z),
                (x + gauge, front - 0.009, z),
                (x + gauge, front - 0.009, top),
                (x - gauge, front - 0.009, top),
            ],
            tape,
            ink,
        )


def _check_fit(d, pencil, ruler, blocks, distance):
    """Measure world-space contact planes, clearances and lever arms in the evaluated meshes."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Find the limits of the finished mesh on each axis."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    px, py, pz = bounds(pencil)
    rx, ry, rz = bounds(ruler)
    pivot = sum(px) / 2
    check("Pencil on table", pz[0], 0)
    check("Ruler on pencil", rz[0], pz[1])
    check("Ruler centred", sum(rx) / 2, pivot)
    check("Pencil centred", sum(ry) / 2, sum(py) / 2)
    if py[0] > ry[0] or py[1] < ry[1]:
        raise ValueError("Pencil must span the ruler")
    lower, upper, single = map(bounds, blocks)
    check("Stack contact", upper[2][0], lower[2][1])
    for block in (lower, single):
        check("Block on ruler", block[2][0], rz[1])
    for block, arm in ((lower, -distance), (upper, -distance), (single, 2 * distance)):
        x, y, _ = block
        for start, stop in block:
            check("Cube edge", stop - start, d["block"])
        check("Lever arm", sum(x) / 2 - pivot, arm)
        check("Block centred across ruler", sum(y) / 2, sum(ry) / 2)
        if x[0] < rx[0] or x[1] > rx[1] or y[0] < ry[0] or y[1] > ry[1]:
            raise ValueError("Keep each block completely on the ruler")
    if lower[0][1] > single[0][0]:
        raise ValueError("Blocks overlap")
    print(
        f"Seesaw fit verified: arms {distance:g} and {2 * distance:g} cm, right end clearance {rx[1] - single[0][1]:g} cm"
    )


def _show_question(d, single, strips):
    """Rest the left end on the table under the stack and set the single cube beside the ruler."""
    height = d["pencil_height"]
    edge = -height / sqrt(3) / 2
    reach = d["scale_length"] / 2 + d["border"] + edge
    bpy.context.view_layer.update()
    pivot = Matrix.Translation((edge, 0, height))
    tilt = pivot @ Matrix.Rotation(-asin(height / reach), 4, "Y") @ pivot.inverted()
    waiting = [single, *strips]
    fixed = ("Pencil", "Tape")
    for obj in bpy.context.scene.objects:
        if obj.type == "MESH" and obj not in waiting and obj.name.split(".")[0] not in fixed:
            obj.matrix_world = tilt @ obj.matrix_world
    drop = Matrix.Translation(Vector(d["waiting_cube"]) - Vector((single.location.x, 0, height + d["thickness"])))
    for obj in waiting:
        obj.matrix_world = drop @ obj.matrix_world


def assemble() -> None:
    """Check all three trials, then pose the start of the middle one without its answer."""
    d = dimensions()
    pencil = _support(d)
    ruler = _ruler(d)
    size = d["block"]
    z = d["pencil_height"] + d["thickness"] + size / 2
    blue = material("Blue stained wood", (0.012, 0.32, 0.73), (13, 1, 15), 0.017)
    blocks = [box("Block", (0, 0, z + dz), (size, size, size), blue, 0.09) for dz in (0, size, 0)]
    near, middle, far = d["stack_distances"]
    if not 0 < near < middle < far:
        raise ValueError("Choose three increasing stack distances")
    for distance in (near, far, middle):
        blocks[0].location.x = blocks[1].location.x = -distance
        blocks[2].location.x = 2 * distance
        _check_fit(d, pencil, ruler, blocks, distance)
    _marks(d, middle)
    strips = [obj for obj in bpy.context.scene.objects if obj.name.startswith("Cube strip")][-2:]
    _show_question(d, blocks[2], strips)
    surface = material("Pale sage", (0.54, 0.71, 0.66), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (160, 160, 2), surface, 0.15)
    for position, power, span in [((-21, -16, 29), 11500, 21), ((25, 16, 23), 6500, 26)]:
        light(position, (0, 0, 2), power, span)
