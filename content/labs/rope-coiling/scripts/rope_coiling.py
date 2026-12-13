"""Build the circular and figure-eight cord bundles around cup forms.

Purpose: Give the winding comparison an editable model with the same length of cord in both trials.
Scope: Dimensions are nominal centimetres. The raised paths represent stacks of turns around overturned paper
    cups. The model describes placement and direction while winding, and it has no friction or payout simulation.
Usage: Run make model rope-coiling or make render rope-coiling from the repository root.
Outputs: Add two cord shapes, paper cups, a supporting table and lighting to the shared studio scene.
Failure: Insufficient clearances or a mismatch in path length stops the model before publication.
Used by: The builder that prepares the illustrated image for the rope-coiling lab.
"""

from itertools import chain, pairwise
from math import acos, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _arc(center, radius, start, stop):
    """Sample a circular sweep at sub-millimetre chord error."""
    return [
        (center + radius * cos(start + (stop - start) * i / 120), radius * sin(start + (stop - start) * i / 120))
        for i in range(121)
    ]


def _cord(name, points, radius, finish):
    """Sweep a round cord along the winding path."""
    path = bpy.data.curves.new(name, "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = radius
    path.bevel_resolution = 5
    path.use_fill_caps = True
    thread = path.splines.new("POLY")
    thread.points.add(len(points) - 1)
    for vertex, point in zip(thread.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new(name, path)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _winding(name, offset, guides, loop, d, finishes):
    """Wind the same measured cord length, checking form clearance and finished mesh width."""
    cord_radius = d["cord_radius"]
    length = d["length"]
    # Subdivide diagonal spans so their clearance is checked between the cup tangencies.
    full_loop = [Vector(loop[0])]
    for start, stop in pairwise(loop):
        a, b = Vector(start), Vector(stop)
        samples = max(1, int((b - a).length / cord_radius) + 1)
        full_loop.extend(a.lerp(b, i / samples) for i in range(1, samples + 1))
    lap = sum((b - a).length for a, b in pairwise(full_loop))
    if length <= lap or full_loop[0] != full_loop[-1]:
        raise ValueError(f"{name} must include more than one complete turn")

    # The figure eight crosses at equal half-lap intervals. A rise exceeding one diameter per half-lap
    # separates its strands at the crossing.
    pitch = 4.6 * cord_radius if len(guides) == 2 else 2.15 * cord_radius
    rise = pitch / lap
    total = 0.0
    points = [Vector((full_loop[0].x + offset, full_loop[0].y, cord_radius))]
    for a, b in pairwise(chain(full_loop, full_loop[1:] * (int(length / lap) + 1))):
        run = (b - a).length
        segment = run * (1 + rise * rise) ** 0.5
        used = min(segment, length - total)
        destination = a.lerp(b, used / segment)
        total += used
        points.append(Vector((destination.x + offset, destination.y, cord_radius + total * rise)))
        if total >= length:
            break

    actual_length = sum((b - a).length for a, b in pairwise(points))
    clearance = min((Vector((p.x - offset - x, p.y))).length for p in points for x in guides)
    if not isclose(actual_length, length, abs_tol=0.003) or clearance < d["cup_radius"] + cord_radius:
        raise ValueError(f"{name} length or guide clearance out of bounds")
    if points[-1].z + cord_radius >= d["cup_height"]:
        raise ValueError(f"{name} extends above the cup forms")

    rope = _cord(name, points, cord_radius, finishes[0])
    tail = [points[-1]]
    for point in reversed(points[:-1]):
        tail.append(point)
        if (tail[0] - point).length >= 1:
            break
    _cord("Marked pulling end", tail, cord_radius * 1.025, finishes[1])
    bpy.context.view_layer.update()
    mesh = rope.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    if mesh is None or min(v.co.z for v in mesh.vertices) < -0.003 or len(mesh.vertices) < len(points):
        raise ValueError(f"{name} mesh must rest on the worktop with a round cross-section")
    print(f"{name} fit: {actual_length:g} cm cord; {clearance - d['cup_radius']:.3f} cm axis-to-rim clearance")


def assemble() -> None:
    """Place both windings on the tabletop and confirm radial clearance at the forms."""
    d = dimensions()
    cord = material("Ocean blue braided cord", (0.024, 0.24, 0.42), (23, 23, 23), 0.014)
    end = material("Orange endpoint marker", (0.92, 0.25, 0.04), (12, 12, 12), 0.005)
    paper = material("Soft sage paper cups", (0.56, 0.79, 0.61), (15, 15, 15), 0.011)
    rim = material("Rolled paper rims", (0.80, 0.91, 0.76), (8, 8, 8), 0.010)
    surface = material("Warm porcelain worktop", (0.76, 0.69, 0.60), (9, 9, 9), 0.009)
    shift = d["half_spacing"]
    middle = d["cup_radius"] + d["gap"] / 2
    for x in (-shift, shift - middle, shift + middle):
        bpy.ops.mesh.primitive_cone_add(
            vertices=80,
            radius1=d["cup_radius"],
            radius2=d["cup_radius"] * 0.68,
            depth=d["cup_height"],
            location=(x, 0, d["cup_height"] / 2),
        )
        cup = bpy.context.object
        cup.name = "Turned paper cup"
        cup.data.materials.append(paper)
        for face in cup.data.polygons:
            face.use_smooth = len(face.vertices) == 4
        bpy.ops.mesh.primitive_torus_add(
            major_radius=d["cup_radius"] - 0.075, minor_radius=0.075, location=(x, 0, 0.075)
        )
        bpy.context.object.data.materials.append(rim)
    radius = d["cup_radius"] + d["cord_radius"] + 0.04
    circle = _arc(0, radius, -pi / 2, 3 * pi / 2)
    circle[-1] = circle[0]
    _winding("Circular coil", -shift, (0,), circle, d, (cord, end))
    theta = acos(-radius / middle)
    eight = [
        (0.0, 0.0),
        *_arc(middle, radius, theta, -theta),
        *_arc(-middle, radius, pi - theta, pi + theta),
        (0.0, 0.0),
    ]
    _winding("Figure-eight coil", shift, (-middle, middle), eight, d, (cord, end))
    box("Table", (0, 0, -0.9), (130, 100, 1.8), surface, 0.1)
    light((-20, -14, 33), (0, 0, 2), 17000, 25)
    light((24, 12, 26), (0, 0, 2), 9500, 20)
