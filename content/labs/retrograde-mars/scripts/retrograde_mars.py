"""Build the Mars sightline card and check its five observation positions.

Purpose: Model the sheet, orbit marks, trackers and ruler for the lab opening.
Scope: Use centimetres from dimensions.yaml. The cardboard-scale positions describe the five printed clock pairs.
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


def assemble() -> None:
    """Place the trackers and measure the paper, rings and swept sightlines."""
    d = dimensions()
    width, length, z = d["paper"]
    paper_y = d["paper_midpoint"]
    earth_r, mars_r = d["orbit_radii"]
    marker_r = d["marker_radius"]
    sky = d["sky_line"]
    paper = material("Warm paper", (0.91, 0.87, 0.78), (15, 15, 15), 0.009)
    table = material("Night blue tabletop", (0.05, 0.13, 0.22), (8, 8, 8), 0.016)
    ink = material("Graphite", (0.16, 0.19, 0.24), (8, 8, 8), 0.004)
    earth = material("Blue paper", (0.03, 0.33, 0.59), (15, 15, 15), 0.009)
    mars = material("Red paper", (0.70, 0.12, 0.05), (15, 15, 15), 0.009)
    gold = material("Golden pencil", (0.87, 0.49, 0.04), (12, 12, 12), 0.009)
    box("Table", (0, 0, -0.5), (100, 100, 1), table, 0.12)
    sheet = box("A4 paper", (0, paper_y, z / 2), (width, length, z), paper, 0)
    if not (mars_r + marker_r < sheet.dimensions.y / 2 - paper_y and sky < paper_y + sheet.dimensions.y / 2):
        raise ValueError("Both outer marker and star line must fit on the paper")
    for radius in (earth_r, mars_r):
        bpy.ops.mesh.primitive_torus_add(major_radius=radius - 0.02, minor_radius=0.02, location=(0, 0, z))
        ring = bpy.context.object
        ring.name = f"Orbit of radius {radius:g} cm"
        ring.data.materials.append(ink)
        if not isclose(ring.dimensions.x, 2 * radius, abs_tol=0.001):
            raise ValueError("Orbit ring does not match the drawing radius")
        for hour in range(12):
            _disk("Clock mark", _station(hour, radius, z + 0.012), 0.085, 0.02, ink)
    _disk("Sun", Vector((0, 0, z + 0.012)), 0.42, 0.02, gold)
    box("Star line", (0, sky, z), (width - 1, 0.055, 0.021), ink, 0)
    for x in range(-12, 13, 3):
        for angle in (0, pi / 3, 2 * pi / 3):
            mark = box("Star mark", (x, sky, z + 0.018), (0.42, 0.047, 0.02), gold, 0)
            mark.rotation_euler.z = angle

    ruler_length, _, ruler_z = d["ruler"]
    crossings = []
    for earth_hour, mars_hour in zip(d["earth_hours"], d["mars_hours"], strict=True):
        observer = _station(earth_hour, earth_r, z + 0.035)
        target = _station(mars_hour, mars_r, z + 0.035)
        direction = target - observer
        scale = (sky - observer.y) / direction.y
        cross = observer + direction * scale
        if scale <= 1 or abs(cross.x) >= sheet.dimensions.x / 2 - 0.5:
            raise ValueError("Sightline through Mars misses the star line on the paper")
        if (cross - observer).length > ruler_length:
            raise ValueError("Ruler cannot reach the star line")
        crossings.append(cross.x)
        if earth_hour == mars_hour:
            _disk("Earth token", observer, marker_r, 0.065, earth)
            _disk("Mars token", target, marker_r, 0.065, mars)
            box("Sightline", (0, (observer.y + sky) / 2, z), (0.055, sky - observer.y, 0.025), ink, 0)
    first, before, _, after, last = crossings
    if not first < before or not after < last or not after < before:
        raise ValueError("The chosen stations must show forward, backward and forward shifts")
    ruler = material("Beech ruler", (0.58, 0.33, 0.14), (26, 6, 12), 0.013)
    box("Ruler", (0, -7.6, ruler_z / 2), tuple(d["ruler"]), ruler, 0.06)
    for tick in range(-9, 10):
        box("Ruler graduation", (tick, -6.98, ruler_z), (0.03, 0.42, 0.006), ink, 0)
    print(
        f"Checked orbit radii {earth_r:g} and {mars_r:g} cm; star-line crossings: {[round(x, 2) for x in crossings]} cm"
    )
    light((-16, -12, 26), (0, 0, 0), 6200, 22)
    light((16, 10, 18), (0, 0, 0), 2600, 14)
