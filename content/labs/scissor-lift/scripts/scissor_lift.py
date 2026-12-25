"""Build the crossed cardboard lift on wooden skewers and check room for every moving part.

Purpose: Give the scissor lift card an editable view and verify that the marked skewer spacings fit.
Scope: Read centimetres from the studio geometry. Model two crossed frames of round-ended strips, five skewers with
    straw sleeves and clay stops, and two equal folded panels that serve as the base and the deck. The check is
    geometric. It does not simulate friction, clay grip, cardboard bending or finger motion.
Usage: Run make model scissor-lift or make lab scissor-lift from the repository root.
Outputs: Populate the shared Blender scene with the middle comparison position, tabletop and lighting.
Failure: Raise ValueError on an invalid pose or insufficient clearance.
Used by: tools/studio.py during model preparation and illustration of the cardboard scissor lift card.
"""

from math import atan2, cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _solid(name, outline, thickness, finish, bevel_width):
    """Extrude an outline in x and z to a board centred on y."""
    count = len(outline)
    half = thickness / 2
    points = [(x, y, z) for y in (-half, half) for x, z in outline]
    mesh = bpy.data.meshes.new(name)
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh.from_pydata(points, [], [list(reversed(range(count))), list(range(count, 2 * count)), *sides])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft cardboard edge", "BEVEL")
    bevel.width = bevel_width
    bevel.segments = 4
    return obj


def _strip(name, d, offset, z, angle, finish):
    """Round the ends around the outer holes so each foot rests on the base at every angle."""
    radius = d["strip_width"] / 2
    end = d["strip_length"] / 2 - radius
    outline = []
    for side in (-1, 1):
        for i in range(25):
            a = -pi / 2 + i * pi / 24
            outline.append((side * (end + radius * cos(a)), side * radius * sin(a)))
    obj = _solid(name, outline, d["board"], finish, 0.035)
    obj.location = (0, offset, z)
    obj.rotation_euler.y = angle


def _axle(x, z, sleeve, d, wood, straw, clay):
    """Thread one skewer through a straw sleeve and press a clay stop on each end."""
    for name, radius, length, finish in (
        ("Wooden skewer", d["skewer_radius"], d["skewer_length"], wood),
        ("Straw sleeve", d["sleeve_radius"], sleeve, straw),
    ):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=length, location=(x, 0, z))
        obj = bpy.context.object
        obj.name = name
        obj.rotation_euler.x = pi / 2
        obj.data.materials.append(finish)
        bpy.ops.object.shade_smooth()
    half = d["skewer_length"] / 2
    for side in (-1, 1):
        _clay((x, side * (half - 0.35), z), d["clay_radius"], clay)


def _clay(place, radius, finish):
    """Press one small ball of clay."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=radius, location=place)
    obj = bpy.context.object
    obj.name = "Modelling clay"
    obj.data.materials.append(finish)
    bpy.ops.object.shade_smooth()


def _panel(name, d, left, z, ears, finish):
    """Fold one panel: ears point up on the base (1) and down on the deck (-1), rails point the other way."""
    length, depth, board, flap = d["panel_length"], d["panel_width"] - 2 * d["flap"], d["board"], d["flap"]
    ear = d["ear_length"]
    box(name, (left + length / 2, 0, z - ears * board / 2), (length, depth, board), finish, 0.05)
    for side in (-1, 1):
        y = side * (depth - board) / 2
        box(f"{name} ear", (left + ear / 2, y, z + ears * flap / 2), (ear - 0.05, board, flap), finish, 0.05)
        rail = (left + (ear + length) / 2, y, z - ears * flap / 2)
        box(f"{name} rail", rail, (length - ear - 0.05, board, flap), finish, 0.05)


def _check_axles(d: dict) -> None:
    """Reject strips and sleeves that jam sideways or leave no skewer end for the clay."""
    board = d["board"]
    depth = d["panel_width"] - 2 * d["flap"]
    pair_gap = (d["outer_sleeve"] - d["inner_sleeve"]) / 2 - board
    ear_gap = depth / 2 - board - d["outer_sleeve"] / 2 - board
    grip = (d["skewer_length"] - depth) / 2
    if abs(d["strip_length"] - d["hole_distance"] - d["strip_width"]) > 1e-6 or d["flap"] != d["strip_width"]:
        raise ValueError("Centre each rounded end on its outer hole and match the ear to the strip")
    if not d["skewer_radius"] < d["skewer_hole_radius"] < d["sleeve_radius"] - d["sleeve_wall"]:
        raise ValueError("The skewer must turn in its hole and the sleeve must not slip through it")
    if pair_gap < 0.1 or ear_gap < 0.1 or grip < 0.9:
        raise ValueError("The strips and ears need side clearance and the skewer ends room for clay")
    print(f"Between pairs {pair_gap:.2f} cm, strip to ear {ear_gap:.2f} cm, skewer beyond the ear {grip:.2f} cm")


def _check(d: dict) -> None:
    """Reject poses in which a strip, skewer or the deck loses its support."""
    _check_axles(d)
    foot, diagonal, clay = d["strip_width"] / 2, d["hole_distance"], d["clay_radius"]
    if len(d["spacings"]) != 3 or sorted(d["spacings"], reverse=True) != d["spacings"]:
        raise ValueError("Set three descending comparison spacings")
    hinge = d["ear_length"] / 2
    reach = d["panel_length"] - hinge
    centre = d["panel_length"] / 2 - hinge
    for spacing in [*d["spacings"], d["challenge_spacing"]]:
        if not 2 * foot < spacing < diagonal or spacing > reach:
            raise ValueError("Both feet need space on the base and must fit within the strip diagonal")
        rise = sqrt(diagonal**2 - spacing**2)
        # The clay stops of one frame must stay clear of the strips of the other frame.
        clay_gap = rise * spacing / diagonal - foot - clay
        middle_gap = spacing / 2 - hinge - clay
        ear_gap = rise - d["flap"]
        if min(clay_gap, middle_gap, ear_gap) < 0.5 or not 0 < centre < spacing:
            raise ValueError("Clay and ears must clear the strips and the deck must balance on both top ends")
        print(
            f"Spacing {spacing:g} cm, underside of the deck {d['flap'] + 2 * foot + rise:.2f} cm above the table, "
            f"clay to strip {clay_gap:.2f} cm, middle clay to ear {middle_gap:.2f} cm, ear to ear {ear_gap:.2f} cm, "
            f"deck centre {spacing - centre:.2f} cm inside"
        )


def _scale(d, left, ink, paper):
    """Glue the printed scale to the front rail of the base."""
    front = -(d["panel_width"] / 2 - d["flap"]) - 0.01
    hinge = left + d["ear_length"] / 2
    ear, length, high = d["ear_length"], d["panel_length"], d["flap"]
    box(
        "Paper scale",
        (left + (ear + length) / 2, front, high / 2),
        (length - ear - 0.1, 0.02, high - 0.1),
        paper,
        0.004,
    )
    marked = {*d["spacings"], d["challenge_spacing"]}
    for mark in range(2, max(d["spacings"]) + 1):
        long = 1.1 if mark in marked else 0.5
        box("Scale line", (hinge + mark, front - 0.012, high - 0.05 - long / 2), (0.08, 0.008, long), ink, 0.001)


def assemble() -> None:
    """Check all spacings and draw the middle trial."""
    d = dimensions()
    _check(d)
    foot, floor = d["strip_width"] / 2, d["flap"]
    gap = d["spacings"][1]
    rise = sqrt(d["hole_distance"] ** 2 - gap**2)
    low, high = floor + foot, floor + foot + rise
    angle = atan2(rise, gap)
    kraft = material("Deck cardboard", (0.65, 0.42, 0.21), (10, 11, 34), 0.019)
    teal = material("Teal card", (0.018, 0.35, 0.39), (10, 19, 34), 0.012)
    amber = material("Orange card", (0.87, 0.31, 0.047), (10, 18, 30), 0.012)
    straw = material("Blue paper straw", (0.055, 0.38, 0.65), (18, 19, 1), 0.010)
    wood = material("Wooden skewer", (0.76, 0.52, 0.27), (18, 19, 1), 0.006)
    clay = material("Modelling clay", (0.42, 0.09, 0.05), (12, 12, 12), 0.010)
    paper = material("Track paper", (0.86, 0.88, 0.86), (12, 12, 12), 0.004)
    ink = material("Track line", (0.02, 0.10, 0.30), (12, 12, 12), 0.002)
    inner, outer = d["inner_sleeve"], d["outer_sleeve"]
    for side in (-1, 1):
        _strip("Teal strip", d, side * (inner + d["board"]) / 2, (low + high) / 2, -angle, teal)
        _strip("Orange strip", d, side * (outer + d["board"]) / 2, (low + high) / 2, angle, amber)
        # A clay stop behind each sliding foot leaves both hands free for the ruler.
        _clay((gap / 2 + 1.15, side * (outer + d["board"]) / 2, floor + 0.28), 0.36, clay)
    for x, z, sleeve in (
        (0, (low + high) / 2, inner),
        (-gap / 2, low, inner),
        (gap / 2, high, inner),
        (gap / 2, low, outer),
        (-gap / 2, high, outer),
    ):
        _axle(x, z, sleeve, d, wood, straw, clay)
    left = -gap / 2 - d["ear_length"] / 2
    _panel("Base cardboard", d, left, floor, 1, kraft)
    _panel("Deck cardboard", d, left, high + foot, -1, kraft)
    _scale(d, left, ink, paper)
    surface = material("Warm grey tabletop", (0.47, 0.52, 0.56), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0.2)
    light((-20, -17, 30), (0, 0, 8), 10500, 19)
    light((17, 6, 36), (0, 0, 8), 5000, 25)
