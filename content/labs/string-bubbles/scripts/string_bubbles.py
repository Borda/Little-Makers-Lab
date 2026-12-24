"""Lay the open string loop in its tray of soapy water on the lawn.

Purpose: Show the finished loop, opened to the distance that every trial uses, inside the tray it is dipped in.
Scope: Import dimensions from the builder's prepared centimetre data. Measure the straws, the string path and the
    clearance in the tray. The round bubbles above the grass are static decoration and show no walking pace.
Usage: Run make model string-bubbles to measure the fit, or make render string-bubbles to inspect the two views.
Outputs: Add the straw meshes, threaded loop, tray, solution, lawn, bubbles and lights before the studio saves the scene.
Failure: Raise an error before publishing if the string cannot fit the straws or the open loop cannot fit the tray.
Used by: The studio loader for the string bubbles experiment.
"""

from math import cos, isclose, pi, radians, sin, tau
from random import Random

import bpy
from geometry import mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _tube(x, z, outer, inner, length, paper):
    """Make an open-ended straw along the tray with a bore the string can pass through."""
    rings = [(outer, -length / 2), (outer, length / 2), (inner, length / 2), (inner, -length / 2)]
    sides = 48
    vertices = [
        (x + radius * cos(tau * index / sides), along, z + radius * sin(tau * index / sides))
        for radius, along in rings
        for index in range(sides)
    ]
    faces = [
        (a * sides + index, b * sides + index, b * sides + (index + 1) % sides, a * sides + (index + 1) % sides)
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))
        for index in range(sides)
    ]
    return mesh_object("Open drinking straw", vertices, faces, paper)


def _loop(spread, length, level, radius, twine):
    """Thread one closed cord through both straws and return its length."""
    coords = [(side * spread / 2, end * length / 2, level) for side, end in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    curve = bpy.data.curves.new("Closed cord path", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    path = curve.splines.new("POLY")
    path.points.add(len(coords) - 1)
    for vertex, coord in zip(path.points, coords, strict=True):
        vertex.co = (*coord, 1)
    path.use_cyclic_u = True
    loop = bpy.data.objects.new("Threaded cotton loop", curve)
    bpy.context.collection.objects.link(loop)
    loop.data.materials.append(twine)
    box("Knot", (2.5, length / 2, level + 0.05), (0.62, 0.46, 0.46), twine, 0.2)
    return sum((Vector(after) - Vector(before)).length for before, after in zip(coords, coords[1:] + coords[:1]))


def _tray(width, depth, plastic):
    """Build the open tray around its inner size and return the height of its floor."""
    rim, base, wall = 0.55, 0.3, 2.4
    box("Tray base", (0, 0, base / 2), (width + 2 * rim, depth + 2 * rim, base), plastic, 0.1)
    for side in (-1, 1):
        box("Tray end", (side * (width + rim) / 2, 0, wall / 2), (rim, depth + 2 * rim, wall), plastic, 0.2)
        box("Tray side", (0, side * (depth + rim) / 2, wall / 2), (width + 2 * rim, rim, wall), plastic, 0.2)
    return base


def _lawn(width, depth):
    """Grow short grass blades around the tray and leave its footprint free."""
    turf = material("Short turf", (0.09, 0.16, 0.03), (0.7, 0.9, 1), 0.4)
    blades = material("Grass blades", (0.17, 0.36, 0.05), (3, 5, 3), 0.03)
    box("Lawn floor", (0, 0, -1), (300, 300, 2), turf, 0)
    rng = Random(7)
    vertices: list[tuple[float, float, float]] = []
    faces: list[tuple[int, ...]] = []
    for _ in range(9000):
        x, y = rng.uniform(-62, 62), rng.uniform(-75, 45)
        if abs(x) < width / 2 + 1.8 and abs(y) < depth / 2 + 1.8:
            continue
        angle, tall = rng.uniform(0, tau), rng.uniform(1.4, 3.2)
        across = Vector((cos(angle), sin(angle), 0)) * 0.13
        lean = Vector((-sin(angle), cos(angle), 0)) * rng.uniform(0.1, 0.9)
        root = Vector((x, y, -0.05))
        middle, tip = root + lean * 0.4 + Vector((0, 0, tall * 0.6)), root + lean + Vector((0, 0, tall))
        first = len(vertices)
        vertices.extend(tuple(point) for point in (root - across, root + across, middle + across, tip, middle - across))
        faces.append(tuple(range(first, first + 5)))
    mesh_object("Lawn blades", vertices, faces, blades)


def _bubble(center, radius, soap):
    """Float one round bubble as a thin, clear shell."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius, location=center)
    ball = bpy.context.object
    ball.name = "Floating bubble"
    ball.data.materials.append(soap)
    for face in ball.data.polygons:
        face.use_smooth = True


def _soap_skin():
    """Return a clear skin that turns white and coloured only towards its rim."""
    soap = material("Soap skin", (0.8, 0.93, 1), (1, 1, 1), 0, 0.03, finish="glass")
    tree = soap.node_tree
    shader = tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0
    shader.inputs["Thin Film Thickness"].default_value = 420
    edge = tree.nodes.new("ShaderNodeLayerWeight")
    edge.inputs["Blend"].default_value = 0.25
    span = tree.nodes.new("ShaderNodeMapRange")
    span.inputs["To Min"].default_value = 0.03
    span.inputs["To Max"].default_value = 0.85
    tree.links.new(edge.outputs["Facing"], span.inputs["Value"])
    tree.links.new(span.outputs["Result"], shader.inputs["Alpha"])
    return soap


def assemble() -> None:
    """Fit the string through its straws and the open loop into the shallow tray."""
    d = dimensions()
    length, spread = d["straw_length"], d["opening"]
    outer, radius = d["straw_diameter"] / 2, d["string_diameter"] / 2
    inner = outer - d["straw_wall"]
    width, depth = d["tray_inner"]
    paper = material("Saffron paper straws", (0.95, 0.44, 0.025), (18, 18, 2), 0.006)
    twine = material("Coral cotton twine", (0.83, 0.14, 0.041), (8, 8, 13), 0.008)
    plastic = material("Teal plastic tray", (0.02, 0.35, 0.35), (7, 7, 7), 0.004)
    surface = _tray(width, depth, plastic) + 0.5
    # The light straws float, so the whole cord stays in view just above the solution.
    level = surface + radius + 0.05
    for side in (-1, 1):
        straw = _tube(side * spread / 2, level, outer, inner, length, paper)
        if not isclose(straw.dimensions.y, length, abs_tol=0.00001):
            raise ValueError(f"{straw.name} length differs from the string path")
    perimeter = _loop(spread, length, level, radius, twine)
    if radius >= inner or not isclose(perimeter, d["string_cut"] - d["knot_allowance"]):
        raise ValueError("The loop must pass through both straws with the ends reserved for a knot")
    if width < spread + 2 * outer or depth < length + 2 * radius:
        raise ValueError("The open loop must fit inside the tray")
    print(f"Loop {perimeter:g} cm; opening {spread:g} × {length:g} cm; tray {width:g} × {depth:g} cm")
    print(
        f"Clearance {(width - spread) / 2 - outer:.1f} cm at each end and {(depth - length) / 2 - radius:.1f} cm at each side"
    )
    solution = material("Soapy water", (0.55, 0.80, 0.86), (0.7, 0.7, 0.7), 0.002, 0.12)
    box("Soap mixture", (0, 0, surface - 0.25), (width, depth, 0.5), solution, 0)
    _lawn(width, depth)
    soap = _soap_skin()
    for center, size in (((-19, -9, 10), 3.6), ((-19, 6, 7), 2.0), ((19, -13, 10), 2.7)):
        _bubble(center, size, soap)
    bpy.ops.object.light_add(type="SUN", rotation=(radians(38), radians(-24), pi / 5))
    bpy.context.object.data.energy = 4.6
    bpy.context.object.data.angle = radians(3)
    light((-30, 30, 45), (0, 0, 0), 9000, 40)
