"""Build the common-scale planet drawing and check its three diameters.

Purpose: Give the card an editable view of the paper, the marked Jupiter disk and the movable Earth cutout.
Scope: Record centimetres supplied by dimensions.yaml through the shared studio. The drawings model equatorial
    diameters as circles and leave the planets' axial flattening and orbital separation outside the construction.
Usage: Run make model planet-scale from the repository root to verify fit and save the scene.
Outputs: Add the drawing, numbered lines and paper cutout to the shared Blender scene and print the diameter checks.
Failure: Raise an error before publication if the measured disks miss their prescribed size or the drawing cannot
    fit on the paper.
Used by: The planet-scale lab's model and rendered opening.
"""

from math import cos, floor, isclose, radians, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _disk(name: str, diameter: float, thickness: float, center: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Place a round paper layer with extrema on both coordinate axes."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=diameter / 2, depth=thickness, location=center)
    disk = bpy.context.object
    disk.name = name
    disk.data.materials.append(finish)
    return disk


def _band(radius: float, low: float, high: float, height: float, ink: bpy.types.Material) -> None:
    """Fill a horizontal strip clipped to the edge of Jupiter's printed disk."""
    levels = [low + (high - low) * index / 16 for index in range(17)]
    half_widths = [sqrt(radius**2 - level**2) for level in levels]
    vertices = [(-width, y, height) for width, y in zip(half_widths, levels)]
    vertices.extend((width, y, height) for width, y in reversed(list(zip(half_widths, levels))))
    mesh = bpy.data.meshes.new("Clipped colour band")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(len(vertices))))])
    mesh.update()
    band = bpy.data.objects.new("Colour band", mesh)
    bpy.context.collection.objects.link(band)
    band.data.materials.append(ink)


def assemble() -> None:
    """Model the marked drawing and check the same disk against three orientations."""
    d = dimensions()
    paper_x, paper_y, paper_z = d["paper"]
    jupiter, earth = d["jupiter_diameter"], d["earth_diameter"]
    radius, earth_radius = jupiter / 2, earth / 2
    grain = (25, 25, 25)
    table = material("Dusty violet tabletop", (0.18, 0.17, 0.31), (6, 6, 6), 0.014)
    paper = material("Warm white paper", (0.84, 0.82, 0.74), grain, 0.009)
    amber = material("Apricot pencil", (0.86, 0.52, 0.30), grain, 0.008)
    ochre = material("Ochre pencil", (0.56, 0.27, 0.13), grain, 0.008)
    cream = material("Pale pencil", (0.96, 0.68, 0.42), grain, 0.008)
    sea = material("Blue pencil", (0.06, 0.43, 0.66), grain, 0.008)
    land = material("Green pencil", (0.14, 0.48, 0.26), grain, 0.008)
    pencil = material("Graphite", (0.10, 0.08, 0.07), grain, 0.004)
    box("Table", (0, 0, -0.5), (110, 100, 1), table, 0.1)
    sheet = box("A4 paper", (0, 0, paper_z / 2), tuple(d["paper"]), paper, 0)
    planet = _disk("Jupiter drawing", jupiter, 0.005, (0, 0, paper_z + 0.0025), amber)
    for lower, upper, ink in [
        (-0.88, -0.73, cream),
        (-0.58, -0.38, ochre),
        (-0.2, 0.24, cream),
        (0.38, 0.54, ochre),
        (0.62, 0.78, cream),
    ]:
        _band(radius * 0.999, radius * lower, radius * upper, paper_z + 0.008, ink)
    surface = paper_z + 0.014
    width, length = planet.dimensions[:2]
    if not isclose(width, jupiter, abs_tol=0.00001) or not isclose(length, jupiter, abs_tol=0.00001):
        raise ValueError(f"Jupiter disk measures {width:g} by {length:g} cm")
    cut_z = d["earth_cutout"]
    disk_x = -radius + earth_radius
    cutout = _disk("Earth cutout", earth, cut_z, (disk_x, 0, surface + cut_z / 2), sea)
    bpy.ops.mesh.primitive_circle_add(
        vertices=8,
        radius=earth_radius * 0.56,
        fill_type="NGON",
        location=(disk_x - earth_radius * 0.15, 0.05, surface + cut_z + 0.001),
    )
    bpy.context.object.scale = (1, 0.61, 1)
    bpy.context.object.rotation_euler.z = -0.65
    bpy.context.object.data.materials.append(land)
    measured_earth = cutout.dimensions.x
    whole_steps = floor(width / measured_earth)
    remainder = width - whole_steps * measured_earth
    for degrees in d["trial_angles"]:
        angle = radians(degrees)
        dx, dy = radius * cos(angle), radius * sin(angle)
        if abs(dx) >= min(paper_x, sheet.dimensions.x) / 2 or abs(dy) >= min(paper_y, sheet.dimensions.y) / 2:
            raise ValueError(f"Diameter at {degrees:g} degrees extends past the paper")
        guide = box("Diameter guide", (0, 0, surface), (jupiter, 0.037, 0.003), pencil, 0)
        guide.rotation_euler.z = angle
        if not isclose(guide.dimensions.x, jupiter, abs_tol=0.00001) and degrees == 0:
            raise ValueError("Drawn diameter differs from the Jupiter disk")
        print(
            f"Diameter at {degrees:g}°: {width:.2f} cm, {whole_steps} Earths of {measured_earth:.2f} cm, "
            f"{remainder:.2f} cm remaining"
        )
    # Number the lines on the bare paper. Leave the alignment marks out, because they would show the result.
    for number, (x, y) in enumerate([(-radius - 1.4, 0), (7.7, 7.2), (-7.7, 7.2)], 1):
        bpy.ops.object.text_add(location=(x, y, surface))
        label = bpy.context.object
        label.name = f"Line number {number}"
        label.data.body = str(number)
        label.data.size = 2
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.offset = 0.03
        label.data.materials.append(pencil)
    if (
        not isclose(measured_earth, earth, abs_tol=0.00001)
        or whole_steps != 11
        or not isclose(remainder, 0.4, abs_tol=0.00002)
    ):
        raise ValueError("The common scale must leave room for eleven Earth disks and a 0.4 cm remainder")
    light((-20, -14, 28), (0, 0, 0), 8500, 26)
    light((25, 10, 25), (0, 0, 0), 3800, 24)
