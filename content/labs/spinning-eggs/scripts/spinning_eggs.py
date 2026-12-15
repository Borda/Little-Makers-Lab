"""Build the plate, bowl and two marked eggs and check that the spin and the waiting place fit.

Purpose: Check that a lying egg touches the plate and its spin circle fits the flat well with margin,
    that the waiting egg rests in the bowl and that both eggs carry their dots on top.
Scope: Work in centimetres from the prepared geometry. The egg is a Hugelschaffer egg lying on its side,
    the plate is a flat dinner plate and the bowl a plain kitchen bowl. Sizes are design estimates for a
    medium hen's egg. The view freezes the egg at rest. It does not simulate the spin, the liquid inside or
    the cracking of a shell.
Usage: Run make model spinning-eggs or make render spinning-eggs from the project root.
Outputs: Print measurements and leave the plate, the bowl, the eggs and the pen in the shared Blender studio.
Failure: Reject an egg that floats or sinks into the plate, a spin circle that reaches the rim or a bowl that
    cannot hold the waiting egg.
Used by: The studio for the mystery egg card and the chapter preview.
"""

from math import atan2, cos, hypot, radians, sin, sqrt, tau

import bpy
from geometry import beveled_cylinder, mesh_bounds, mesh_object
from playroom import kitchen_table
from studio import dimensions, light, material


def _close(label, measured, expected, tolerance=0.05):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _radius(d, x):
    """Give the half-width of the egg at distance x along its long axis."""
    length, width, shift = d["egg_length"], d["egg_width"], d["egg_offset"]
    return width / 2 * sqrt((length**2 - 4 * x**2) / (length**2 + 8 * shift * x + 4 * shift**2))


def _egg(d, name, shell):
    """Shape a sphere into an egg with its long axis along x and its centre at the origin."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=48, radius=1)
    egg = bpy.context.object
    egg.name = name
    for vertex in egg.data.vertices:
        along, side = vertex.co.z, hypot(vertex.co.x, vertex.co.y)
        x = along * d["egg_length"] / 2
        r = _radius(d, x) if side > 1e-9 else 0
        scale = r / side if side > 1e-9 else 0
        vertex.co = (x, vertex.co.x * scale, vertex.co.y * scale)
    for face in egg.data.polygons:
        face.use_smooth = True
    egg.data.materials.append(shell)
    return egg


def _dots(d, egg, centre, yaw, positions, ink):
    """Put one flat marker dot on top of the egg at each position along its axis."""
    for x in positions:
        top = _radius(d, x)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1)
        dot = bpy.context.object
        dot.name = "Marker dot"
        dot.scale = (d["dot_radius"], d["dot_radius"], d["dot_height"])
        dot.data.materials.append(ink)
        dot.location = (
            centre[0] + x * cos(yaw),
            centre[1] + x * sin(yaw),
            centre[2] + top,
        )
        dot.rotation_euler.z = yaw
        (_, _), (_, _), (z0, z1) = mesh_bounds(dot)
        if z1 <= centre[2] + top or z0 >= centre[2] + top:
            raise ValueError("Each dot must show above the shell and sit on it")


def _place(egg, centre, yaw):
    """Rotate the egg about its upright axis and put it at the centre."""
    egg.rotation_euler.z = yaw
    egg.location = centre


def _turned(name, rings, finish):
    """Turn a closed solid from rings of (radius, height); the first and last rings get flat caps."""
    count = 96
    vertices = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in rings for i in range(count)]
    last = len(vertices) - count
    faces = [tuple(reversed(range(count))), tuple(range(last, len(vertices)))]
    for start in range(0, last, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.5
    return part


def _plate(d, white):
    """Build a flat dinner plate whose rim rises from a flat well."""
    r, t, rim, well = d["plate_radius"], d["plate_thickness"], d["plate_rim"], d["well_radius"]
    if not 0 < t < rim and well < r:
        raise ValueError("The plate needs a flat well inside a rim that is higher than the well")
    return _turned("Dinner plate", [(r, 0), (r, rim), (well + 0.3, rim - 0.2), (well, t), (0.001, t)], white)


def _bowl(d, white):
    """Build a plain kitchen bowl and return it with its inner radius as a function of height."""
    b, rim, h, wall = d["bowl_base_radius"], d["bowl_rim_radius"], d["bowl_height"], d["bowl_wall"]
    inner = (b - wall, rim - wall)

    def width_at(z):
        return inner[0] + (z - wall) * (inner[1] - inner[0]) / (h - wall)

    rings = [(b, 0), (rim, h), (rim - wall, h), (inner[0], wall)]
    bowl = _turned("Kitchen bowl", rings, white)
    bowl.location = (d["bowl_x"], d["bowl_y"], 0)
    return bowl, width_at


def _check_plate_egg(d, egg):
    """Check that the egg lies on the flat well and that its spin circle keeps clear of the rim."""
    z0, z1 = mesh_bounds(egg)[2]
    sweep = max(hypot(v.co.x, v.co.y) for v in egg.data.vertices)
    _close("Egg length", 2 * max(v.co.x for v in egg.data.vertices), d["egg_length"])
    _close("Egg width", 2 * max(v.co.y for v in egg.data.vertices), d["egg_width"], 0.1)
    _close("Spin circle radius", sweep, d["egg_length"] / 2)
    _close("Egg lies on the well", z0, d["plate_thickness"], 0.001)
    margin = d["well_radius"] - sweep
    if margin < d["spin_margin"]:
        raise ValueError(f"The spin circle must stay {d['spin_margin']:g} cm inside the flat well")
    print(
        f"Egg on plate: {d['egg_length']:g} cm long, {z1 - z0:.2f} cm high, spin circle {2 * sweep:.2f} cm across, "
        f"{margin:.2f} cm clear of the rim slope, resting {z0 - d['plate_thickness']:.3f} cm above the well"
    )
    return margin


def _check_bowl_egg(d, egg, width_at):
    """Check that every point of the waiting egg lies inside the bowl and that it rests on the floor."""
    floor = d["bowl_wall"]
    z0 = mesh_bounds(egg)[2][0]
    _close("Waiting egg on the bowl floor", z0, floor, 0.001)
    worst = min(
        width_at(point.z) - hypot(point.x - d["bowl_x"], point.y - d["bowl_y"])
        for point in (egg.matrix_world @ v.co for v in egg.data.vertices)
    )
    if worst <= 0.5:
        raise ValueError("The waiting egg must lie at least 0.5 cm inside the bowl wall")
    print(f"Egg in bowl: closest approach to the bowl wall {worst:.2f} cm")


def assemble() -> None:
    """Stage the plate, the bowl, two marked eggs and a marker pen on a kitchen table."""
    d = dimensions()
    mat = material("Teal table mat", (0.05, 0.3, 0.36), (12, 12, 12), 0.006)
    kitchen_table(64, 44, mat)
    white = material("White china", (0.88, 0.9, 0.9), (4, 4, 4), 0.0004, 0.2)
    shell = material("Brown eggshell", (0.6, 0.34, 0.15), (20, 20, 20), 0.004, 0.45)
    ink = material("Marker ink", (0.02, 0.02, 0.03), (8, 8, 8), 0.0005, 0.3)
    _plate(d, white)
    _, width_at = _bowl(d, white)

    on_plate = _egg(d, "Egg with one dot", shell)
    yaw = radians(d["egg_yaw"])
    r_max = max(v.co.y for v in on_plate.data.vertices)
    _place(on_plate, (0, 0, d["plate_thickness"] + r_max), yaw)
    _dots(d, on_plate, on_plate.location, yaw, (0.6,), ink)

    waiting = _egg(d, "Egg with two dots", shell)
    yaw_bowl = radians(d["bowl_yaw"])
    _place(waiting, (d["bowl_x"], d["bowl_y"], d["bowl_wall"] + r_max), yaw_bowl)
    _dots(d, waiting, waiting.location, yaw_bowl, (-0.1, 1.2), ink)

    _check_plate_egg(d, on_plate)
    _check_bowl_egg(d, waiting, width_at)
    spin_gap = hypot(d["bowl_x"], d["bowl_y"]) - d["bowl_rim_radius"] - d["plate_radius"]
    if spin_gap <= 0:
        raise ValueError("The bowl must stand clear of the plate")
    pen_gap = abs(d["pen_y"]) - d["plate_radius"] - d["pen_radius"]
    if pen_gap <= 0:
        raise ValueError("The marker must lie clear of the plate")
    print(
        f"Bowl {spin_gap:.1f} cm and marker {pen_gap:.1f} cm clear of the plate; plate {2 * d['plate_radius']:g} cm across"
    )
    blue = material("Blue marker", (0.03, 0.25, 0.7), (10, 10, 10), 0.002, 0.3)
    pen = beveled_cylinder(
        "Marker", (d["pen_x"], d["pen_y"], d["pen_radius"]), d["pen_radius"], d["pen_length"], blue, horizontal=True
    )
    pen.rotation_euler.z = atan2(1, 6)
    light((-60, -80, 120), (-4, 0, 2), 95000, 90)
    light((70, -30, 100), (0, 0, 2), 50000, 80)
