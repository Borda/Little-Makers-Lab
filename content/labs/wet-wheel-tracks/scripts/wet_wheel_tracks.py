"""Set out the narrow puddle, the resting balance bike and the teddy that marks the middle of the bend.

Purpose: Check that the puddle wets nearly the whole tyre, that both wheels fit in it and that the bend round the teddy
    leaves two tracks far enough apart to see. Show the place before the first ride.
Scope: Work in centimetres on level paving. The gap uses the steady circle of a bike whose back wheel follows its frame.
    Wobble, spray, drying and the length of a visible track are not simulated. No track is shown.
Usage: Run make model wet-wheel-tracks or make render wet-wheel-tracks from the project root.
Outputs: Print the measurements and leave the puddle, bike, bottles and teddy in the shared Blender studio.
Failure: Reject a puddle that is too short or too wide, a bend too tight for the bike, tracks too close together or
    parts that touch.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import cos, pi, sin, sqrt

import bpy
from geometry import mesh_bounds, mesh_object, smooth_cylinder
from mathutils import Matrix, Vector
from studio import box, dimensions, material


def _close(label, measured, expected, tolerance=0.05):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _tube(name, points, radius, finish):
    """Bend a round tube through the given points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, co in zip(path.points, points, strict=True):
        point.co = (*co, 1)
    curve.materials.append(finish)
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    return part


def _wheel(name, x, d):
    """Stand one tyre and its plastic disc on the ground with the axle across the lane."""
    r, w = d["wheel_diameter"] / 2, d["tyre_width"]
    rubber = material("Tyre", (0.05, 0.05, 0.055), (8, 8, 8), 0.02, 0.85)
    bpy.ops.mesh.primitive_torus_add(
        major_segments=96, minor_segments=16, major_radius=r - w / 2, minor_radius=w / 2, location=(x, 0, r)
    )
    tyre = bpy.context.object
    tyre.name = name
    tyre.rotation_euler = (pi / 2, 0, 0)
    tyre.data.materials.append(rubber)
    disc = smooth_cylinder(
        "Wheel disc", (x, 0, r), r - w + 0.5, 2.4, material("Grey rim", (0.55, 0.57, 0.6), (9, 9, 9), 0.002), sides=64
    )
    disc.rotation_euler = (pi / 2, 0, 0)
    bpy.context.view_layer.update()
    _close(f"{name} on the ground", mesh_bounds(tyre)[2][0], 0)
    _close(f"{name} diameter", mesh_bounds(tyre)[2][1] - mesh_bounds(tyre)[2][0], d["wheel_diameter"])
    return tyre


def _bike(d, front):
    """Build the balance bike with its front tyre touching the ground at x = front."""
    r, rear = d["wheel_diameter"] / 2, front - d["wheelbase"]
    _wheel("Front tyre", front, d)
    _wheel("Rear tyre", rear, d)
    paint = material("Red frame", (0.75, 0.08, 0.05), (12, 12, 12), 0.002, 0.35)
    tr = d["tube_radius"]
    post = (rear + 15, 0, r + 10)
    head = (front - 9, 0, r + 28)
    for side in (-3, 3):
        _tube("Rear stay", [(rear, side, r), (post[0], side * 0.5, post[2])], tr * 0.7, paint)
        _tube("Fork blade", [(front, side, r), (head[0], side * 0.5, head[2] - 4)], tr * 0.7, paint)
    _tube("Main tube", [post, (head[0], 0, head[2] - 4)], tr, paint)
    _tube("Head tube", [(head[0], 0, head[2] - 6), head], tr * 1.2, paint)
    seat_top = d["seat_height"]
    _tube("Seat post", [post, (post[0] - 2, 0, seat_top - d["seat"][2])], tr * 0.8, paint)
    black = material("Black seat", (0.04, 0.05, 0.07), (10, 10, 10), 0.004, 0.5)
    seat = box("Seat", (post[0] - 2, 0, seat_top - d["seat"][2] / 2), tuple(d["seat"]), black, 1.2)
    bar = d["bar_height"]
    half = d["bar_width"] / 2
    _tube("Stem", [head, (head[0] - 2, 0, bar)], tr, paint)
    _tube("Handlebar", [(head[0] - 2, -half, bar), (head[0] - 2, half, bar)], tr * 0.8, paint)
    for side in (-1, 1):
        _tube("Grip", [(head[0] - 2, side * (half - 9), bar), (head[0] - 2, side * half, bar)], tr * 1.4, black)
    bpy.context.view_layer.update()
    _close("Seat height", mesh_bounds(seat)[2][1], seat_top)
    if bar <= seat_top:
        raise ValueError("The handlebar must stand above the seat")
    print(f"Bike {_bike_length(d):g} cm long, seat {seat_top:g} cm, handlebar {d['bar_width']:g} cm wide")


def _resting_lean(d):
    """Return the lean that puts both tyres and one handlebar grip on the ground, and the lift it needs."""
    half_tyre = d["tyre_width"] / 2
    low, high = 0.0, pi / 2
    for _ in range(60):
        lean = (low + high) / 2
        tyre = half_tyre * (cos(lean) - 1)
        grip = (d["bar_height"] - d["tube_radius"] * 1.4) * cos(lean) - d["bar_width"] / 2 * sin(lean)
        low, high = (lean, high) if grip > tyre else (low, lean)
    return lean, half_tyre * (1 - cos(lean))


def _lay_down(d, parts):
    """Lay the checked bike on its side, because a balance bike has no stand."""
    lean, lift = _resting_lean(d)
    fallen = Matrix.Translation((0, 0, lift)) @ Matrix.Rotation(-lean, 4, "X")
    for part in parts:
        part.matrix_world = fallen @ part.matrix_world
    bpy.context.view_layer.update()
    print(f"Resting bike leans {lean * 180 / pi:.0f} degrees")


def _oval(name: str, center: tuple, size: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Make a smooth rounded part of the toy with the given outer size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    part.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return part


def _teddy(x: float, y: float, height: float) -> list:
    """Sit a round teddy on the paving, facing the viewer."""
    fur = material("Brown plush", (0.55, 0.29, 0.12), (14, 14, 14), 0.03)
    pale = material("Cream plush", (0.93, 0.78, 0.56), (14, 14, 14), 0.02)
    dark = material("Dark thread", (0.02, 0.03, 0.05), (8, 8, 8), 0.002)
    u = height / 22
    parts: list[tuple[str, tuple[float, ...], tuple[float, ...], bpy.types.Material]] = [
        ("Body", (0, 0, 6), (11, 10, 12), fur),
        ("Tummy", (0, -1.6, 6), (8, 8, 9), pale),
        ("Head", (0, -0.5, 15), (11.5, 10, 10), fur),
        ("Muzzle", (0, -4.6, 13.8), (5, 4, 3.8), pale),
        ("Nose", (0, -6.5, 14.6), (1.6, 1, 1.1), dark),
    ]
    for side in (-1, 1):
        parts += [
            ("Ear", (side * 4.6, 0, 19.9), (4.2, 2.6, 4.2), fur),
            ("Inner ear", (side * 4.6, -0.9, 19.9), (2.6, 1.4, 2.6), pale),
            ("Eye", (side * 2.2, -5, 16.4), (1.1, 0.9, 1.3), dark),
            ("Arm", (side * 5.6, -2, 8), (4, 4.6, 7.5), fur),
            ("Leg", (side * 4, -5, 2.2), (4.4, 9, 4.4), fur),
            ("Sole", (side * 4, -9, 2.2), (3, 1.2, 3), pale),
        ]
    return [
        _oval(name, (x + a * u, y + b * u, c * u), tuple(value * u for value in size), surface)
        for name, (a, b, c), size, surface in parts
    ]


def _sun():
    """Light the lanes with soft afternoon sun and open sky."""
    bpy.ops.object.light_add(type="SUN", location=(-300, -400, 500))
    sun = bpy.context.object
    sun.rotation_euler = (Vector((0, 0, 0)) - sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.6
    sun.data.angle = 0.06
    sun.data.color = (1, 0.92, 0.8)


def _bike_length(d):
    """Return the length of the bike over both tyres."""
    return d["wheelbase"] + d["wheel_diameter"]


def _check_puddle(d):
    """Let both tyres roll through nearly one whole turn while the feet stay beside the water."""
    turn = pi * d["wheel_diameter"]
    if d["puddle_length"] != _bike_length(d) or d["puddle_length"] < 0.85 * turn:
        raise ValueError("The puddle must be as long as the bike and wet most of the tyre")
    if not 2 * d["tyre_width"] < d["puddle_width"] <= 20:
        raise ValueError("The puddle must be wider than the tyres and narrow enough for feet beside it")
    print(f"Puddle {d['puddle_length']:g} cm wets {d['puddle_length'] / turn:.0%} of the {turn:.0f} cm round the tyre")
    print(f"Puddle needs about {d['puddle_length'] * d['puddle_width'] * d['puddle_depth'] / 1000:.2f} litres")


def _check_bend(d):
    """Measure the gap between the two tracks on a steady circle round the teddy."""
    for steps in (d["steps"], d["steps"] + 2):
        radius = steps * d["step"]
        if radius < 2 * d["wheelbase"]:
            raise ValueError("Seat the teddy farther away, the bend is too tight")
        gap = radius - sqrt(radius**2 - d["wheelbase"] ** 2)
        if gap < d["smallest_gap"]:
            raise ValueError("The tracks lie too close together, use a tighter bend")
        print(f"Teddy {radius:g} cm from the puddle: tracks {gap:.1f} cm apart in the bend")


def _puddle(d):
    """Pour a thin sheet of water with an uneven edge along the ride."""
    length, half, n = d["puddle_length"], d["puddle_width"] / 2, 96
    rim = []
    for i in range(n):
        a = 2 * pi * i / n
        wave = 0.9 + 0.1 * sin(5 * a) * sin(2 * a)
        square = (abs(cos(a)) ** 5 + abs(sin(a)) ** 5) ** -0.2
        rim.append((-length / 2 + length / 2 * square * cos(a), half * wave * square * sin(a)))
    points = [(x, y, z) for z in (0, 0.12) for x, y in rim]
    faces = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)] + [tuple(range(n, 2 * n))]
    surface = material("Blue puddle", (0.16, 0.42, 0.62), (6, 6, 6), 0.002, 0.06)
    pool = mesh_object("Puddle", points, faces, surface)
    if abs(mesh_bounds(pool)[0][1]) > 0.5:
        raise ValueError("The puddle must end beside the teddy")


def _bottles(d):
    """Stand two full bottles beside the puddle."""
    clear = material("Clear bottle", (0.55, 0.78, 0.9), (20, 20, 20), 0.002, 0.15)
    label = material("Blue label", (0.07, 0.3, 0.7), (20, 20, 20), 0.002)
    cap = material("Red cap", (0.75, 0.1, 0.06), (20, 20, 20), 0.002)
    h, r = d["bottle_height"], d["bottle_radius"]
    for x, y in d["bottles"]:
        if y - r <= d["puddle_width"] / 2:
            raise ValueError("Keep the bottles out of the puddle")
        smooth_cylinder("Bottle", (x, y, h * 0.38), r, h * 0.76, clear, sides=48)
        smooth_cylinder("Bottle label", (x, y, h * 0.4), r + 0.05, h * 0.3, label, sides=48)
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=r, radius2=1.4, depth=h * 0.16, location=(x, y, h * 0.84))
        bpy.context.object.data.materials.append(clear)
        bpy.ops.object.shade_smooth()
        smooth_cylinder("Cap", (x, y, h * 0.96), 1.6, h * 0.08, cap, sides=32)


def assemble() -> None:
    """Check the puddle and the bend, then set out every part before the first ride."""
    d = dimensions()
    _check_puddle(d)
    _check_bend(d)
    paving = material("Dry tarmac", (0.42, 0.43, 0.44), (2.5, 2.5, 2.5), 0.05, 0.9)
    box("Paving", (-80, 100, -1), (900, 900, 2), paving, 0)
    _puddle(d)
    _bottles(d)
    before = set(bpy.context.scene.objects)
    _bike(d, d["bike_start"])
    _lay_down(d, set(bpy.context.scene.objects) - before)
    if d["bike_start"] + d["wheel_diameter"] / 2 >= -d["puddle_length"]:
        raise ValueError("The bike must rest before the start of the puddle")
    toy = _teddy(0, d["steps"] * d["step"], d["teddy_height"])
    bpy.context.view_layer.update()
    base = min((part.matrix_world @ v.co).z for part in toy for v in part.data.vertices)
    _close("Teddy on the paving", base, 0, 0.1)
    _sun()
