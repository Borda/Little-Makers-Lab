"""Build the Mars sightline card and check its five observation positions.

Purpose: Model the sheet, orbit marks, coloured dots, pencils and ruler for the lab opening.
Scope: Use centimetres from dimensions.yaml. The hours describe the five printed clock pairs.
Usage: Run make model retrograde-mars from the repository root to verify fit.
Outputs: Save a Blender scene with the third observation on an A4 sheet. Report the visible ranges of the sightlines.
Failure: Raise if a mesh is the wrong size, rays run out of paper or the crossing directions do not include a reversal.
Used by: The opening artwork and geometry check for the retrograde-mars lab.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _station(hour: int, radius: float, z: float) -> Vector:
    """Place a clock mark with 12 at the top and hours increasing to the right."""
    angle = hour * pi / 6
    return Vector((radius * sin(angle), radius * cos(angle), z))


def _disk(name: str, center: Vector, radius: float, thickness: float, finish: bpy.types.Material) -> None:
    """Place a round paper or pencil mark on the sheet."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=thickness, location=center)
    bpy.context.object.name = name
    bpy.context.object.data.materials.append(finish)


def _pencil(name: str, tip: tuple, size: tuple, finish: bpy.types.Material, wood: bpy.types.Material) -> None:
    """Lay a sharpened coloured pencil on the table with its tip towards the child."""
    length, radius = size
    turn = (pi / 2, 0, 0)
    x, y = tip
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=radius, depth=length - 1.5, location=(x, y + (length + 1.5) / 2, radius), rotation=turn
    )
    bpy.context.object.name = f"{name} pencil"
    bpy.context.object.data.materials.append(finish)
    for part, start, end, wide, thin, look in (
        ("wood", 0.5, 1.5, radius, radius / 3, wood),
        ("lead", 0, 0.5, radius / 3, 0.03, finish),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=24,
            radius1=thin,
            radius2=wide,
            depth=end - start,
            location=(x, y + (start + end) / 2, radius),
            rotation=(-pi / 2, 0, 0),
        )
        bpy.context.object.name = f"{name} pencil {part}"
        bpy.context.object.data.materials.append(look)


def _crossing(earth: Vector, mars: Vector, sky: float) -> Vector:
    """Extend the line from Earth through Mars to the star line."""
    direction = mars - earth
    scale = (sky - earth.y) / direction.y
    if scale <= 1:
        raise ValueError("The star line must lie beyond Mars")
    return earth + direction * scale


def assemble() -> None:
    """Place the coloured dots and measure the paper, rings and swept sightlines."""
    d = dimensions()
    _, _, z = d["paper"]
    paper_y = d["paper_midpoint"]
    earth_r, mars_r = d["orbit_radii"]
    marker_r = d["marker_radius"]
    sky = d["sky_line"]
    paper = material("Warm paper", (0.91, 0.87, 0.78), (15, 15, 15), 0.009)
    table = material("Light oak tabletop", (0.52, 0.37, 0.23), (8, 8, 8), 0.016)
    ink = material("Graphite", (0.16, 0.19, 0.24), (8, 8, 8), 0.004)
    earth = material("Blue paper", (0.03, 0.33, 0.59), (15, 15, 15), 0.009)
    mars = material("Red paper", (0.70, 0.12, 0.05), (15, 15, 15), 0.009)
    gold = material("Golden pencil", (0.87, 0.49, 0.04), (12, 12, 12), 0.009)
    box("Table", (0, 0, -0.5), (100, 100, 1), table, 0.12)
    sheet = box("A4 paper", (0, paper_y, z / 2), tuple(d["paper"]), paper, 0)
    if not (mars_r + marker_r < sheet.dimensions.y / 2 - paper_y and sky < paper_y + sheet.dimensions.y / 2):
        raise ValueError("Both outer marker and star line must fit on the paper")
    for radius, finish in ((earth_r, earth), (mars_r, mars)):
        bpy.ops.mesh.primitive_torus_add(major_radius=radius - 0.05, minor_radius=0.05, location=(0, 0, z))
        ring = bpy.context.object
        ring.name = f"Orbit of radius {radius:g} cm"
        ring.data.materials.append(finish)
        if not isclose(ring.dimensions.x, 2 * radius, abs_tol=0.001):
            raise ValueError("Orbit ring does not match the drawing radius")
        for hour in range(12):
            _disk("Clock mark", _station(hour, radius, z + 0.045), 0.17, 0.02, finish)
    _disk("Sun", Vector((0, 0, z + 0.012)), 0.42, 0.02, gold)
    box("Star line", (0, sky, z), (2 * d["sky_line_half"], 0.11, 0.021), ink, 0)
    for x in (-7.7, -4.7, 4.7, 7.7):
        for angle in (0, pi / 3, 2 * pi / 3):
            mark = box("Star mark", (x, sky, z + 0.018), (0.9, 0.09, 0.02), gold, 0)
            mark.rotation_euler.z = angle

    ruler_length, _, ruler_z = d["ruler"]
    crossings = []
    for earth_hour, mars_hour in zip(d["earth_hours"], d["mars_hours"], strict=True):
        observer = _station(earth_hour, earth_r, z + 0.06)
        target = _station(mars_hour, mars_r, z + 0.06)
        cross = _crossing(observer, target, sky)
        if abs(cross.x) >= d["sky_line_half"]:
            raise ValueError("Sightline through Mars misses the star line on the paper")
        if (cross - observer).length > ruler_length:
            raise ValueError("Ruler cannot reach the star line")
        crossings.append(cross.x)
        if earth_hour == mars_hour:
            _disk("Earth dot", observer, marker_r, 0.05, earth)
            _disk("Mars dot", target, marker_r, 0.05, mars)
            box("Sightline", (0, (observer.y + sky) / 2, z), (0.11, sky - observer.y, 0.025), ink, 0)
    first, before, _, after, last = crossings
    if not first < before or not after < last or not after < before:
        raise ValueError("The chosen stations must show forward, backward and forward shifts")
    steady = [_crossing(_station(h, earth_r, z), _station(h, mars_r, z), sky).x for h in d["same_speed_hours"]]
    if not steady[0] < steady[1] < steady[2] or max(map(abs, steady)) >= d["sky_line_half"]:
        raise ValueError("Planets at the same speed must keep one direction on the star line")
    ruler = material("Blue plastic ruler", (0.10, 0.36, 0.62), (26, 6, 12), 0.013)
    _, ruler_width, _ = d["ruler"]
    box("Ruler", (14, 5, ruler_z / 2), (ruler_width, ruler_length, ruler_z), ruler, 0.06)
    for tick in range(-9, 10):
        box("Ruler graduation", (14.65, 5 + tick, ruler_z), (0.42, 0.03, 0.006), ink, 0)
    wood = material("Pencil wood", (0.72, 0.50, 0.28), (15, 15, 15), 0.006)
    _pencil(
        "Blue",
        (-15.5, 1),
        tuple(d["pencil"]),
        material("Blue pencil lacquer", (0.03, 0.28, 0.60), (9, 9, 9), 0.003),
        wood,
    )
    _pencil(
        "Red",
        (-13.3, 0),
        tuple(d["pencil"]),
        material("Red pencil lacquer", (0.70, 0.10, 0.05), (9, 9, 9), 0.003),
        wood,
    )
    print(
        f"Checked orbit radii {earth_r:g} and {mars_r:g} cm; star-line crossings: {[round(x, 2) for x in crossings]} cm; "
        f"at the same speed: {[round(x, 2) for x in steady]} cm"
    )
    light((-16, -12, 26), (0, 0, 0), 6200, 22)
    light((16, 10, 18), (0, 0, 0), 2600, 14)
