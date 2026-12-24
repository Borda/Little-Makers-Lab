"""Build the small ribbed ramp and check fit for its interchangeable soles.

Purpose: Give the sole pattern experiment a dimensioned scene comparing a plain pad and a pad with crosswise lugs.
Scope: Dimensions are nominal centimetres. The scene shows the start, with the ramp flat on the floor. Fit is checked
    with the lugged pad on the ribs and at the height limit. The scene does not predict slip height.
Usage: Run make model boot-grip or make render boot-grip from the repository root.
Outputs: Add the ramp, corrugations, one loaded pad, the spare pad, ruler and cloth to the studio.
Failure: Incorrect ramp height, misplaced lugs or interference with the ramp stops generation.
Used by: The illustrated standalone lab and the publication artwork pipeline.
"""

from math import asin, cos, isclose, pi, tan, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _ribs(d, finish):
    """Sample a corrugated sheet with ribs running across the ramp."""
    steps = 20 * round(d["length"] / d["rib_pitch"])
    vertices = []
    for i in range(steps + 1):
        y = i * d["length"] / steps
        z = d["board"] + d["rib_rise"] * (1 + cos(y * tau / d["rib_pitch"])) / 2
        vertices.extend((x, y, z) for x in (-d["width"] / 2, d["width"] / 2))
    mesh = bpy.data.meshes.new("Exposed cardboard fluting")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, 2 * steps, 2)])
    mesh.update()
    mesh.materials.append(finish)
    surface = bpy.data.objects.new("Crosswise ramp ridges", mesh)
    bpy.context.collection.objects.link(surface)
    for face in mesh.polygons:
        face.use_smooth = True
    sheet = surface.modifiers.new("Fluting paper", "SOLIDIFY")
    sheet.thickness = 0.035
    return surface


def _pad(name, center, d, finish):
    """Make one of the identical base pads to which the sole detail attaches."""
    return box(name, center, (d["pad_width"], d["pad_length"], d["pad_thickness"]), finish, 0.04)


def assemble() -> None:
    """Check ridge contact and lift height, then lay the ramp out ready for the first run."""
    d = dimensions()
    table = material("Dusty blue floor", (0.25, 0.38, 0.50), (8, 8, 8), 0.01)
    board = material("Kraft backing board", (0.49, 0.25, 0.097), (20, 4, 17), 0.014)
    flute = material("Honey cardboard fluting", (0.77, 0.45, 0.19), (12, 21, 21), 0.016)
    sole = material("Dark kraft test pad", (0.35, 0.20, 0.096), (16, 9, 20), 0.016)
    block = material("Turquoise foam block", (0.016, 0.40, 0.42), (20, 20, 20), 0.02)
    towel = material("Cotton stop cloth", (0.81, 0.44, 0.33), (28, 28, 28), 0.035)
    scale = material("Beech ruler", (0.90, 0.67, 0.32), (3, 21, 21), 0.012)
    ink = material("Ruler marks", (0.09, 0.073, 0.06), (10, 10, 10), 0.004)
    strip = material("Dry spaghetti", (0.90, 0.72, 0.36), (8, 8, 8), 0.004)
    tape = material("Yellow paper tape", (0.90, 0.62, 0.12), (14, 14, 14), 0.004)

    length, width, bed = d["length"], d["width"], d["board"]
    rise, pad, start = d["rib_rise"], d["pad_thickness"], d["start"]
    wood_height = d["block_height"]
    ramp = box("Stiff cardboard ramp", (0, length / 2, bed / 2), (width, length, bed), board, 0.045)
    ribs = _ribs(d, flute)
    patterned = _pad("Lugged pad", (0, start, bed + rise + pad / 2), d, sole)
    finish = box("Foam weight", (0, start, bed + rise + pad + wood_height / 2), (3.4, 5, wood_height), block, 0.20)
    lugs = [
        box(
            "Across-sole lug",
            (0, start + step * d["lug_spacing"], bed + rise - d["lug_height"] / 2),
            (d["pad_width"], d["lug_width"], d["lug_height"]),
            strip,
            0.06,
        )
        for step in (-1, 0, 1)
    ]
    spare = _pad("Smooth pad", (18.5, 14, pad / 2), d, sole)
    bpy.context.view_layer.update()
    # Find the assembled ridge crests on the mesh and check each lug over its local groove.
    ridge_top = max(v.co.z for v in ribs.data.vertices)
    plain_base = min((spare.matrix_world @ v.co).z for v in spare.data.vertices)
    lugged_base = min((patterned.matrix_world @ v.co).z for v in patterned.data.vertices)
    if not (isclose(plain_base, 0, abs_tol=0.001) and isclose(lugged_base, ridge_top, abs_tol=0.001)):
        raise ValueError("Both test pads must sit squarely on their supporting surfaces")
    gaps = []
    for lug in lugs:
        points = [lug.matrix_world @ v.co for v in lug.data.vertices]
        lug_floor = min(p.z for p in points)
        near, far = min(p.y for p in points), max(p.y for p in points)
        # Interpolate or conservatively include the next sample at each edge.
        ribs_below = [v.co.z for v in ribs.data.vertices if near - 0.05 <= v.co.y <= far + 0.05]
        clearance = lug_floor - max(ribs_below)
        if clearance <= 0 or not isclose(max(p.z for p in points), lugged_base, abs_tol=0.001):
            raise ValueError("Each lug must meet the sole without intersecting the ramp ribs")
        gaps.append(clearance)

    # Lift a copy of the raised lower corner, so the scene itself stays flat.
    angle = asin(d["max_lift"] / length)
    top = (Matrix.Rotation(angle, 4, "X") @ Vector((0, length, 0))).z
    if not isclose(top, d["max_lift"], abs_tol=0.001):
        raise ValueError("The underside of the raised edge must align with the target ruler height")
    # The loaded pad must slide before it could tip over its lower edge.
    if (d["pad_length"] / 2) / (pad + wood_height / 2) <= tan(angle):
        raise ValueError("The block would topple at the height limit")
    print(f"Ramp fit: {length:g} x {width:g} cm; lift {top:g} cm; lug clearance {min(gaps):.3f} cm")

    # Lay the ramp flat, put the smooth pad under the block and turn the lugged pad strips up beside the ramp.
    shift = Matrix.Translation(Vector((0, -length / 2, 0)))
    spare.location = (0, start, bed + rise + pad / 2)
    bpy.context.view_layer.update()
    for obj in [ramp, ribs, finish, spare]:
        obj.matrix_world = shift @ obj.matrix_world
    centre = Vector((0, start, bed + rise + pad / 2))
    turned = Matrix.Translation(Vector((18.5, -1, pad / 2))) @ Matrix.Rotation(pi, 4, "Y") @ Matrix.Translation(-centre)
    for obj in [patterned, *lugs]:
        obj.matrix_world = turned @ obj.matrix_world
    # Every strip lies under tape. The narrow bands beside it leave the raised strip in view.
    for step in (-1, 0, 1):
        for side in (-1, 1):
            y = -1 + step * d["lug_spacing"] + side * 0.35
            box("Tape beside strip", (18.5, y, pad + 0.012), (d["pad_width"] + 0.04, 0.5, 0.024), tape, 0.005)

    box("Tape along the lower edge", (0, -length / 2 - 0.45, 0.02), (width + 0.8, 0.9, 0.04), tape, 0.005)
    box("Tape over the lower edge", (0, -length / 2 + 0.4, bed + rise + 0.03), (width + 0.8, 1.0, 0.04), tape, 0.005)
    box("Tape down the lower edge", (0, -length / 2 - 0.03, 0.35), (width + 0.8, 0.04, 0.72), tape, 0.005)
    line_y = start + d["pad_length"] / 2 + 0.1 - length / 2
    box("Start line", (0, line_y, bed + rise + 0.01), (7, 0.18, 0.03), ink, 0.005)

    # The ruler lies beside the ramp, its marks along the edge that faces the ramp.
    x = 12.5
    box("Ruler", (x, 0, 0.13), (3, length + 0.4, 0.26), scale, 0.07)
    for cm in range(1, 30):
        reach = 1.3 if cm % 5 == 0 else 0.8
        box("Centimetre mark", (x - 1.45 + reach / 2, cm - length / 2, 0.265), (reach, 0.06, 0.02), ink, 0.005)
    box("Folded stop cloth", (0, -length / 2 - 3.8, 0.23), (width + 1, 4.7, 0.46), towel, 0.22)
    box("Floor", (0, 0, -1), (114, 110, 2), table, 0.2)
    light((-20, -16, 30), (0, 0, 5), 17000, 25)
    light((25, 12, 26), (0, 0, 5), 11500, 24)
