"""Model a flat paper flower and two folded ones, on shallow water and on a dry plate.

Purpose: Check that the petals cover the centre, clear each other and fit the dish when they lie flat.
Scope: Show the start of the test. Neither flower has moved yet. All dimensions are in centimetres.
Usage: Run make model opening-paper-flowers or make render opening-paper-flowers from the repository root.
Outputs: Add the dish, water, plate and three flowers to the shared studio and print the clearances.
Failure: Raise ValueError when petals are too long, cross each other or do not fit, or when water nears the rim.
Used by: tools/studio.py prepares the preview and the lab opening in Blender.
"""

from math import cos, isclose, pi, radians, sin, sqrt, tan

import bpy
from basin import molded_basin, shallow_fill
from liquids import liquid
from playroom import kitchen_table
from studio import dimensions, material

STEPS = 24


def _height(along: float, across: float, petal: float, angle: float) -> float:
    """Lift a petal from its fold and let its two sides sag towards the sheet."""
    return along * tan(radians(angle)) * sqrt(max(0, 1 - (across / petal) ** 2)) + 0.03


def _petal(petal: float, angle: float) -> list[tuple[float, float, float]]:
    """Return the points of one petal as distance from the fold, position along the fold and height."""
    points = []
    for i in range(STEPS + 1):
        for j in range(STEPS + 1):
            across = petal * sin(pi / 2 * (2 * j / STEPS - 1))
            along = i / STEPS * sqrt(max(0, petal**2 - across**2)) * cos(radians(angle))
            points.append((along, across, _height(along, across, petal, angle)))
    return points


def _sheet(name: str, points: list, columns: int, finish: bpy.types.Material) -> bpy.types.Object:
    """Skin a grid of points as one thin sheet of paper."""
    rows = len(points) // columns
    faces = [
        (i * columns + j, i * columns + j + 1, (i + 1) * columns + j + 1, (i + 1) * columns + j)
        for i in range(rows - 1)
        for j in range(columns - 1)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    sheet = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sheet)
    sheet.modifiers.new("Paper thickness", "SOLIDIFY").thickness = 0.02
    return sheet


def _flower(x: float, y: float, z: float, d: dict, finish: bpy.types.Material) -> None:
    """Fold four half-circle petals over a square centre, the side pair first."""
    half, petal = d["centre"] / 2, d["petal"]
    _sheet("Paper centre", [(x + a * half, y + b * half, z + 0.01) for a in (-1, 1) for b in (-1, 1)], 2, finish)
    for turn in range(4):
        angle = d["lower_angle"] if turn % 2 == 0 else d["upper_angle"]
        c, s = round(cos(turn * pi / 2)), round(sin(turn * pi / 2))
        points = [(x + c * (u - half) - s * v, y + s * (u - half) + c * v, z + h) for u, v, h in _petal(petal, angle)]
        _sheet(f"Folded petal {turn + 1}", points, STEPS + 1, finish)


def _flat(x: float, y: float, d: dict, finish: bpy.types.Material) -> None:
    """Lay one flat flower on the table to show its outline."""
    half = d["centre"] / 2
    outline = []
    for turn in range(4):
        start = pi * (turn - 1) / 2
        cx, cy = x + half * cos(turn * pi / 2), y + half * sin(turn * pi / 2)
        outline += [
            (cx + d["petal"] * cos(start + pi * i / STEPS), cy + d["petal"] * sin(start + pi * i / STEPS), 0.05)
            for i in range(STEPS)
        ]
    mesh = bpy.data.meshes.new("Flat flower")
    mesh.from_pydata(outline, [], [tuple(range(len(outline)))])
    mesh.update()
    mesh.materials.append(finish)
    flower = bpy.data.objects.new("Flat flower", mesh)
    bpy.context.collection.objects.link(flower)
    flower.modifiers.new("Paper thickness", "SOLIDIFY").thickness = 0.02


def _plate(x: float, y: float, radius: float, finish: bpy.types.Material) -> float:
    """Revolve a shallow plate and return the height of its flat floor."""
    floor, n = 0.5, 96
    profile = [
        (0, 0),
        (0.6 * radius, 0),
        (radius, 1.5),
        (radius, 1.7),
        (0.94 * radius, 1.75),
        (0.72 * radius, floor),
        (0, floor),
    ]
    points = [(x + r * cos(2 * pi * j / n), y + r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new("Plate profile")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    bpy.context.collection.objects.link(bpy.data.objects.new("Dry plate", mesh))
    return floor


def _check(d: dict) -> float:
    """Check cover, petal order and clearances, then return the span of a flat flower."""
    half, petal = d["centre"] / 2, d["petal"]
    if not isclose(petal, half):
        raise ValueError("Half circles must reach the middle of the square and no farther")
    for u, v, height in _petal(petal, d["lower_angle"]):
        # The same point seen from the fold of the neighbouring petal.
        along, across = half - abs(v), half - u
        reach = sqrt(max(0, petal**2 - across**2)) * cos(radians(d["upper_angle"]))
        if 0.05 < along <= reach and _height(along, across, petal, d["upper_angle"]) < height:
            raise ValueError("The upper petals must lie above the lower pair")
    span = d["centre"] + 2 * petal
    if 2 * span + 2 > d["tray_length"] or span + 2 > d["tray_width"]:
        raise ValueError("Two flat flowers must fit side by side on the water with 2 cm to spare")
    if d["tray_height"] - d["water_depth"] < 1.5:
        raise ValueError("Keep at least 1.5 cm between the water and the rim")
    if d["centre"] * sqrt(2) > 1.44 * d["plate_diameter"] / 2:
        raise ValueError("The folded flower must rest on the flat floor of the plate")
    if d["plate_back"] + d["flat_front"] < (d["plate_diameter"] + span) / 2:
        raise ValueError("The flat flower must lie clear of the plate")
    return span


def assemble() -> None:
    """Set the dish and the plate side by side with one folded flower on each and a flat flower in front."""
    d = dimensions()
    span = _check(d)
    length, wall, radius = d["tray_length"], d["tray_wall"], d["plate_diameter"] / 2
    outer = length + 4 * wall
    total = outer + d["gap"] + 2 * radius
    tray_x, plate_x = (outer - total) / 2, total / 2 - radius
    teal = material("Teal plastic dish", (0.10, 0.52, 0.48), (6, 6, 6), 0.002, 0.35)
    water = material("Water", (0.42, 0.78, 0.93), (10, 10, 10), 0, 0.07)
    white = material("White glazed plate", (0.90, 0.92, 0.93), (6, 6, 6), 0.001, 0.25)
    pink = material("Pink paper", (0.93, 0.42, 0.56), (12, 12, 12), 0.002, 0.8)
    dish = molded_basin(length, d["tray_width"], wall, wall, d["tray_height"], d["corner"], teal)
    fill = shallow_fill(length, d["tray_width"], wall, d["water_depth"], d["corner"], water)
    dish.location.x = fill.location.x = tray_x
    # Partly opaque water stays blue against the teal dish.
    liquid(water, (0.42, 0.72, 0.95), transmission=0.35)
    floor = _plate(plate_x, d["plate_back"], radius, white)
    _flower(tray_x, 0, wall + d["water_depth"], d, pink)
    _flower(plate_x, d["plate_back"], floor, d, pink)
    _flat(plate_x, -d["flat_front"], d, pink)
    kitchen_table(total + 8, 42, material("Cream mat", (0.93, 0.86, 0.72), (12, 12, 12), 0.004))
    print(
        f"Flower {d['centre']:g} cm folded, {span:g} cm flat; "
        f"two flat flowers leave {length - 2 * span:g} cm along the dish; "
        f"rim {d['tray_height'] - d['water_depth']:g} cm above the water"
    )
