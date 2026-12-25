"""Assemble a cardboard tipper with a skewer hinge, cap wheels and flat cargo.

Purpose: Check the hinge, the clearance of the bed through its whole swing, the reach of the gauge and a free path
    for the loads.
Scope: Read centimetres from out/geometry.json and turn one bed about the skewer. A straw under the open end of the
    bed carries the hinge between two card ears on the chassis. Card bending, contact forces and slip are not predicted.
Usage: Run make model tipping-truck or make lab tipping-truck from the repository root.
Outputs: Add the chassis, ears, skewer, bed with the eraser on its start line, spare coin and height gauge to the
    Blender opening scene. Report the front-edge height at rest, at each modeled angle and at the end of the gauge.
Failure: Raise ValueError when the hinge does not fit, the bed meets the chassis or the cab, a cap misses the table,
    the load cannot pass or the gauge is too short.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import acos, atan2, cos, degrees, hypot, isclose, pi, radians, sin

import bpy
from geometry import cardboard_ring, flat_disc, mesh_bounds, mesh_object, smooth_cylinder
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _across(name, x, y, z, radius, length, finish):
    """Lay a round rod across the lorry."""
    rod = smooth_cylinder(name, (x, y, z), radius, length, finish, sides=48)
    rod.rotation_euler.x = pi / 2
    return rod


def _ear(d, side, card, ink):
    """Wrap one ear round a rear corner with its line on the top edge of the chassis."""
    rear, edge, deck = -d["base"][0] / 2, side * d["base"][1] / 2, d["base"][2]
    wing, tab, below, above, thick = (d[k] for k in ("ear_wing", "ear_tab", "ear_below", "ear_above", "card"))
    outline = [(0, -below), (wing, -below), (wing, 0), (1.5, above), (0.3, above), (0, above - 0.3)]
    outer = edge + side * thick
    points = [(rear + x, y, deck + z) for y in (edge, outer) for x, z in outline]
    count = len(outline)
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh_object("Ear wing", points, [tuple(range(count))[::-1], tuple(range(count, 2 * count)), *sides], card)
    middle = outer - side * (tab + thick) / 2
    box("Ear tab", (rear - thick / 2, middle, deck - below / 2), (thick, tab + thick, below), card, 0)
    box("Line on the top edge", (rear + wing / 2, outer, deck), (wing - 0.3, 0.012, 0.06), ink, 0)


def _hinge(d, pivot, tape):
    """Push the skewer through both ears and check the holes, the straw and the ends."""
    length, thickness = d["skewer"]
    straw_length, outer, bore = d["straw"]
    width, bed_width = d["base"][1], d["tray"][1]
    from_fold, up = d["hole"]
    wood = material("Wooden skewer", (0.72, 0.50, 0.25), (14, 40, 14), 0.004)
    _across("Hinge skewer", pivot.x, 0, pivot.z, thickness / 2, length, wood)
    outside = (length - width) / 2 - d["card"]
    for side in (-1, 1):
        _across("Tape round the end", pivot.x, side * (length / 2 - 0.35), pivot.z, 0.27, 0.5, tape)
    margin = min(from_fold, d["ear_above"] - up) - thickness / 2
    if not (thickness < bore < outer and straw_length < bed_width < width and outside >= 0.8 and margin >= 0.4):
        raise ValueError("The skewer must turn in the straw, reach past both ears and leave card round each hole")
    print(f"Skewer ends stand {outside:.2f} cm outside the ears, card round each hole {margin:.2f} cm")
    print(f"Bed clears each side of the chassis by {(width - bed_width) / 2:.2f} cm")


def _caps(d, rim, hub):
    """Stand two fixed bottle caps on the table at each side."""
    diameter, depth = d["cap"]
    radius, shell = diameter / 2, 0.1
    rear, edge = -d["base"][0] / 2, d["base"][1] / 2
    if d["cap_places"][0] - radius <= d["ear_wing"] or diameter > d["base"][2]:
        raise ValueError("The caps must clear the ears and stay below the top of the chassis")
    for side in (-1, 1):
        for place in d["cap_places"]:
            x = rear + place
            face = flat_disc("Flat side of cap", (x, side * (edge + shell / 2), radius), radius, shell, hub)
            face.rotation_euler.x = -side * pi / 2
            wall = cardboard_ring("Cap wall", (0, 0, 0), radius, shell, depth - shell, rim)
            wall.rotation_euler.x = -side * pi / 2
            wall.location = (x, side * (edge + shell), radius)
            bpy.context.view_layer.update()
            if abs(mesh_bounds(wall)[2][0]) > 1e-3:
                raise ValueError("Each cap must touch the table beside the flat chassis")
    print(f"Rear caps stand {d['cap_places'][0] - radius - d['ear_wing']:.2f} cm from the ears")


def _bed(d, rear, start, board, tape_finish, marks):
    """Build the level bed with the straw touching its floor from below."""
    length, width, side_height = d["tray"]
    straw_length, outer, _ = d["straw"]
    load_length, _, load_height = d["load"]
    gauge = d["card"]
    white, purple, rubber = marks
    centre = rear + length / 2
    bottom = box("Tray floor", (centre, 0, start + gauge / 2), (length, width, gauge), board, 0)
    walls = [
        box(
            "Tray side",
            (centre, side * (width - gauge) / 2, start + side_height / 2),
            (length, gauge, side_height),
            board,
            0,
        )
        for side in (-1, 1)
    ]
    size = (gauge, width - 2 * gauge, side_height)
    walls.append(box("Tray front", (rear + length - gauge / 2, 0, start + side_height / 2), size, board, 0))
    straw = _across("Hinge straw", rear + outer / 2, 0, start - outer / 2, outer / 2, straw_length, white)
    tape = box("Tape along the straw", (rear + 1.3, 0, start - 0.013), (1.4, straw_length - 1, 0.026), tape_finish, 0)
    where = (rear + d["start_line"] + load_length / 2, 0, start + gauge + load_height / 2)
    eraser = box("Eraser cargo", where, d["load"], rubber, 0.08)
    mark = box(
        "Start line", (rear + d["start_line"], 0, start + gauge + 0.005), (0.15, width - 3 * gauge, 0.01), purple, 0
    )
    return bottom, walls, [straw, tape, eraser, mark]


def _swing(d, pivot, bottom, walls, loose, cab_back):
    """Turn the bed from its rest on the deck to the end of the gauge and check every degree."""
    deck, reach = d["base"][2], d["tray"][0] - d["straw"][1] / 2
    radius, up = d["straw"][1] / 2, d["hole"][1]
    parts = (bottom, *walls, *loose)
    bpy.context.view_layer.update()
    level = [part.matrix_world.copy() for part in parts]
    low = [vertex.co.copy() for vertex in bottom.data.vertices if vertex.co.z < 0]
    arm, lead = hypot(reach, radius), atan2(radius, reach)

    def turn(angle):
        about = Matrix.Translation(pivot) @ Matrix.Rotation(-radians(angle), 4, "Y") @ Matrix.Translation(-pivot)
        for part, position in zip(parts, level, strict=True):
            part.matrix_world = about @ position
        bpy.context.view_layer.update()
        under = [bottom.matrix_world @ co for co in low]
        shell = [part.matrix_world @ v.co for part in (bottom, *walls) for v in part.data.vertices]
        return max(p.z for p in under), min(p.z for p in under), cab_back - max(p.x for p in shell)

    # The front edge travels on a circle about the skewer, so both ends of the swing follow from its height.
    def angle_at(height):
        return 90 - degrees(acos((height - deck - up) / arm)) - degrees(lead)

    rest, stop = angle_at(deck), angle_at(d["gauge"][1])
    print(f"At rest the bed leans {-rest:.1f} degrees towards the cab with its front edge on the deck")
    print(f"The gauge ends at {stop:.1f} degrees")
    if not isclose(turn(rest)[1], deck, abs_tol=1e-4) or not isclose(turn(stop)[0], d["gauge"][1], abs_tol=1e-4):
        raise ValueError("The bed must rest on the deck and reach the end of the gauge")
    gaps = [turn(rest + (stop - rest) * i / 60)[1:] for i in range(1, 61)]
    if min(low for low, _ in gaps) < deck or min(gap for _, gap in gaps) <= 0 or up <= radius:
        raise ValueError("The bed and its straw must clear the deck and the cab through the whole swing")
    print(f"Straw stays {up - radius:.2f} cm above the deck, smallest cab gap {min(gap for _, gap in gaps):.2f} cm")
    for angle in d["angles"]:
        height, _, cab_gap = turn(angle)
        expected = deck + up + reach * sin(radians(angle)) + radius * cos(radians(angle))
        if not isclose(height, expected, abs_tol=1e-4) or height > d["gauge"][1]:
            raise ValueError("The bed must turn about the skewer and stay within the gauge")
        print(f"At {angle} degrees the front edge is {height:.2f} cm high and the cab gap is {cab_gap:.2f} cm")
    # Finish with the low opening angle, where the load still waits on its line.
    turn(d["opening_angle"])


def _cab(d, nose, tape, teal, cream):
    """Tape the folded cab to the front of the deck."""
    length, width, height = d["cab"]
    deck, middle = d["base"][2], nose - d["cab"][0] / 2
    box("Card cab", (middle, 0, deck + height / 2), d["cab"], teal, 0.05)
    box("Windshield mark", (nose + 0.012, 0, deck + 3.0), (0.025, 5.2, 1.8), cream, 0)
    box("Tape behind the cab", (nose - length - 0.02, 0, deck + 0.45), (0.04, 5.2, 0.9), tape, 0)
    box("Tape on the deck", (nose - length - 0.35, 0, deck + 0.013), (0.7, 5.2, 0.026), tape, 0)
    for side in (-1, 1):
        box("Side window mark", (middle, side * (width / 2 + 0.012), deck + 3.0), (2.6, 0.025, 1.6), cream, 0)
        box("Tape beside the cab", (middle, side * (width / 2 + 0.02), deck + 0.4), (2.8, 0.04, 0.8), tape, 0)
        box("Tape on the chassis", (middle, side * (d["base"][1] / 2 + 0.013), deck - 0.35), (2.8, 0.026, 0.7), tape, 0)


def _tools(d, ink, cream):
    """Lay the gauge and a coin in front of the lorry, ready for the first trial."""
    gauge_width, gauge_height = d["gauge"]
    coin_width, coin_thickness = d["coin"]
    thick, y = d["card"], -d["base"][1] / 2 - 4.6
    box("Height gauge", (0, y, thick / 2), (gauge_height, gauge_width, thick), cream, 0.02)
    for step in range(1, gauge_height):
        tick = 0.7 if step % 2 == 0 else 0.5
        where = (step - gauge_height / 2, y - (gauge_width - tick) / 2, thick + 0.003)
        box("Gauge tick", where, (0.06, tick, 0.006), ink, 0)
    gold = material("Gold coin metal", (0.83, 0.52, 0.09), (12, 12, 12), 0.002)
    flat_disc("Spare coin", (11.5, y, coin_thickness / 2), coin_width / 2, coin_thickness, gold)


def assemble() -> None:
    """Build the lorry, swing the bed about its skewer and leave it a little open."""
    d = dimensions()
    base_length, _, deck = d["base"]
    rear, nose = -base_length / 2, base_length / 2
    from_fold, up = d["hole"]
    pivot = Vector((rear + from_fold, 0, deck + up))
    blue = material("Blue recycled box", (0.063, 0.36, 0.54), (18, 18, 18), 0.004)
    board = material("Kraft tray", (0.77, 0.49, 0.21), (19, 19, 19), 0.006)
    coral = material("Coral printed card", (0.80, 0.20, 0.10), (16, 16, 16), 0.003)
    tape = material("Yellow paper tape", (0.95, 0.66, 0.07), (9, 9, 9), 0.002)
    ink = material("Charcoal cap plastic", (0.04, 0.042, 0.055), (14, 14, 14), 0.002)
    hub = material("Grey cap plastic", (0.32, 0.37, 0.41), (14, 14, 14), 0.002)
    cream = material("White card", (0.88, 0.88, 0.84), (12, 12, 12), 0.003)
    teal = material("Teal folded card", (0.13, 0.52, 0.42), (16, 16, 16), 0.003)
    line = material("Blue printed line", (0.03, 0.12, 0.40), (14, 14, 14), 0.002)
    marks = (
        material("White straw plastic", (0.90, 0.91, 0.90), (12, 12, 12), 0.002),
        material("Purple marker ink", (0.18, 0.08, 0.42), (14, 14, 14), 0.002),
        material("Pink eraser", (0.89, 0.19, 0.27), (12, 12, 12), 0.005),
    )
    box("Box chassis", (0, 0, deck / 2), d["base"], blue, 0.12)
    _cab(d, nose, tape, teal, cream)
    for side in (-1, 1):
        _ear(d, side, coral, line)
    _hinge(d, pivot, tape)
    _caps(d, ink, hub)
    radius = d["straw"][1] / 2
    bottom, walls, loose = _bed(d, pivot.x - radius, pivot.z + radius, board, tape, marks)

    # The open end uses the inner spacing of the side walls with nothing standing in the sliding path.
    length, width, _ = d["tray"]
    load_length, load_width, _ = d["load"]
    opening = width - 2 * d["card"]
    if max(load_width, d["coin"][0]) >= opening or not 0 < d["start_line"] < length - load_length - d["card"]:
        raise ValueError("Leave enough room for each load at the start line and between the side walls")
    print(f"Open rear: {opening:.2f} cm clear for a {load_width:g} cm load")
    _swing(d, pivot, bottom, walls, loose, nose - d["cab"][0])

    _tools(d, ink, cream)
    floor = material("Pale cool desk", (0.42, 0.56, 0.61), (13, 13, 13), 0.009)
    box("Table", (0, 0, -0.5), (110, 110, 1), floor, 0)
    light((-25, -21, 33), (0, 0, 4), 6600, 18)
    light((17, 15, 22), (0, 0, 5), 4000, 18)
