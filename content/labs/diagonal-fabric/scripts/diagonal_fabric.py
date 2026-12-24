"""Build a small woven fabric square with a drawn face and measure an illustrative sheared pose.

Purpose: Show the change in angle between two sets of woven threads when a square is tugged across its diagonal, so the square outline becomes a rhombus.
Scope: Read centimetres from out/geometry.json and check the width of the traced circle in three directions. The geometry
    preserves the length along both thread directions as the angle changes. There is no physical stretch simulation.
Usage: Run make model diagonal-fabric or make render diagonal-fabric from the repository root.
Outputs: Add the model cloth at rest, its drawn face, tape, lid, tabletop, and lighting to the shared Blender scene.
Failure: Raise an error when the circle position or the thread lengths disagree with the geometric setup.
Used by: The local Blender workflow for the fabric-on-the-bias lab.
"""

from math import cos, isclose, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _weave(side, count, width, cross, colors):
    """Make alternating raised and lowered ribbons in each yarn direction."""
    spacing = side / count
    for axis, cloth in enumerate(colors):
        along, across = (Vector((1, 0, 0)), cross) if axis == 0 else (cross, Vector((1, 0, 0)))
        vertices = []
        faces = []
        for string in range(count):
            yarn_pos = spacing * (string + 0.5) - side / 2
            start = len(vertices)
            for cell in range(count + 2):
                run = max(-side / 2, min(side / 2, spacing * (cell - 0.5) - side / 2))
                high = (axis + string + cell) % 2
                centre = along * run + across * yarn_pos
                centre.z = 0.10 + 0.063 * high
                vertices.extend(centre + across * (edge * width / 2) for edge in (-1, 1))
            faces.extend((i, i + 1, i + 3, i + 2) for i in range(start, len(vertices) - 2, 2))
        mesh = bpy.data.meshes.new("Woven ribbons")
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        obj = bpy.data.objects.new("Lengthwise threads" if axis == 0 else "Crosswise threads", mesh)
        bpy.context.collection.objects.link(obj)
        obj.data.materials.append(cloth)
        thickness = obj.modifiers.new("Thread thickness", "SOLIDIFY")
        thickness.thickness = 0.040
        thickness.offset = 0


def _widths(side, gauge, angle):
    """Measure the circle along both thread directions and one diagonal."""
    if gauge + 0.3 >= side:
        raise ValueError("The circle must fit on the sample with room around it")
    cross = Vector((cos(angle), sin(angle), 0))
    along = Vector((1, 0, 0))
    diagonal = gauge / (2 * sqrt(2))
    basis = [(gauge / 2, 0), (0, gauge / 2), (diagonal, diagonal)]
    return [2 * (along * u + cross * v).length for u, v in basis]


def _stroke(name, points, ink, closed=False):
    """Draw one line of ink on top of the cloth."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.075
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, (x, y) in zip(spline.points, points, strict=True):
        point.co = (x, y, 0.16, 1)
    spline.use_cyclic_u = closed
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(ink)


def _face(gauge, ink):
    """Draw the traced circle, two eyes, and a smile."""

    def arc(radius, first, last, middle=(0.0, 0.0), count=64):
        turns = [radians(first + (last - first) * i / count) for i in range(count)]
        return [(middle[0] + radius * cos(turn), middle[1] + radius * sin(turn)) for turn in turns]

    _stroke("Traced circle", arc(gauge / 2, 0, 360), ink, closed=True)
    _stroke("Smile", arc(1.5, 205, 335, (0, -0.2)), ink)
    for x in (-1.1, 1.1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.32, depth=0.06, location=(x, 0.8, 0.2))
        bpy.context.object.name = "Eye"
        bpy.context.object.data.materials.append(ink)


def _lid(gauge, look):
    """Lay the round lid beside the cloth."""
    for radius, depth, height in ((gauge / 2, 0.8, 0.4), (gauge / 2 - 0.5, 0.1, 0.84)):
        bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, vertices=96, location=(10, -1, height))
        lid = bpy.context.object
        lid.name = "Round lid"
        lid.data.materials.append(look)
        edge = lid.modifiers.new("Rounded rim", "BEVEL")
        edge.width = 0.04 if depth < 0.2 else 0.12
        edge.segments = 4


def assemble() -> None:
    """Check the circle in both poses and light the cloth at rest."""
    d = dimensions()
    side, gauge = d["side"], d["gauge"]
    start = _widths(side, gauge, radians(90))
    if not all(isclose(width, gauge, abs_tol=0.00001) for width in start):
        raise ValueError("The circle must start equally wide in all three directions")
    changed = _widths(side, gauge, radians(d["illustrated_angle"]))
    if not all(isclose(width, gauge, abs_tol=0.00001) for width in changed[:2]) or changed[2] <= gauge:
        raise ValueError("Shearing must preserve both thread directions and extend the chosen diagonal")
    print(f"Fabric fit verified: {side:g} cm side, {gauge:g} cm circle at rest, {changed[2]:.2f} cm diagonal in pose")

    cream = material("Pale flax", (0.86, 0.69, 0.35), (17, 18, 19), 0.027)
    gold = material("Gold flax", (0.66, 0.33, 0.07), (16, 20, 19), 0.030)
    _weave(side, d["yarn_count"], d["yarn_width"], Vector((0, 1, 0)), (cream, gold))
    _face(gauge, material("Navy ink", (0.01, 0.03, 0.08), (12, 12, 12), 0))
    box(
        "Tape",
        (-side / 2, 0, 0.21),
        (4, 1.6, 0.03),
        material("Yellow masking tape", (0.9, 0.62, 0.1), (9, 9, 9), 0.002),
        0.01,
    )
    _lid(gauge, material("Teal plastic lid", (0.03, 0.42, 0.38), (6, 6, 6), 0))
    surface = material("Pale blue tabletop", (0.36, 0.55, 0.62), (10, 11, 10), 0.008)
    box("Table", (0, 0, -0.5), (70, 60, 1), surface, 0.08)
    target = Vector((0, 0, 0))
    light((-10, -8, 17), target, 3500, 10)
    light((10, 6, 13), target, 2000, 9)
