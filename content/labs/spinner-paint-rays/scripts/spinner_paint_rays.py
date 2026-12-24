"""Model an open salad spinner with a stack of paper plates and drops of paint.

Purpose: Check that the plates lie flat inside the closed spinner and that the drops start apart on the ring.
Scope: Blender revolves the bowl, basket, plates, lid and cups and lays them on a tabletop. The scene uses
    centimetres. How far the paint runs needs a physical trial.
Usage: Run make model spinner-paint-rays or make render spinner-paint-rays from the repository root.
Outputs: Populate the shared studio with the open spinner, its lid, two cups of paint and a teaspoon.
Failure: Plates wider than the basket floor, touching drops, a blocked lid or a crank past the rim raise ValueError.
Used by: The local studio workflow for the spinner-paint-rays lab's illustrated opening.
"""

from math import cos, pi, sin

import bpy
from playroom import kitchen_table
from studio import box, dimensions, material

Profile = list[tuple[float, float]]


def _revolve(name: str, profile: Profile, place: tuple, finish: bpy.types.Material) -> None:
    """Turn a list of radii and heights around an upright axis."""
    n = 96
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    body = bpy.data.objects.new(name, mesh)
    body.location = place
    bpy.context.collection.objects.link(body)


def _drop(name: str, place: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one smooth ellipsoid."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=place, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _check(d: dict) -> None:
    """Compare the sizes that decide whether the child can set up and close the spinner."""
    if d["plate_diameter"] + 1 > d["basket_floor"]:
        raise ValueError("The plates must lie flat on the basket floor with room for a finger")
    if d["basket_top"] + 1 > d["bowl_diameter"] - 2 * d["wall"]:
        raise ValueError("The basket must turn inside the bowl without touching it")
    stack = d["basket_lift"] + d["wall"] + d["plate_height"] + (d["plate_count"] - 1) * d["plate_pitch"]
    if stack + 3 > d["bowl_height"] or d["basket_lift"] + d["basket_height"] >= d["bowl_height"]:
        raise ValueError("The stack and the basket must stay well below the closed lid")
    spacing = d["ring_diameter"] * sin(pi / d["drops"])
    if spacing < 1.5 * d["drop_diameter"]:
        raise ValueError("The drops must start apart")
    if (d["plate_flat"] - d["ring_diameter"] - d["drop_diameter"]) / 2 < 2:
        raise ValueError("Paint needs at least 2 cm of flat plate outside the ring")
    if d["lid_diameter"] <= d["bowl_diameter"] or d["crank_reach"] + 1.4 > d["lid_diameter"] / 2:
        raise ValueError("The lid must cover the bowl and the crank must stay inside its rim")


def _spinner(x: float, d: dict) -> None:
    """Stand the bowl with its basket, plates, pencil ring and drops."""
    wall, r, high = d["wall"], d["bowl_diameter"] / 2, d["bowl_height"]
    clear = material("Pale blue plastic", (0.5, 0.72, 0.82), (5, 5, 5), 0.002)
    white = material("White moulded plastic", (0.84, 0.86, 0.87), (5, 5, 5), 0.002)
    slot = material("Shaded plastic slot", (0.3, 0.42, 0.48), (5, 5, 5), 0.001)
    foot = 0.8 * r
    bowl = [(0, 0), (foot, 0), (r, high), (r - wall, high), (foot - wall, wall), (0, wall)]
    _revolve("Spinner bowl", bowl, (x, 0, 0), clear)

    top, floor, low = d["basket_top"] / 2, d["basket_floor"] / 2, d["basket_lift"]
    tall = d["basket_height"]
    basket = [(0, 0), (floor + wall, 0), (top, tall), (top - wall, tall), (floor, wall), (0, wall)]
    _revolve("Basket", basket, (x, 0, low), white)
    lean = (top - wall - floor) / (tall - wall)
    for k in range(28):
        a = 2 * pi * k / 28
        corners = []
        for z, side in ((2.2, -1), (2.2, 1), (tall - 1.6, 1), (tall - 1.6, -1)):
            reach = floor + lean * (z - wall) - 0.03
            corners.append((x + reach * cos(a) - side * 0.28 * sin(a), reach * sin(a) + side * 0.28 * cos(a), low + z))
        mesh = bpy.data.meshes.new("Basket slot")
        mesh.from_pydata(corners, [], [(0, 1, 2, 3)])
        mesh.materials.append(slot)
        bpy.context.collection.objects.link(bpy.data.objects.new("Basket slot", mesh))

    paper = material("White paper plate", (0.93, 0.92, 0.88), (12, 12, 12), 0.003)
    flat, rim, up = d["plate_flat"] / 2, d["plate_diameter"] / 2, d["plate_height"]
    base = low + wall
    for k in range(d["plate_count"]):
        plate = [(0, 0), (flat, 0), (rim, up), (rim, up + 0.06), (flat - 0.02, 0.06), (0, 0.06)]
        _revolve("Paper plate", plate, (x, 0, base + k * d["plate_pitch"]), paper)
    face = base + (d["plate_count"] - 1) * d["plate_pitch"] + 0.06

    ring = d["ring_diameter"] / 2
    pencil = material("Graphite paper line", (0.16, 0.18, 0.2), (12, 12, 12), 0.001)
    _revolve("Pencil ring", [(ring - 0.06, 0.01), (ring + 0.06, 0.01)], (x, 0, face), pencil)
    red = material("Glossy red tempera", (0.86, 0.09, 0.05), (4, 4, 4), 0.001, 0.2)
    size = d["drop_diameter"] / 2
    for k in range(d["drops"]):
        a = 2 * pi * k / d["drops"]
        _drop("Paint drop", (x + ring * cos(a), ring * sin(a), face), (size, size, 0.22), red)


def assemble() -> None:
    """Check the sizes and lay out the open spinner, its lid, the paints and the teaspoon."""
    d = dimensions()
    _check(d)
    _spinner(-16, d)

    teal = material("Teal moulded plastic", (0.02, 0.42, 0.38), (5, 5, 5), 0.002)
    dark = material("Dark teal moulded plastic", (0.01, 0.3, 0.28), (5, 5, 5), 0.002)
    yellow = material("Yellow moulded plastic", (0.95, 0.58, 0.06), (5, 5, 5), 0.002)
    r, x = d["lid_diameter"] / 2, 12.6
    lid = [(0, 0), (r, 0), (r, 1.1), (r - 0.5, 1.6), (r - 2.2, 1.6), (r - 2.5, 1.35), (0, 1.35)]
    _revolve("Spinner lid", lid, (x, 0, 0), teal)
    _revolve("Crank hub", [(0, 1.35), (1.5, 1.35), (1.5, 2.3), (0, 2.3)], (x, 0, 0), dark)
    reach = d["crank_reach"]
    box("Crank arm", (x + reach / 2, 0, 2.6), (reach + 2.4, 1.8, 0.6), dark, 0.25)
    knob = [(0, 2.9), (0.9, 2.9), (1.2, 4.6), (1.0, 5.2), (0, 5.3)]
    _revolve("Crank knob", knob, (x + reach, 0, 0), yellow)

    cup = material("White paper cup", (0.88, 0.89, 0.88), (8, 8, 8), 0.002)
    paints = {"red": (0.86, 0.09, 0.05), "blue": (0.05, 0.3, 0.8)}
    for y, (name, colour) in zip((7.6, -1.8), paints.items(), strict=True):
        _revolve("Cup", [(0, 0), (2.5, 0), (3.2, 5), (3.0, 5), (2.35, 0.2), (0, 0.2)], (32, y, 0), cup)
        tempera = material(f"Glossy {name} tempera", colour, (4, 4, 4), 0.001, 0.2)
        _revolve("Paint", [(0, 3.4), (2.77, 3.4)], (32, y, 0), tempera)

    steel = material("Brushed steel", (0.62, 0.66, 0.7), (60, 4, 4), 0.002)
    _drop("Teaspoon bowl", (35.2, -9.6, 0.42), (2.4, 1.6, 0.42), steel)
    box("Teaspoon handle", (29, -9.6, 0.35), (8.4, 0.8, 0.25), steel, 0.12)
    kitchen_table(82, 40, material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004))
    print(f"{d['plate_count']} plates of {d['plate_diameter']} cm fit the closed spinner, {d['drops']} drops apart")
