"""Check the tray, foot and braces for a tabletop sand retaining wall.

Purpose: Model how two feet can attach beneath the sand and still let the wall tip away from the backfill.
Scope: Dimensions are in centimetres. The opening illustrates the wall with the shorter heel and a small
    heap of sand behind it. The scene checks the part geometry and available tray volume. Sand friction,
    tape strength, wall stiffness and the number of scoops the wall can hold require a physical trial.
Usage: Run make model retaining-wall or make render retaining-wall from the repository root.
Outputs: Create the Blender scene and report side clearance, foot contact area and nominal tray capacity.
Failure: Raise ValueError if the wall can bind in the tray, the braces cannot bear on a foot or the sand cannot fit.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import isclose, pi, sqrt

import bpy
from studio import box, dimensions, light, material


def _brace(name, y, x, z, size, thickness, finish):
    """Make a stiff triangular corner brace that seats against both the wall and the foot."""
    cross_section = [(x, z), (x + size, z), (x, z + size)]
    vertices = [(px, y + offset, pz) for offset in (-thickness / 2, thickness / 2) for px, pz in cross_section]
    faces = [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _backfill(start, floor, foot_end, thickness, finish):
    """Show a loose heap over the heel, with the brace and heel ends exposed for identification."""
    # Lower the mound toward its outer edges to keep the back of the heel visible.
    profiles = [(start, 3.55, 6.4), (2, 3.12, 6.15), (4.4, 2.34, 5.45), (6.6, 1.24, 4.7), (8.65, 0.05, 2.2)]
    vertices = []
    for x, height, half_width in profiles:
        for index in range(13):
            t = (index - 6) / 6
            level = floor + (thickness if x <= foot_end else 0)
            vertices.append((x, t * half_width, level + height * (1 - 0.98 * abs(t) ** 2.8)))
    faces = [
        (row * 13 + i, row * 13 + i + 1, (row + 1) * 13 + i + 1, (row + 1) * 13 + i)
        for row in range(len(profiles) - 1)
        for i in range(12)
    ]
    mesh = bpy.data.meshes.new("Loose sand surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("Sand over the foot", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Check all heel variants and show the short foot supporting the backfill."""
    d = dimensions()
    length, width, rim = d["tray"]
    panel_width, panel_height, thickness = d["wall"]
    rim_wall = d["tray_wall"]
    side_clearance = (width - panel_width) / 2
    toe = -thickness / 2
    face = thickness / 2
    # The outer corner is the farthest point from the toe as the wall swings forward.
    swing_radius = sqrt(panel_height**2 + thickness**2)
    if not 0 < side_clearance <= 0.2 or swing_radius >= toe + length / 2:
        raise ValueError("The wall should fit across the tray without binding and have room to lean forward")
    for foot in d["feet"]:
        if not 0 <= foot < length / 2 - face or (foot and foot <= d["brace"]):
            raise ValueError("Leave room behind the wall and fit both triangular braces on the foot")
        footprint = foot * panel_width
        free_volume = (length / 2 - face) * width * rim - footprint * thickness
        if d["dose_ml"] * d["max_doses"] >= free_volume:
            raise ValueError("Keep the full sand allowance below the nominal backfill capacity")
        print(
            f"{foot:g} cm foot: {footprint:.1f} cm² heel area, {side_clearance * 10:.1f} mm side fit, {free_volume:.0f} ml nominal capacity."
        )

    tray = material("Teal plastic tray", (0.04, 0.28, 0.33), (17, 15, 17), 0.009)
    card = material("Kraft cardboard wall", (0.58, 0.31, 0.14), (3, 16, 21), 0.031)
    base = material("Amber side of reclaimed cardboard", (0.81, 0.45, 0.12), (9, 15, 24), 0.016)
    tape = material("Masking tape", (0.9, 0.76, 0.47), (15, 15, 15), 0.006)
    grain = material("Clean play sand", (0.74, 0.57, 0.34), (32, 32, 32), 0.034, 0.9)
    cup = material("Blue measuring scoop", (0.09, 0.34, 0.51), (13, 13, 13), 0.007)
    table = material("Warm grey worktop", (0.61, 0.59, 0.54), (9, 9, 9), 0.011)

    box("Tray floor", (0, 0, rim_wall / 2), (length + 2 * rim_wall, width + 2 * rim_wall, rim_wall), tray, 0.08)
    for side in (-1, 1):
        box(
            "Tray long side",
            (0, side * (width + rim_wall) / 2, rim_wall + rim / 2),
            (length + rim_wall, rim_wall, rim),
            tray,
            0.07,
        )
        box(
            "Tray end",
            (side * (length + rim_wall) / 2, 0, rim_wall + rim / 2),
            (rim_wall, width + rim_wall, rim),
            tray,
            0.07,
        )
    wall = box(
        "Cardboard wall", (0, 0, rim_wall + panel_height / 2), (thickness, panel_width, panel_height), card, 0.035
    )
    foot = d["feet"][1]
    heel = box(
        "Foot under the sand",
        (face + foot / 2, 0, rim_wall + thickness / 2),
        (foot, panel_width, thickness),
        base,
        0.025,
    )
    if not isclose(wall.location.x + wall.dimensions.x / 2, heel.location.x - heel.dimensions.x / 2, abs_tol=0.00001):
        raise ValueError("The foot should meet the sand-facing side of the wall")
    for side in (-1, 1):
        y = side * (panel_width / 2 - 1.05)
        brace = _brace("Corner brace", y, face, rim_wall + thickness, d["brace"], thickness, card)
        if not isclose(
            min(v.co.z for v in brace.data.vertices), heel.location.z + heel.dimensions.z / 2, abs_tol=0.00001
        ):
            raise ValueError("A brace must sit on the foot")
        box("Tape at foot seam", (face + 0.55, y, rim_wall + thickness + 0.025), (1.1, 1.2, 0.05), tape, 0.015)
    _backfill(face, rim_wall, face + foot, thickness, grain)

    # Model a 50 ml dose to the top of the scoop, measured inside the plastic wall.
    radius, cup_floor, cup_wall = 2.3, 0.18, 0.16
    inner_depth = d["dose_ml"] / (pi * radius**2)
    box("Scoop handle", (5.8, -12.9, 0.22), (6.4, 1.25, 0.33), cup, 0.15)
    for name, part_radius, depth, z, fill in [
        ("Scoop base", radius + cup_wall, cup_floor, cup_floor / 2, "NGON"),
        ("Scoop rim", radius + cup_wall, inner_depth, cup_floor + inner_depth / 2, "NOTHING"),
    ]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=part_radius, depth=depth, location=(10.7, -12.9, z), end_fill_type=fill
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(cup)
        if fill == "NOTHING":
            shell = obj.modifiers.new("Scoop wall", "SOLIDIFY")
            shell.thickness = cup_wall
            shell.offset = -1
    box("Worktop", (0, 0, -0.5), (145, 130, 1), table, 0)
    light((-20, -27, 38), (0, 0, 4), 8200, 26)
    light((19, 9, 26), (0, 0, 4), 4200, 25)
