"""Build the ribbed ramp in its lid tray and check fit for the boot and its interchangeable soles.

Purpose: Give the sole pattern experiment a dimensioned scene with a boot, two equal soles and a standing height scale.
Scope: Dimensions are nominal centimetres. The scene shows the start, with the ramp flat in the lid. Fit is checked with
    the strips on the ribs, along the whole lift and at the height limit. The scene does not predict slip height.
Usage: Run make model boot-grip or make render boot-grip from the repository root.
Outputs: Add the lid, ramp, corrugations, scale, boot on the smooth sole, spare sole and cloth to the studio.
Failure: A ramp that leaves the scale, misplaced strips, a boot that would topple or interference stops generation.
Used by: The illustrated standalone lab and the publication artwork pipeline.
"""

from itertools import pairwise
from math import asin, cos, isclose, sin, tan, tau

import bpy
from mathutils import Matrix
from studio import box, dimensions, light, material

# Grams per square centimetre of thin card and per cubic centimetre of a light foam or wooden block.
CARD_WEIGHT, BLOCK_WEIGHTS = 0.035, (0.03, 0.6)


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


def _plate(name, outline, way, finish):
    """Extrude a closed outline of 3D points along one vector."""
    count = len(outline)
    points = [*outline, *(tuple(a + b for a, b in zip(p, way, strict=True)) for p in outline)]
    walls = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1)), *walls])
    mesh.update()
    mesh.materials.append(finish)
    plate = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(plate)
    return plate


def _half(d, y):
    """Interpolate the half width of the sole at a distance from its middle."""
    rows = d["sole_half"]
    (a, p), (b, q) = next((m, n) for m, n in pairwise(rows) if m[0] <= y <= n[0])
    return p + (q - p) * (y - a) / (b - a)


def _sole(d, low, finish, name):
    """Lay one card sole with its middle over the origin."""
    right = [(w, y, low) for y, w in d["sole_half"]]
    return _plate(
        name, [*right, *((-x, y, z) for x, y, z in reversed(right[1:-1]))], (0, 0, d["pad_thickness"]), finish
    )


def _check_balance(d, angle):
    """Compare the height of the centre of mass with the support under the boot in both test directions."""
    side = d["boot_side"]
    pairs = list(zip(side, [*side[1:], side[0]], strict=True))
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in pairs) / 2
    height = sum((a[1] + b[1]) * (a[0] * b[1] - b[0] * a[1]) for a, b in pairs) / (6 * area)
    volume = d["block_length"] * d["block_width"] * d["block_height"]
    base = d["pad_thickness"] + d["lug_height"]
    centres = []
    for density in BLOCK_WEIGHTS:
        block, sides = density * volume, 2 * CARD_WEIGHT * area
        centres.append(base + (block * d["block_height"] / 2 + sides * height) / (block + sides))
    downhill = (d["pad_length"] / 2 + d["block_shift"]) / max(centres)
    # In the extra challenge the boot stands sideways on its three strips, so it is lifted to 15 cm only.
    sideways = d["lug_length"] / 2 / (max(centres) + d["lug_height"])
    if downhill <= 1.1 * tan(angle) or sideways <= 1.1 * tan(asin(d["max_side_lift"] / d["length"])):
        raise ValueError("The boot would topple before the height limit")
    return downhill, sideways


def _check_ramp(d):
    """Follow the free edge from the flat start to the limit and keep it in front of the scale."""
    thick = d["board"] + d["rib_rise"]
    ends = []
    for step in range(d["max_lift"] + 1):
        angle = asin(step / d["length"])
        # The top corner of the low end meets the wall first and pushes the ramp uphill.
        ends.append(d["length"] * cos(angle) + thick * sin(angle))
    if min(ends) < d["scale_start"] or max(ends) > d["scale_start"] + d["scale_width"] or max(ends) > d["lid_length"]:
        raise ValueError("The free edge must stay in front of the scale and inside the lid")
    if d["lid_width"] <= d["width"] or d["scale_height"] < d["max_lift"] + d["lid_sheet"]:
        raise ValueError("The ramp needs side play and the scale must reach the height limit")
    return angle, ends


def _numbers(d, x, ink):
    """Print the scale readings beside the free end, facing the reader."""
    for value in range(5, d["max_lift"] + 1, 5):
        curve = bpy.data.curves.new("Scale number", "FONT")
        curve.body, curve.size, curve.extrude, curve.align_x = str(value), 1.5, 0.005, "RIGHT"
        curve.materials.append(ink)
        text = bpy.data.objects.new("Scale number", curve)
        bpy.context.collection.objects.link(text)
        text.matrix_world = Matrix(((0, 0, 1, x), (1, 0, 0, 15.6), (0, 1, 0, value + 0.2), (0, 0, 0, 1)))


def assemble() -> None:
    """Check ridge contact, balance and the lift, then lay the ramp out ready for the first run."""
    d = dimensions()
    table = material("Dusty blue floor", (0.25, 0.38, 0.50), (8, 8, 8), 0.01)
    board = material("Kraft backing board", (0.49, 0.25, 0.097), (20, 4, 17), 0.014)
    flute = material("Honey cardboard fluting", (0.77, 0.45, 0.19), (12, 21, 21), 0.016)
    carton = material("Brick red box card", (0.62, 0.13, 0.075), (14, 14, 14), 0.008)
    sole = material("Pale grey thin card", (0.62, 0.60, 0.55), (16, 9, 20), 0.01)
    boot = material("Turquoise thin card", (0.016, 0.40, 0.42), (16, 16, 16), 0.008)
    block = material("Cream foam block", (0.85, 0.74, 0.55), (20, 20, 20), 0.02)
    towel = material("Cotton stop cloth", (0.86, 0.78, 0.60), (28, 28, 28), 0.035)
    sheet = material("White paper scale", (0.88, 0.88, 0.85), (10, 10, 10), 0.002)
    ink = material("Scale marks", (0.09, 0.073, 0.06), (10, 10, 10), 0.004)
    red = material("Red limit mark", (0.60, 0.05, 0.03), (10, 10, 10), 0.004)
    strip = material("Dry spaghetti", (0.90, 0.72, 0.36), (8, 8, 8), 0.004)
    tape = material("Yellow paper tape", (0.90, 0.62, 0.12), (14, 14, 14), 0.004)

    length, width, floor = d["length"], d["width"], d["lid_sheet"]
    top = d["board"] + d["rib_rise"]
    angle, ends = _check_ramp(d)
    balance = _check_balance(d, angle)

    ramp = box("Stiff cardboard ramp", (0, length / 2, d["board"] / 2), (width, length, d["board"]), board, 0.045)
    ribs = _ribs(d, flute)
    # Try the strips on the ribs first: every strip must hang free in its groove under the resting sole.
    crest = max(v.co.z for v in ribs.data.vertices)
    if not isclose(crest, top, abs_tol=0.001):
        raise ValueError("The sole must rest on the rib tops")
    gaps = []
    for step in (-1, 0, 1):
        spot = d["start"] + step * d["lug_spacing"]
        near = [v.co.z for v in ribs.data.vertices if abs(v.co.y - spot) <= d["lug_width"] / 2 + 0.05]
        gaps.append(crest - d["lug_height"] - max(near))
        if d["lug_length"] / 2 > _half(d, step * d["lug_spacing"]):
            raise ValueError("A strip must not stick out of the sole")
    if min(gaps) <= 0:
        raise ValueError("Each strip must fit into its groove without touching the rib")
    print(f"Ramp fit: {length:g} x {width:g} cm; free edge {min(ends):.2f} to {max(ends):.2f} cm from the wall")
    print(f"Strip clearance {min(gaps):.3f} cm; boot topples at {balance[0]:.2f}, sideways at {balance[1]:.2f}")
    print(f"Steepest ramp {tan(angle):.2f}, sideways {tan(asin(d['max_side_lift'] / length)):.2f}")

    # The boot stands on the smooth sole, whose strips point up. All heights start from the rib tops.
    under = top + d["pad_thickness"]
    lift = under + d["lug_height"]
    parts = [_sole(d, top, sole, "Smooth sole")]
    for step in (-1, 0, 1):
        y = step * d["lug_spacing"]
        size = (d["lug_length"], d["lug_width"], d["lug_height"])
        parts.append(box("Strip on top", (0, y, under + d["lug_height"] / 2), size, strip, 0.06))
        parts.append(box("Tape round sole", (0, y, top + 0.02), (2 * _half(d, y) + 0.04, 1.2, 0.075), tape, 0.005))
    size = (d["block_width"], d["block_length"], d["block_height"])
    parts.append(box("Foam weight", (0, d["block_shift"], lift + d["block_height"] / 2), size, block, 0.12))
    face = d["block_width"] / 2
    for way in (-1, 1):
        outline = [(way * face, x - d["pad_length"] / 2, lift + z) for x, z in d["boot_side"]]
        parts.append(_plate("Boot side", outline, (way * d["boot_card"], 0, 0), boot))
        middle, low = way * (face + d["boot_card"] + 0.015), 1.6
        parts.append(box("Tape strap", (middle, 0.75, lift + (low + 2.85) / 2), (0.03, 1.1, 2.85 - low), tape, 0.005))
    strap = (2 * face + 0.16, 1.1, 0.03)
    parts.append(box("Tape strap", (0, 0.75, lift + d["block_height"] + 0.06), strap, tape, 0.005))
    for part in parts:
        part.matrix_world = Matrix.Translation((0, d["start"], 0)) @ part.matrix_world
    cross = d["start"] + d["pad_length"] / 2 + 0.15
    line = box("Start line", (0, cross, top + 0.01), (7, 0.18, 0.03), ink, 0.005)
    stop = box("Folded stop cloth", (0, 2.4, top + 0.45), (width - 1.5, 4.2, 0.9), towel, 0.4)
    hinge = box("Tape on the low end", (0, 0.8, top + 0.02), (width - 0.4, 1.6, 0.04), tape, 0.005)
    shift = Matrix.Translation((0, -length / 2, floor))
    for obj in [ramp, ribs, line, stop, hinge, *parts]:
        obj.matrix_world = shift @ obj.matrix_world

    # The upturned lid: three walls stand and the wall at the free end lies folded out.
    base, half, wall = -length / 2, d["lid_width"] / 2, d["lid_wall"]
    centre = base + d["lid_length"] / 2
    box("Lid floor", (0, centre, floor / 2), (2 * half, d["lid_length"], floor), carton, 0.03)
    for way in (-1, 1):
        size = (floor, d["lid_length"] + 2 * floor, wall)
        box("Lid side wall", (way * (half + floor / 2), centre, wall / 2), size, carton, 0.03)
    box("Lid end wall", (0, base - floor / 2, wall / 2), (2 * half, floor, wall), carton, 0.03)
    end = base + d["lid_length"] + floor
    box("Folded lid wall", (0, end + wall / 2, floor / 2), (2 * half, wall, floor), carton, 0.03)
    box("Tape up the wall", (0, base + 0.03, (top + wall) / 2), (width - 0.4, 0.04, wall - top - 0.5), tape, 0.005)

    # A cut box corner carries the printed scale and stands against the far side of the lid.
    thick, tall, wide = d["scale_board"], d["scale_height"], d["scale_width"]
    face = -(half + floor + 0.03)
    left = base + d["scale_start"]
    box("Scale board", (face - thick / 2, left + wide / 2, tall / 2), (thick, wide, tall), board, 0.03)
    box("Scale brace", (face - wide / 2, left + wide - thick / 2, tall / 2), (wide, thick, tall), board, 0.03)
    box("Printed scale", (face + 0.01, left + wide / 2, 10.5), (0.02, wide - 0.1, 21), sheet, 0)
    for value in range(1, d["max_lift"] + 1):
        limit, long = value == d["max_lift"], value % 5 == 0
        size = (0.02, wide - 0.1 if long else 5.6, 0.22 if limit else 0.13 if long else 0.07)
        shifted = left + (wide / 2 if long else 2.9)
        box("Scale line", (face + 0.025, shifted, value), size, red if limit else ink, 0)
    _numbers(d, face + 0.03, ink)
    for y in (left + 0.1, left + wide - 0.5):
        box("Tape on scale", (face + 0.19, y, wall - 0.3), (0.03, 1.6, 1.6), tape, 0.005)

    # The other sole waits past the open end of the lid with its strips up.
    spare = [_sole(d, 0, sole, "Sole with strips")]
    for step in (-1, 0, 1):
        y = step * d["lug_spacing"]
        size = (d["lug_length"], d["lug_width"], d["lug_height"])
        spare.append(box("Strip under tape", (0, y, d["pad_thickness"] + d["lug_height"] / 2), size, strip, 0.06))
        for way in (-1, 1):
            size = (2 * _half(d, y) + 0.04, 0.45, 0.03)
            spare.append(box("Tape beside strip", (0, y + way * 0.33, d["pad_thickness"] + 0.015), size, tape, 0.005))
    turn = Matrix.Translation((5.5, 26, 0)) @ Matrix.Rotation(0.5, 4, "Z")
    bpy.context.view_layer.update()
    for obj in spare:
        obj.matrix_world = turn @ obj.matrix_world

    box("Floor", (0, 0, -1), (190, 190, 2), table, 0.2)
    light((24, -22, 34), (0, 0, 5), 17000, 25)
    light((20, 30, 26), (0, 0, 5), 10500, 24)
