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

from math import atan2, isclose, pi

import bpy
from mathutils import Vector
from studio import box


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
