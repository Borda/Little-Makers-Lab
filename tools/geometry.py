"""Build and measure common lab parts in Blender world coordinates.

Purpose: Share recurring geometry operations while keeping each experiment's fit rules local.
Scope: Coordinates and lengths use the studio's centimetres. A transformed bounding box can
    extend farther than the actual mesh after rotation, so callers choose the required measurement.
Usage: Import the needed operations from geometry in a lab's Blender model script.
Outputs: Constructors add parts to the current collection. Measurements return world-axis
    limits without moving the model or applying its modifiers permanently.
Failure: Blender errors propagate. A failed length comparison raises ValueError with both readings.
Used by: Lab assembly scripts loaded by tools/studio.py during model checks and rendering.
"""

from math import atan2, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box

TOLERANCE = 1e-9


def box_bounds(obj: bpy.types.Object) -> list[tuple[float, float]]:
    """Measure the eight transformed corners of the supplied object's bounding box."""
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def evaluated_box_bounds(obj: bpy.types.Object) -> list[tuple[float, float]]:
    """Include modifiers and constraints when measuring the transformed bounding box."""
    return box_bounds(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()))


def mesh_bounds(obj: bpy.types.Object) -> list[tuple[float, float]]:
    """Measure the evaluated mesh vertices along all three world axes."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points, strict=True)]


def mesh_extent(obj: bpy.types.Object, axis: int) -> tuple[float, float]:
    """Measure the evaluated mesh vertices along one world axis."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    coords = [(part.matrix_world @ vertex.co)[axis] for vertex in part.data.vertices]
    return min(coords), max(coords)


def check_length(label: str, measured: float, expected: float) -> None:
    """Check a centimetre measurement against the design length, allowing for rounding."""
    if not isclose(measured, expected, abs_tol=1e-5):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def mesh_object(name: str, vertices: list, faces: list, surface: bpy.types.Material) -> bpy.types.Object:
    """Link a mesh defined by vertices and faces to the active collection with one material."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(surface)
    return part


def flat_disc(
    name: str, center: tuple, radius: float, depth: float, finish: bpy.types.Material, *, sides: int = 96
) -> bpy.types.Object:
    """Create a vertical cylinder with flat shading on every face."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius, depth=depth, location=center)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    return part


def smooth_cylinder(
    name: str, center: tuple, radius: float, depth: float, finish: bpy.types.Material, *, sides: int
) -> bpy.types.Object:
    """Smooth the cylinder's side panels while retaining flat circular ends."""
    part = flat_disc(name, center, radius, depth, finish, sides=sides)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def beveled_cylinder(
    name: str, center: tuple, radius: float, length: float, finish: bpy.types.Material, *, horizontal: bool = False
) -> bpy.types.Object:
    """Make an axial part for the AA holder or socket."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=length, location=center, rotation=(0, pi / 2 if horizontal else 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.026, length / 4)
    bevel.segments = 3
    return obj


def insulated_lead(name: str, coords: list, finish: bpy.types.Material) -> None:
    """Lay an insulated clip lead through a list of positions on the bench."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.095
    curve.bevel_resolution = 4
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(coords) - 1)
    for point, position in zip(spline.bezier_points, coords):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def plan_stroke(
    name: str, start: tuple, end: tuple, z: float, ink: bpy.types.Material, width: float = 0.11
) -> bpy.types.Object:
    """Paint a straight path between the given plan coordinates."""
    a, b = Vector(start), Vector(end)
    centre = (a + b) / 2
    mark = box(name, (*centre, z), ((b - a).length, width, 0.012), ink, 0)
    mark.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    return mark


def cardboard_ring(
    name: str, centre: tuple, radius: float, wall: float, height: float, surface: bpy.types.Material
) -> bpy.types.Object:
    """Model one open cardboard ring standing on its cut end.

    Args:
        name: Blender object name.
        centre: Centre of the bottom edge in centimetres.
        radius: Outer radius of the roll.
        wall: Wall thickness of the roll.
        height: Height of the ring.
        surface: Material for the cardboard.

    Returns:
        The closed tube mesh with outer, inner, top and bottom faces.

    Examples:
        >>> ring = cardboard_ring("Ring", (0, 0, 0), 2.25, 0.1, 3, card)  # doctest: +SKIP
    """
    x, y, z = centre
    sides = 64
    loops = ((radius, 0), (radius, height), (radius - wall, height), (radius - wall, 0))
    vertices = [
        (x + r * cos(2 * pi * i / sides), y + r * sin(2 * pi * i / sides), z + h)
        for r, h in loops
        for i in range(sides)
    ]
    faces: list[tuple[int, int, int, int]] = []
    for loop in range(len(loops)):
        start, end = loop * sides, (loop + 1) % len(loops) * sides
        faces.extend((start + i, start + (i + 1) % sides, end + (i + 1) % sides, end + i) for i in range(sides))
    return mesh_object(name, vertices, faces, surface)


def check_marking_band(d: dict, diameter: float) -> float:
    """Return the overlap of the printed marking band wrapped once around a roll.

    Args:
        d: Lab dimensions in centimetres with `marking_band` as length and width, `ring_height` and `band_overlap`.
        diameter: Outer roll diameter.

    Returns:
        Overlap in centimetres after one full turn.

    Raises:
        ValueError: If the band is not one ring high or too short to meet around the roll.

    Examples:
        >>> round(check_marking_band({"marking_band": [16, 3], "ring_height": 3, "band_overlap": 0.25}, 5), 2)
        0.29
    """
    length, width = d["marking_band"]
    overlap = length - pi * diameter
    if not isclose(width, d["ring_height"], abs_tol=1e-5):
        raise ValueError("The marking band must be exactly one ring high")
    if overlap < d["band_overlap"]:
        raise ValueError("The marking band must overlap itself around the widest roll")
    return overlap


def segment_gap(p1: Vector, q1: Vector, p2: Vector, q2: Vector) -> float:
    """Return the shortest distance between two straight segments.

    Args:
        p1: Start of the first segment.
        q1: End of the first segment.
        p2: Start of the second segment.
        q2: End of the second segment.

    Returns:
        Shortest distance in the units of the points; zero when the segments touch or cross.

    Examples:
        >>> segment_gap(Vector((0, 0)), Vector((1, 0)), Vector((0, 2)), Vector((1, 2)))  # doctest: +SKIP
        2.0
    """
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, b, c, f = d1.dot(d1), d2.dot(d2), d1.dot(d2), d1.dot(r), d2.dot(r)
    denom = a * e - b * b
    s = min(max((b * f - c * e) / denom, 0.0), 1.0) if denom > TOLERANCE else 0.0
    t = (b * s + f) / e
    if t < 0:
        t, s = 0.0, min(max(-c / a, 0.0), 1.0)
    elif t > 1:
        t, s = 1.0, min(max((b - c) / a, 0.0), 1.0)
    return (p1 + d1 * s - p2 - d2 * t).length
