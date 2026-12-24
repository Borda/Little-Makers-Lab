"""Lay a tapered paper cup and a cardboard tube on the floor, one metre from a soft toy.

Purpose: Check that the cup rests on its rim and base, that its rolling circle is clear to see and fits the floor.
Scope: Work in centimetres from the prepared geometry. Rolling, sliding and friction are not simulated. The circle
    follows from the taper of the cup alone.
Usage: Run make model circling-paper-cup or make render circling-paper-cup from the repository root.
Outputs: Print measurements and leave the cup, the tube, the toy and the floor in the shared studio.
Failure: Raise ValueError for a lifted cup, a taper that is too small, an uneven tube or too little floor.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import asin, cos, hypot, isclose, sin, tau

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import dimensions, light, material


def _shell(name: str, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Sweep a closed wall section of (length, radius) points round the Y axis."""
    count = 96
    rings = len(profile)
    vertices = [(r * sin(tau * i / count), y, r * cos(tau * i / count)) for y, r in profile for i in range(count)]
    faces = [
        (
            ring * count + i,
            ring * count + (i + 1) % count,
            (ring + 1) % rings * count + (i + 1) % count,
            (ring + 1) % rings * count + i,
        )
        for ring in range(rings)
        for i in range(count)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    part.modifiers.new("Crisp edges", "EDGE_SPLIT").split_angle = 0.6
    return part


def _oval(name: str, center: tuple, size: tuple, surface: bpy.types.Material) -> None:
    """Make a smooth rounded part of the toy with the given outer size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    part.data.materials.append(surface)
    bpy.ops.object.shade_smooth()


def _teddy(x: float, height: float) -> None:
    """Sit a round teddy on the floor, facing the start."""
    fur = material("Brown plush", (0.55, 0.29, 0.12), (14, 14, 14), 0.03)
    pale = material("Cream plush", (0.93, 0.78, 0.56), (14, 14, 14), 0.02)
    dark = material("Dark thread", (0.02, 0.03, 0.05), (8, 8, 8), 0.002)
    u = height / 22
    parts: list[tuple[str, tuple[float, ...], tuple[float, ...], bpy.types.Material]] = [
        ("Body", (0, 0, 6), (10, 11, 12), fur),
        ("Tummy", (-1.6, 0, 6), (8, 8, 9), pale),
        ("Head", (-0.5, 0, 15), (10, 11.5, 10), fur),
        ("Muzzle", (-4.6, 0, 13.8), (4, 5, 3.8), pale),
        ("Nose", (-6.5, 0, 14.6), (1, 1.6, 1.1), dark),
    ]
    for side in (-1, 1):
        parts += [
            ("Ear", (0, side * 4.6, 19.9), (2.6, 4.2, 4.2), fur),
            ("Inner ear", (-0.9, side * 4.6, 19.9), (1.4, 2.6, 2.6), pale),
            ("Eye", (-5, side * 2.2, 16.4), (0.9, 1.1, 1.3), dark),
            ("Arm", (-2, side * 5.6, 8), (4.6, 4, 7.5), fur),
            ("Leg", (-5, side * 4, 2.2), (9, 4.4, 4.4), fur),
            ("Sole", (-9, side * 4, 2.2), (1.2, 3, 3), pale),
        ]
    for name, (a, b, c), size, surface in parts:
        _oval(name, (x + a * u, b * u, c * u), tuple(value * u for value in size), surface)


def _rolling_circle(d: dict) -> tuple[float, float]:
    """Find the radii of the circles drawn by the rim and by the base when the cup rolls without sliding."""
    rim, base = d["rim_radius"], d["base_radius"]
    slant = hypot(d["cup_height"], rim - base)
    return slant * rim / (rim - base), slant * base / (rim - base)


def assemble() -> None:
    """Place both rollers at the start and check contacts, taper and free floor."""
    d = dimensions()
    rim, base, height = d["rim_radius"], d["base_radius"], d["cup_height"]
    if rim - base < 0.8:
        raise ValueError("The rim must be clearly wider than the base")
    outer, inner = _rolling_circle(d)
    if not 2 * outer < 0.6 * d["teddy_distance"] or 2 * outer > d["floor_side"] / 2 - 10:
        raise ValueError("The cup must turn back well before the toy and stay on the clear floor")

    red = material("Red paper cup", (0.80, 0.16, 0.10), (12, 12, 12), 0.006)
    kraft = material("Cardboard core", (0.55, 0.38, 0.22), (12, 12, 12), 0.012)
    wall = d["cup_wall"]
    profile = [(0, rim), (height, base), (height, 0), (height - 0.6, 0), (height - 0.6, base - wall), (0, rim - wall)]
    cup = _shell("Paper cup", profile, red)
    tilt = asin((rim - base) / hypot(height, rim - base))
    half = d["start_gap"] / 2
    lift = rim * cos(tilt)
    cup.matrix_world = Matrix.Translation(Vector((0, half - height / 2, lift))) @ Matrix.Rotation(-tilt, 4, "X")

    radius, length, card = d["tube_radius"], d["tube_length"], d["tube_wall"]
    tube = _shell("Tube", [(0, radius), (length, radius), (length, radius - card), (0, radius - card)], kraft)
    tube.location = (0, -half - length / 2, radius)

    bpy.context.view_layer.update()
    for part, first, last in ((cup, rim, base), (tube, radius, radius)):
        ends = {}
        reach = max(v.co.y for v in part.data.vertices)
        for y, size in ((0, first), (reach, last)):
            ring = [v for v in part.data.vertices if isclose(v.co.y, y, abs_tol=1e-4)]
            if not isclose(max(v.co.x for v in ring), size, abs_tol=1e-4):
                raise ValueError(f"{part.name}: wrong width at one end")
            ends[y] = min((part.matrix_world @ v.co).z for v in ring)
        if any(abs(z) > 0.01 for z in ends.values()):
            raise ValueError(f"{part.name} must touch the floor at both ends, gaps {ends}")
    if d["start_gap"] < height / 2 + length / 2 + 4:
        raise ValueError("The cup and the tube need a gap between them")

    _teddy(d["teddy_distance"], d["teddy_height"])
    floorboards()
    for pos, power, size in [((-50, -70, 120), 60000, 60), ((90, 80, 130), 50000, 70)]:
        light(pos, (45, 0, 4), power, size)
    print(f"One turn: rim {tau * rim:.1f} cm, base {tau * base:.1f} cm, both tube ends {tau * radius:.1f} cm")
    print(
        f"Rolling circle: rim {2 * outer:.1f} cm across, base {2 * inner:.1f} cm. Toy {d['teddy_distance']:g} cm away"
    )
