"""Float two closed bottles in a tub and check that each one fits completely under water.

Purpose: Show the setup before the first push and check the room for both bottles in the tub.
Scope: Blender builds a molded tub, its water, two empty bottles with screwed-on caps and a folded towel.
    The buoyant push follows from volume and mass. No movement of the water or the bottles is simulated.
Usage: Run make model bottle-push-back or make render bottle-push-back from the repository root.
Outputs: Populate the shared studio with the tub on paving and print the push of each bottle.
Failure: A tub too short or shallow, bottles that touch or too similar pushes stop model generation.
Used by: The local studio workflow for the bottle-push-back lab's illustrated opening.
"""

from math import cos, pi, sin

import bpy
from basin import molded_basin, shallow_fill
from geometry import check_length, mesh_extent, mesh_object, smooth_cylinder
from liquids import liquid
from studio import box, dimensions, light, material

SIDES = 72


def _check_room(d: dict) -> None:
    """Keep both bottles clear of the tub when they lie on the water and when they are pushed under."""
    length, width, height = d["tub"]
    depth = d["water_depth"]
    pushes = []
    for name in ("small", "large"):
        long, across, volume, mass = d[name]
        if (length - long) / 2 < d["end_gap"]:
            raise ValueError(f"The {name} bottle needs more room at its ends")
        if depth - d["cover_water"] - across < d["floor_gap"]:
            raise ValueError(f"The water is too shallow to cover the {name} bottle")
        rise = volume / (length * width)
        if height - depth - rise < d["rim_gap"]:
            raise ValueError(f"The water comes too near the rim above the {name} bottle")
        pushes.append((volume - mass) * 0.00981)
        print(f"{name} bottle: push {pushes[-1]:.1f} N, water rises {rise:.1f} cm")
    if pushes[1] < 2.5 * pushes[0]:
        raise ValueError("The large bottle must push back clearly harder than the small one")
    # The oldest challenge fills the large bottle until its remaining air matches the small bottle.
    print(f"Water in the large bottle for an equal push: {(pushes[1] - pushes[0]) / 0.00981:.0f} ml")


def _bottle(name: str, size: list, y: float, bottom: float, finishes: tuple) -> None:
    """Lay one closed bottle on the water with its cap to the right."""
    long, across, _, _ = size
    r, neck = across / 2, 1.25
    foot, shoulder = -long / 2, long / 2 - 2.6
    start = shoulder - 1.1 * r
    outer = [(0, foot + 0.5), (r - 0.9, foot), (r - 0.2, foot + 0.4), (r, foot + 1.2)]
    for x in (foot + 0.22 * long, start - 0.05 * long):
        outer += [(r, x - 0.4), (r - 0.14, x), (r, x + 0.4)]
    for i in range(15):
        s = i / 14
        outer.append((r + (neck - r) * (1 - cos(pi * s)) / 2, start + (shoulder - start) * s))
    outer += [(neck, long / 2 - 1.6), (0, long / 2 - 1.6)]
    axis = bottom + r
    vertices = [
        (x, y + q * cos(2 * pi * i / SIDES), axis + q * sin(2 * pi * i / SIDES)) for q, x in outer for i in range(SIDES)
    ]
    faces = [
        (j * SIDES + i, j * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + i)
        for j in range(len(outer) - 1)
        for i in range(SIDES)
    ]
    pet, paper, plastic = finishes
    shell = mesh_object(f"{name} bottle", vertices, faces, pet)
    for face in shell.data.polygons:
        face.use_smooth = True
    middle = foot + 0.43 * long
    label = smooth_cylinder(f"{name} label", (middle, y, axis), r + 0.03, 0.24 * long, paper, sides=SIDES)
    cap = smooth_cylinder(f"{name} cap", (long / 2 - 0.9, y, axis), 1.55, 1.8, plastic, sides=SIDES)
    for part in (label, cap):
        part.rotation_euler = (0, pi / 2, 0)
    bpy.context.view_layer.update()
    check_length(f"{name} bottle length", mesh_extent(cap, 0)[1] - mesh_extent(shell, 0)[0], long)
    check_length(f"{name} bottle width", mesh_extent(shell, 1)[1] - mesh_extent(shell, 1)[0], across)


def assemble() -> None:
    """Check the room under water, then show both bottles at rest on the surface."""
    d = dimensions()
    _check_room(d)
    length, width, height = d["tub"]
    wall, corner, level = d["wall"], d["corner"], d["water_depth"]
    teal = material("Teal molded plastic", (0.03, 0.36, 0.36), (3, 3, 3), 0.001, 0.3)
    molded_basin(length, width, wall, wall, height, corner, teal)
    water = material("Water", (0.035, 0.48, 0.68), (0.65, 0.72, 1), 0.06, 0.17)
    liquid(water)
    shallow_fill(length, width, wall, level, corner, water)

    front, back = d["rows"]
    if back - front <= (d["small"][1] + d["large"][1]) / 2 + 3:
        raise ValueError("Leave open water between the two bottles")
    if front - d["small"][1] / 2 < 3 - width / 2 or back + d["large"][1] / 2 > width / 2 - 3:
        raise ValueError("Keep both bottles off the walls of the tub")
    pet = material("Clear PET plastic", (0.6, 0.82, 0.93), (1, 1, 1), 0, 0.1)
    liquid(pet, (0.62, 0.86, 0.97), ripple=0, index=1.12, transmission=0.55)
    paper = material("Blue paper label", (0.05, 0.3, 0.72), (4, 4, 4), 0.001, 0.4)
    red = material("Red plastic cap", (0.86, 0.13, 0.08), (4, 4, 4), 0.001, 0.35)
    for name, y in (("small", front), ("large", back)):
        _bottle(name.capitalize(), d[name], y, wall + level - d["draft"], (pet, paper, red))

    wide, deep, high = d["towel"]
    if d["towel_x"] - wide / 2 < length / 2 + 4 * wall + 2:
        raise ValueError("The towel must lie beside the tub")
    cotton = material("Teal cotton towel", (0.2, 0.62, 0.58), (14, 14, 14), 0.02)
    for i in range(3):
        box("Folded towel", (d["towel_x"], 0, high * (i + 0.5) / 3), (wide, deep, high / 3 - 0.04), cotton, 0.7)
    stone = material("Pale stone paving", (0.72, 0.69, 0.62), (1.4, 1.4, 1.4), 0.02)
    box("Ground joints", (0, 0, -3.4), (400, 400, 5), material("Sand", (0.5, 0.46, 0.38), (6, 6, 6), 0.02), 0)
    for i in range(-3, 4):
        for j in range(-3, 4):
            box("Paving slab", (50 * i + 12, 50 * j + 8, -1.5), (49.3, 49.3, 3), stone, 0.4)
    light((-60, -50, 110), (0, 0, 8), 130000, 40)
    light((70, 40, 90), (0, 0, 8), 45000, 50)
