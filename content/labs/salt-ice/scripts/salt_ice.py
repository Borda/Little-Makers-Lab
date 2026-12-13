"""Build two ice cubes in matching shallow dishes at the start of each salt trial.

Purpose: Give the illustrator the same starting geometry for all three controlled comparisons.
Scope: Place equal ice cubes on equal dishes and model a visible patch of salt on one top.
    The fixed salt-grain layout identifies the treated cube in the opening view.
Usage: Run make model salt-ice or make render salt-ice from the project root.
Outputs: Provide scene objects and measured clearances for dish rims, cubes and salt.
Failure: Raise ValueError if a cube touches a rim, sits off its dish or cannot support its salt.
Used by: The shared studio for the geometric verification and two illustrated views of this lab.
"""

from math import isclose
from random import Random

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh bounds in the scene's centimetre coordinates."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = obj.evaluated_get(graph)
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def assemble() -> None:
    """Pair and measure the trays, ice and grain contact before lighting the scene."""
    d = dimensions()
    width, base = d["dish_width"], d["dish_base"]
    lip, rise, edge = d["rim_width"], d["rim_height"], d["ice"]
    x = (width + d["gap"]) / 2
    ceramic = material("Terracotta glaze", (0.62, 0.22, 0.13), (0.9, 0.9, 0.9), 0.006, 0.29)
    ice = material("Ice", (0.50, 0.88, 0.99), (6, 6, 6), 0.035, 0.16)
    ice_surface = ice.node_tree.nodes.get("Principled BSDF")
    ice_surface.inputs["Transmission Weight"].default_value = 0.68
    ice_surface.inputs["IOR"].default_value = 1.31
    salt = material("Table salt", (1.0, 0.99, 0.94), (30, 30, 30), 0.01, 0.24)
    floor_bounds = []
    cube_top = None
    bevel = 0.30
    for side in (-1, 1):
        centre = side * x
        dish = box("Dish base", (centre, 0, base / 2), (width, width, base), ceramic, 0.13)
        rim_z = base + rise / 2
        ridge = (width - lip) / 2
        rims = [
            box("Side rim", (centre + sign * ridge, 0, rim_z), (lip, width, rise), ceramic, 0.11) for sign in (-1, 1)
        ]
        for sign in (-1, 1):
            rims.append(box("End rim", (centre, sign * ridge, rim_z), (width - 2 * lip, lip, rise), ceramic, 0.11))
        cube = box("Ice cube", (centre, 0, base + edge / 2), (edge,) * 3, ice, bevel)
        floor = _bounds(dish)
        cube_size = _bounds(cube)
        left, right, front, back = map(_bounds, rims)
        clearance = min(
            cube_size[0][0] - left[0][1],
            right[0][0] - cube_size[0][1],
            cube_size[1][0] - front[1][1],
            back[1][0] - cube_size[1][1],
        )
        if (
            clearance <= 0
            or not isclose(cube_size[2][0], floor[2][1], abs_tol=0.00001)
            or not all(isclose(hi - lo, edge, abs_tol=0.00001) for lo, hi in cube_size)
        ):
            raise ValueError("Both ice cubes must sit flat and clear the rim at the same size")
        floor_bounds.append(floor)
        if side < 0:
            cube_top = cube_size
        print(f"{cube.name}: {edge:g} cm edge, {clearance:.2f} cm minimum rim clearance")
    gap = floor_bounds[1][0][0] - floor_bounds[0][0][1]
    if not isclose(gap, d["gap"], abs_tol=0.00001):
        raise ValueError("The dishes need an open gap to keep their meltwater separate")
    # Keep every grain on the flat part of the treated cube's top face.
    if cube_top is None:
        raise ValueError("The salted cube is missing")
    rng = Random(21)
    grain_size = d["salt_grain"]
    for _ in range(34):
        px, py = -x + rng.uniform(-0.88, 0.88), rng.uniform(-0.88, 0.88)
        height = rng.uniform(0.55, 1.12) * grain_size
        grain = box("Salt grain", (px, py, cube_top[2][1] + height / 2), (grain_size, grain_size, height), salt, 0)
        grain.rotation_euler.z = rng.uniform(0, 3.14)
        grain_bounds = _bounds(grain)
        if not all(
            cube_top[i][0] + bevel < grain_bounds[i][0] < grain_bounds[i][1] < cube_top[i][1] - bevel for i in (0, 1)
        ) or not isclose(grain_bounds[2][0], cube_top[2][1], abs_tol=0.00001):
            raise ValueError("A grain of salt lies beyond the ice's flat top")
    print(f"Dishes: {gap:g} cm apart. All 34 illustrated grains sit on one cube.")
    counter = material("Light teal counter", (0.08, 0.32, 0.33), (9, 9, 9), 0.008)
    box("Counter", (0, 0, -1), (160, 160, 2), counter, 0)
    light((-12, -9, 18), (0, 0, 1), 3000, 13)
    light((10, 12, 17), (0, 0, 1), 4300, 11)
