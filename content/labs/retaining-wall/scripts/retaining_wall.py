"""Check the tray, foot and braces for a tabletop sand retaining wall.

Purpose: Model how two feet can attach beneath the sand and still let the wall tip away from the backfill.
Scope: Dimensions are in centimetres. The opening illustrates the wall with the shorter foot and a small
    figure to protect. The tray stays empty so the picture does not show the result. The scene checks the part
    geometry, the space for a falling wall and the available tray volume. Sand friction, tape strength, wall
    stiffness and the number of scoops the wall can hold require a physical trial.
Usage: Run make model retaining-wall or make render retaining-wall from the repository root.
Outputs: Create the Blender scene and report side clearance, foot contact area and nominal tray capacity.
Failure: Raise ValueError if the wall can bind in the tray, the braces cannot bear on a foot or the sand cannot fit.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import isclose, pi, sqrt

import bpy
from liquids import clear_wall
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


def _brace_tape(name, y, x, z, size, thickness, finish):
    """Run a strip from the wall over the sloping edge of a brace and under the front edge of the foot."""
    offset, half = 0.03, 0.55
    profile = [
        (x + offset, z + size + 1.3),
        (x + offset, z + size),
        (x + size + offset, z + offset),
        (x + size + offset, z - thickness),
    ]
    vertices = [(px, y + side * half, pz) for px, pz in profile for side in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(profile) - 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)


def _figure(x, floor, height, fur, muzzle, nose):
    """Sit a small round teddy at the far end of the tray, facing the wall."""
    unit = height / 3
    parts = [
        ("Teddy body", (0, 0, 0.8), 0.8, fur),
        ("Teddy head", (0, 0, 2.05), 0.72, fur),
        ("Teddy left ear", (0, -0.55, 2.7), 0.28, fur),
        ("Teddy right ear", (0, 0.55, 2.7), 0.28, fur),
        ("Teddy muzzle", (0.58, 0, 1.9), 0.3, muzzle),
        ("Teddy left eye", (0.62, -0.27, 2.24), 0.09, nose),
        ("Teddy right eye", (0.62, 0.27, 2.24), 0.09, nose),
        ("Teddy nose", (0.86, 0, 1.97), 0.1, nose),
    ]
    for name, (dx, dy, dz), radius, finish in parts:
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=48, ring_count=24, radius=radius * unit, location=(x + dx * unit, dy * unit, floor + dz * unit)
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(finish)
        bpy.ops.object.shade_smooth()


def assemble() -> None:
    """Check all foot variants and show the short foot in an empty tray, ready for the first scoop."""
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
    figure = d["figure"]
    # The widest part of the figure is 0.88 of a third of its height from its centre.
    figure_x = -length / 2 + figure / 3 * 0.88
    clear = (toe - swing_radius) - (figure_x + figure / 3 * 0.88)
    if clear < 0.5:
        raise ValueError("A falling wall should miss the figure")
    print(f"A falling wall stops {clear:.1f} cm from the figure.")
    for foot in d["feet"]:
        if not 0 <= foot < length / 2 - face or (foot and foot < d["brace"]):
            raise ValueError("Leave room behind the wall and fit both triangular braces on the foot")
        footprint = foot * panel_width
        free_volume = (length / 2 - face) * width * rim - footprint * thickness
        if d["dose_ml"] * d["max_doses"] >= free_volume:
            raise ValueError("Keep the full sand allowance below the nominal backfill capacity")
        print(
            f"{foot:g} cm foot: {footprint:.1f} cm² heel area, {side_clearance * 10:.1f} mm side fit, {free_volume:.0f} ml nominal capacity."
        )

    tray = material("Clear plastic tray", (0.75, 0.88, 0.93), (17, 15, 17), 0)
    clear_wall(tray)
    card = material("Kraft cardboard wall", (0.58, 0.31, 0.14), (3, 16, 21), 0.031)
    base = material("Amber side of reclaimed cardboard", (0.81, 0.45, 0.12), (9, 15, 24), 0.016)
    tape = material("Masking tape", (0.9, 0.76, 0.47), (15, 15, 15), 0.006)
    grain = material("Clean play sand", (0.74, 0.57, 0.34), (32, 32, 32), 0.034, 0.9)
    cup = material("Red plastic scoop", (0.72, 0.13, 0.08), (13, 13, 13), 0.007)
    table = material("Deep blue tabletop", (0.09, 0.24, 0.33), (9, 9, 9), 0.011)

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
    for side in (-1, 1):
        rim_y = side * (width / 2 + rim_wall)
        box("Tape mark on rim", (0, rim_y + side * 0.02, rim_wall + rim - 0.7), (1.2, 0.04, 1.4), tape, 0.01)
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
        y = side * (panel_width / 2 - 0.6)
        brace = _brace("Corner brace", y, face, rim_wall + thickness, d["brace"], thickness, card)
        if not isclose(
            min(v.co.z for v in brace.data.vertices), heel.location.z + heel.dimensions.z / 2, abs_tol=0.00001
        ):
            raise ValueError("A brace must sit on the foot")
        _brace_tape("Tape over brace", y, face, rim_wall + thickness, d["brace"], thickness, tape)
        seam = side * 3.6
        box("Tape on foot", (face + 0.75, seam, rim_wall + thickness + 0.02), (1.5, 2.6, 0.04), tape, 0.015)
        box("Tape on wall", (face + 0.02, seam, rim_wall + thickness + 0.65), (0.04, 2.6, 1.3), tape, 0.015)
    fur = material("Brown felt teddy", (0.42, 0.2, 0.08), (30, 30, 30), 0.02)
    muzzle = material("Cream felt muzzle", (0.85, 0.7, 0.5), (30, 30, 30), 0.02)
    nose = material("Black felt nose", (0.02, 0.02, 0.025), (30, 30, 30), 0)
    _figure(figure_x, rim_wall, figure, fur, muzzle, nose)

    # Model a 50 ml dose to the top of the scoop, measured inside the plastic wall.
    radius, cup_floor, cup_wall = 2.3, 0.18, 0.16
    inner_depth = d["dose_ml"] / (pi * radius**2)
    # The scoop stands clear of the end of the tray, so that the picture can close in on the wall.
    beside, front = length / 2 + rim_wall + 4, -4.5
    box("Scoop handle", (beside, front + 4.9, 0.22), (1.25, 6.4, 0.33), cup, 0.15)
    for name, part_radius, depth, z, fill in [
        ("Scoop base", radius + cup_wall, cup_floor, cup_floor / 2, "NGON"),
        ("Scoop rim", radius + cup_wall, inner_depth, cup_floor + inner_depth / 2, "NOTHING"),
    ]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=part_radius, depth=depth, location=(beside, front, z), end_fill_type=fill
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(cup)
        if fill == "NOTHING":
            shell = obj.modifiers.new("Scoop wall", "SOLIDIFY")
            shell.thickness = cup_wall
            shell.offset = -1
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64,
        radius=radius - 0.02,
        depth=inner_depth - 0.05,
        location=(beside, front, cup_floor + inner_depth / 2),
    )
    bpy.context.object.name = "Level scoop of sand"
    bpy.context.object.data.materials.append(grain)
    box("Worktop", (0, 0, -0.5), (145, 130, 1), table, 0)
    light((-20, -27, 38), (0, 0, 4), 8200, 26)
    light((19, 9, 26), (0, 0, 4), 4200, 25)
