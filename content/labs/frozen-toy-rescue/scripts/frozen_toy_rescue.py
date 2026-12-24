"""Stand a toy car frozen in a disc of ice inside a shallow basin with two cups ready.

Purpose: Check that the ice leaves equal room for pouring at both ends of the car and that all water fits the basin.
Scope: Model the setup before the first pour, with untouched ice and two empty cups. Units are centimetres. The model
    does not simulate melting or flowing water.
Usage: Run make model frozen-toy-rescue or make render frozen-toy-rescue from the repository root.
Outputs: Populate the shared studio with the basin, the ice, the car, two cups and a kitchen table.
Failure: Raise ValueError when a size, clearance or volume would spoil the test or the safety rule.
Used by: The local studio workflow for the frozen-toy-rescue lab's illustrated opening.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from basin import molded_basin
from playroom import kitchen_table
from studio import box, dimensions, material


def _mesh(name: str, points: list, faces: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Link a mesh with one finish to the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    return part


def _turned(name: str, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around the vertical axis."""
    n = 96
    points = [(r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in profile for j in range(n)]
    faces: list[tuple] = [tuple(reversed(range(n))), tuple(range(len(points) - n, len(points)))]
    faces += [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    part = _mesh(name, points, faces, finish)
    for face in part.data.polygons[2:]:
        face.use_smooth = True
    return part


def _car(floor: float, size: list) -> None:
    """Build a chunky toy car with its nose and headlights on the left."""
    length, width, height = size
    red = material("Red plastic paint", (0.75, 0.05, 0.035), (5, 5, 5), 0.001, 0.25, finish="plastic")
    window = material("Pale window plastic", (0.45, 0.66, 0.75), (5, 5, 5), 0.001, 0.15)
    lamp = material("Yellow plastic headlight", (0.98, 0.72, 0.12), (5, 5, 5), 0.001, 0.25)
    tyre = material("Tyre rubber", (0.03, 0.04, 0.05), (9, 9, 9), 0.004)
    wheel = 0.2 * height
    box("Car body", (0, 0, floor + 0.44 * height), (length, width - 0.3, 0.52 * height), red, 0.4)
    half, low, top = 0.5 * width - 0.32, floor + 0.69 * height, floor + height
    outline = [(-0.3, low), (0.32, low), (0.2, top), (-0.16, top)]
    points = [(a * length, side * (half if z == low else half - 0.2), z) for side in (-1, 1) for a, z in outline]
    faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    soft = _mesh("Car cabin", points, faces, red).modifiers.new("Soft edges", "BEVEL")
    soft.width, soft.segments = 0.12, 3
    for left, right in ((-0.21, -0.01), (0.03, 0.23)):
        panes = []
        for a, z in ((left, 0), (right, 0), (min(right, 0.16), 1), (max(left, -0.13), 1)):
            share = 0.16 + 0.62 * z
            panes.append((a * length, -half + 0.2 * share - 0.025, low + share * (top - low)))
        _mesh("Side window", panes, [(0, 1, 2, 3)], window)
    for side in (-1, 1):
        box("Headlight", (-length / 2, side * 0.3 * width, floor + 0.58 * height), (0.25, 0.8, 0.6), lamp, 0.1)
        for end in (-0.27, 0.27):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=48,
                radius=wheel,
                depth=0.7,
                location=(end * length, side * (width / 2 - 0.35), floor + wheel),
                rotation=(pi / 2, 0, 0),
            )
            bpy.context.object.name = "Car wheel"
            bpy.context.object.data.materials.append(tyre)


def _check(d: dict) -> None:
    """Compare the car, the ice, the cups and the water with the basin."""
    length, _, height = d["car"]
    thick, across = d["ice_height"], d["ice_width"]
    if min(d["car"][0], across) <= d["child_mouth"]:
        raise ValueError("The car and the ice must be larger than a child's mouth")
    if not 0.4 * height < thick < 0.69 * height:
        raise ValueError("The ice must cover the wheels and stay below the windows")
    spot = (across - length) / 2
    if spot < 5:
        raise ValueError("The child needs 5 cm of ice for pouring in front of the car and behind it")
    if min(d["basin"]) < across + 4:
        raise ValueError("The ice must stand clear of the basin walls")
    top, foot = d["cup_top"] / 2 - d["cup_wall"], d["cup_foot"] / 2 - d["cup_wall"]
    room = pi * d["cup_height"] * (top**2 + top * foot + foot**2) / 3
    if room < d["serving"]:
        raise ValueError("Each cup must hold the listed serving")
    ice = pi * thick * (across**2 + across * d["ice_foot"] + d["ice_foot"] ** 2) / 12
    level = (d["water_total"] + ice) / (d["basin"][0] * d["basin"][1])
    if level > d["basin_height"] - 2:
        raise ValueError("All the water must stay 2 cm under the basin rim")
    if d["cup_x"] - d["cup_top"] / 2 < d["basin"][0] / 2 + 4 * d["basin_wall"]:
        raise ValueError("The cups must stand clear of the basin")
    print(f"Ice {ice:.0f} ml, {spot:g} cm at each end of the car, cup {room:.0f} ml, water at most {level:.1f} cm deep")


def assemble() -> None:
    """Show the frozen car before the first pour."""
    d = dimensions()
    _check(d)
    floor = d["basin_floor"]
    kitchen_table(76, 46, material("Pale cotton mat", (0.80, 0.86, 0.88), (18, 18, 8), 0.004))
    grey = material("White plastic basin", (0.93, 0.94, 0.94), (8, 8, 8), 0.003, 0.4)
    length, width = d["basin"]
    molded_basin(length, width, floor, d["basin_wall"], d["basin_height"], 3, grey)

    frozen = material("Cloudy ice", (0.62, 0.88, 0.99), (3, 3, 3), 0.05, 0.12)
    shader = frozen.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.8
    shader.inputs["IOR"].default_value = 1.31
    foot, rim, high = d["ice_foot"] / 2, d["ice_width"] / 2, d["ice_height"]
    base = floor + 0.01
    profile = [(foot, base), (rim - 0.35, floor + 0.6 * high), (rim, floor + high - 0.2), (rim - 0.2, floor + high)]
    ice = _turned("Disc of ice", profile, frozen)
    across = max(v.co.x for v in ice.data.vertices) - min(v.co.x for v in ice.data.vertices)
    if not isclose(across, d["ice_width"], abs_tol=0.01):
        raise ValueError("The disc of ice must match the listed width")
    _car(floor + 0.02, d["car"])

    top, bottom, tall, wall = d["cup_top"] / 2, d["cup_foot"] / 2, d["cup_height"], d["cup_wall"]
    outline = [
        (bottom, 0),
        (top, tall - 0.15),
        (top + 0.15, tall),
        (top - wall, tall),
        (bottom - wall, wall),
    ]
    for name, side, colour in (("Red cup", -1, (0.80, 0.07, 0.04)), ("Blue cup", 1, (0.05, 0.22, 0.65))):
        plastic = material(f"{name} plastic", colour, (5, 5, 5), 0.001, 0.3, finish="plastic")
        _turned(name, outline, plastic).location.x = side * d["cup_x"]
