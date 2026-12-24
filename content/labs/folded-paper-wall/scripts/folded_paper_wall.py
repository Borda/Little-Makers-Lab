"""Stand two equal folded cards on a table, one nearly flat and one half open, with a small toy between them.

Purpose: Check that both walls rest on the table and that the opening of the fold clearly changes their depth.
Scope: Work in centimetres. Each card has one upright fold that faces the viewer. Breath, sliding and falling are not
    simulated.
Usage: Run make model folded-paper-wall or make render folded-paper-wall from the repository root.
Outputs: Print the measured depths and leave the walls, the toy and the table in the shared studio.
Failure: Raise ValueError for a lifted card, unequal cards, depths that are too alike or parts that touch.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import cos, dist, isclose, radians, sin

import bpy
from studio import box, dimensions, light, material


def _wall(name: str, x: float, angle: float, d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Stand one card with its fold at the front and both halves running back."""
    half, turn = d["card_width"] / 2, radians(angle / 2)
    side, back, thick = half * sin(turn), half * cos(turn), d["card_thickness"]
    front = [(x - side, back), (x, 0), (x + side, back)]
    rear = [(a, b + thick) for a, b in front]
    outline = front + rear[::-1]
    n = len(outline)
    points = [(a, b, z) for z in (0, d["card_height"]) for a, b in outline]
    faces = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    # The outline is not convex, so each end is made of one face for each half of the card.
    faces += [(k + a, k + a + 1, k + n - 2 - a, k + n - 1 - a) for k in (0, n) for a in (0, 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    wall = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(wall)
    mesh.materials.append(finish)
    return wall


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
    """Sit a round teddy on the table, facing the viewer."""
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


def _span(parts: list, axis: int) -> tuple[float, float]:
    """Measure the parts along one axis in the finished scene."""
    values = [(part.matrix_world @ v.co)[axis] for part in parts for v in part.data.vertices]
    return min(values), max(values)


def assemble() -> None:
    """Place both walls and the toy, then check contact, equal cards, depths and gaps."""
    d = dimensions()
    left, right = d["wall_centres"]
    flat = _wall(
        "Nearly flat card", left, d["flat_angle"], d, material("Teal paper", (0.05, 0.5, 0.47), (9, 9, 9), 0.003)
    )
    opened = _wall(
        "Half-open card", right, d["open_angle"], d, material("Orange paper", (0.9, 0.4, 0.08), (9, 9, 9), 0.003)
    )
    gap = (_span([flat], 0)[1], _span([opened], 0)[0])
    toy = _teddy(sum(gap) / 2, 3, d["toy_height"])
    bpy.context.view_layer.update()

    depths = []
    for wall in (flat, opened):
        low, high = _span([wall], 2)
        if not isclose(low, 0, abs_tol=1e-4) or not isclose(high, d["card_height"], abs_tol=1e-4):
            raise ValueError(f"{wall.name} must stand on the table at full height")
        end, fold = wall.data.vertices[0].co, wall.data.vertices[1].co
        if not isclose(2 * dist(end, fold), d["card_width"], abs_tol=1e-3):
            raise ValueError(f"{wall.name} must be half of its card on each side of the fold")
        near, far = _span([wall], 1)
        depths.append(far - near - d["card_thickness"])
    if depths[1] < 3 * depths[0]:
        raise ValueError(f"The two walls must differ clearly in depth, now {depths}")
    toy_left, toy_right = _span(toy, 0)
    if toy_left - gap[0] < 1 or gap[1] - toy_right < 1:
        raise ValueError("The toy must stand clear of both walls")

    box("Kitchen table", (0, 6, -1), (170, 70, 2), material("Pale maple", (0.8, 0.62, 0.42), (0.2, 9, 6), 0.009), 0.2)
    box("Backdrop", (0, 90, 0), (300, 2, 200), material("Pale plaster wall", (0.6, 0.72, 0.74), (6, 6, 6), 0.004), 0)
    light((-50, -70, 90), (0, 0, 5), 60000, 50)
    light((80, -40, 80), (0, 0, 5), 30000, 60)
    print(f"Depth behind the fold {depths[0]:.1f} and {depths[1]:.1f} cm, both walls {d['card_height']:g} cm high")
