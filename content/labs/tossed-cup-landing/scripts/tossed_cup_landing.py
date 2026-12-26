"""Set three paper cups at the head of three rows, with seven more waiting one metre away.

Purpose: Check that a cup rests in each of the three ways and how far it may tilt before it falls on its side.
Scope: Work in centimetres from the prepared geometry. The balance point follows from an even paper wall and base.
    Tossing, bouncing and rolling are not simulated.
Usage: Run make model tossed-cup-landing or make render tossed-cup-landing from the repository root.
Outputs: Print the tilt limits and leave the cups, the toy and the carpet in the shared studio.
Failure: Raise ValueError for a cup that does not touch the carpet, a cup that is hard to topple, rows that cannot
    hold every cup or a tossing place too close to them.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import asin, atan2, cos, degrees, hypot, pi, sin, tau

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _cup_mesh(d: dict, finish: bpy.types.Material) -> bpy.types.Mesh:
    """Revolve the paper wall with its rolled lip and raised base, standing on its base ring."""
    rim, base, height, wall, recess = (
        d[key] for key in ("rim_radius", "base_radius", "cup_height", "cup_wall", "base_recess")
    )
    profile = [(base, 0), (rim, height - 0.25), (rim + 0.12, height - 0.12), (rim, height)]
    profile += [(rim - 0.12, height - 0.12), (rim - wall, height - 0.3)]
    inner = base + (rim - base) * recess / height - wall
    profile += [
        (inner, recess + wall),
        (0.001, recess + wall),
        (0.001, recess),
        (inner - wall, recess),
        (base - wall, 0),
    ]
    count, rings = 96, len(profile)
    points = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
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
    mesh = bpy.data.meshes.new("Paper cup")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return mesh


def _place(mesh: bpy.types.Mesh, name: str, matrix: Matrix) -> bpy.types.Object:
    """Set one cup of the shared shape on the carpet or in the stack."""
    cup = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(cup)
    cup.modifiers.new("Crisp edges", "EDGE_SPLIT").split_angle = 0.6
    cup.matrix_world = matrix
    return cup


def _balance_height(d: dict) -> float:
    """Find the height of the balance point from the areas of the paper wall and of the base."""
    rim, base, height = d["rim_radius"], d["base_radius"], d["cup_height"]
    side = pi * (rim + base) * hypot(height, rim - base)
    middle = height * (base + 2 * rim) / (3 * (base + rim))
    floor = pi * base**2
    return (side * middle + floor * d["base_recess"]) / (side + floor)


def _oval(name: str, center: tuple, size: tuple, surface: bpy.types.Material) -> None:
    """Make a smooth rounded part of the toy with the given outer size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    part.data.materials.append(surface)
    bpy.ops.object.shade_smooth()


def _teddy(x: float, y: float, height: float) -> None:
    """Sit a round teddy on the carpet, facing the rows."""
    fur = material("Brown plush", (0.55, 0.29, 0.12), (14, 14, 14), 0.03)
    pale = material("Cream plush", (0.93, 0.78, 0.56), (14, 14, 14), 0.02)
    dark = material("Dark thread", (0.02, 0.03, 0.05), (8, 8, 8), 0.002)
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
    u, turn = height / 22, 0.75
    for name, (a, b, c), size, surface in parts:
        spot = (x + (a * cos(turn) - b * sin(turn)) * u, y + (a * sin(turn) + b * cos(turn)) * u, c * u)
        _oval(name, spot, tuple(value * u for value in size), surface)
        bpy.context.object.rotation_euler.z = turn


def _check_room(d: dict) -> None:
    """Check that every cup fits in one row and that the tossing place stays clear of the rows."""
    longest = (d["cups"] - 2) * d["row_pitch"]
    if longest > d["rug_depth"] or d["row_pitch"] < 2 * d["rim_radius"] + 0.24:
        raise ValueError("One row must be able to hold all the tossed cups")
    if d["row_spacing"] < d["cup_height"] + 4:
        raise ValueError("The rows need a gap between them")
    if d["toss_distance"] < 3 * d["row_spacing"] or d["toss_distance"] + 3 * d["row_spacing"] > d["rug_length"]:
        raise ValueError("The tossing place must be clear of the rows and on the carpet")
    if d["clay_diameter"] / 2 > d["base_radius"] - d["cup_wall"]:
        raise ValueError("The clay ball must reach the base of the cup")


def assemble() -> None:
    """Rest a cup in each of the three ways, check the tilt limits and build the scene."""
    d = dimensions()
    _check_room(d)
    rim, base, height = d["rim_radius"], d["base_radius"], d["cup_height"]
    balance = _balance_height(d)
    limits = degrees(atan2(base, balance)), degrees(atan2(rim, height - balance))
    if max(limits) > 50 or min(limits) < 15:
        raise ValueError(f"The cup should fall on its side after a moderate tilt, limits {limits}")

    mesh = _cup_mesh(d, material("Blue paper cup", (0.10, 0.42, 0.78), (12, 12, 12), 0.004))
    middle, spacing = -d["toss_distance"] / 2, d["row_spacing"]
    front = -10.0
    slope = asin((rim + 0.12 - base) / hypot(height - 0.12, rim + 0.12 - base))
    lying = Matrix.Rotation(pi / 2 - slope, 4, "Y")
    drop = -min((lying @ v.co).z for v in mesh.vertices)
    cups = [
        _place(mesh, "Standing cup", Matrix.Translation(Vector((middle - spacing, front, 0)))),
        _place(mesh, "Lying cup", Matrix.Translation(Vector((middle - height / 2, front, drop))) @ lying),
        _place(
            mesh,
            "Upside-down cup",
            Matrix.Translation(Vector((middle + spacing, front, height))) @ Matrix.Rotation(pi, 4, "X"),
        ),
    ]
    bpy.context.view_layer.update()
    for cup in cups:
        low = min((cup.matrix_world @ v.co).z for v in mesh.vertices)
        if abs(low) > 1e-4:
            raise ValueError(f"{cup.name} must rest on the carpet, gap {low:.4f} cm")
    heights = [(cups[1].matrix_world @ v.co).z for v in mesh.vertices if v.co.z < 1e-6]
    if min(heights) > 0.02:
        raise ValueError(f"The lying cup must touch with its base edge too, gap {min(heights):.3f} cm")
    for index in range(d["cups"] - len(cups)):
        lift = index * d["nest_step"]
        _place(mesh, "Waiting cup", Matrix.Translation(Vector((-middle, front, lift))))

    _teddy(-10, -14, d["teddy_height"])
    floorboards(-0.8)
    rug = material("Cream woven fabric", (0.90, 0.78, 0.58), (5, 5, 5), 0.03)
    box("Carpet", (0, 0, -0.4), (d["rug_length"], d["rug_depth"], 0.8), rug, 0.3)
    for pos, power, size in [((-50, -70, 120), 60000, 60), ((90, 80, 130), 50000, 70)]:
        light(pos, (0, 0, 4), power, size)
    print(f"Balance point {balance:.1f} cm above the base of a {height:g} cm cup")
    print(f"Tilt limit {limits[0]:.0f} degrees when standing, {limits[1]:.0f} degrees when upside down")
    print(f"Longest possible row {(d['cups'] - 2) * d['row_pitch']:.0f} cm, tossing place {d['toss_distance']} cm away")
