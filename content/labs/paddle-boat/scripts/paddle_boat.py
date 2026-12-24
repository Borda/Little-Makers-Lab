"""Build the carton paddle boat and check the paddle wheel against the stern, the skewer arms and the water.

Purpose: Check that the rubber band stretches between the skewer ends, the turning paddle clears the stern and both
    skewers, the lower blade dips into the water and the blade tip stays above the basin floor.
Scope: Work in centimetres from the prepared geometry. Treat the carton as a thin open box and estimate the waterline
    from a planned mass with water at 1 g per cubic centimetre. Check the paddle every 15 degrees through half a turn.
    The model does not simulate the twisted band, thrust, trim from the overhanging stern or the speed of the boat.
Usage: Run make model paddle-boat or make render paddle-boat from the project root.
Outputs: Print clearances and leave the finished boat floating in a shallow basin in the shared Blender studio.
Failure: Raise ValueError before saving if the band, skewers, paddle or water depth do not fit.
Used by: The studio for the paddle boat card and the chapter preview.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from geometry import beveled_cylinder, mesh_bounds
from liquids import liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _subtract(part, cutter):
    """Apply a cut so the basin shell contains its actual opening."""
    bpy.context.view_layer.objects.active = part
    modifier = part.modifiers.new("Opening", "BOOLEAN")
    modifier.object = cutter
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _basin(d, cx):
    """Show a long plastic basin with shallow water on a tiled bathroom floor."""
    length, width, height = d["basin"]
    level = d["water_depth"]
    plastic = material("Moulded sage plastic", (0.25, 0.52, 0.48), (4, 4, 4), 0.003, 0.29)
    basin = box("Long plastic basin", (cx, 0, (height - 1) / 2), (length + 2, width + 2, height + 1), plastic, 0)
    opening = box("Basin cavity", (cx, 0, (height + 5) / 2), (length, width, height + 5), plastic, 0)
    _subtract(basin, opening)
    rim = basin.modifiers.new("Soft rounded rim", "BEVEL")
    rim.width = 0.55
    rim.segments = 5
    bpy.context.view_layer.update()
    probe = basin.matrix_world.inverted() @ Vector((cx, 0, height + 1))
    hit, floor, _, _ = basin.ray_cast(probe, Vector((0, 0, -1)))
    if not hit or not isclose((basin.matrix_world @ floor).z, 0, abs_tol=0.001):
        raise ValueError("The basin must have a clear cavity above its floor")
    water = material("Shallow water", (0.12, 0.38, 0.48), (0.5, 0.5, 1), 0.022, 0.15)
    liquid(water, ripple=0.024)
    box("Shallow water", (cx, 0, (level + 0.02) / 2), (length - 0.18, width - 0.18, level - 0.02), water, 0.12)
    grout = material("Grout", (0.40, 0.39, 0.36), (5, 5, 5), 0.012)
    tile = material("Warm ceramic tile", (0.78, 0.73, 0.64), (1, 1, 1), 0.005, 0.35)
    box("Grout bed", (cx, 0, -1.6), (200, 160, 1), grout, 0)
    for x in range(-100, 101, 20):
        for y in range(-80, 81, 20):
            box("Bathroom tile", (cx + x, y, -1.15), (19.8, 19.8, 0.3), tile, 0.07)


def _eye(d, side, bottom, carton):
    """Draw an eye near the bow so the child always sees which end is the front."""
    length, width, _ = d["hull"]
    from_bow, height, diameter = d["eye"]
    dark = material("Dark marker", (0.02, 0.04, 0.07), (30, 30, 30), 0.001, 0.5)
    for name, size, finish, lift in (
        ("Eye outline", 1, dark, 0.02),
        ("Eye", 0.84, carton, 0.03),
        ("Pupil", 0.42, dark, 0.04),
    ):
        x = length / 2 - from_bow + (0.2 if name == "Pupil" else 0)
        eye = beveled_cylinder(
            name, (x, side * (width / 2 + lift / 2), bottom + height), size * diameter / 2, lift, finish
        )
        eye.rotation_euler.x = pi / 2


def _hull(d, bottom, carton):
    """Build the open carton hull from its bottom and four thin walls."""
    length, width, height = d["hull"]
    t = d["wall"]
    ink = material("Blue carton print", (0.05, 0.27, 0.66), (30, 30, 30), 0.002, 0.45)
    box("Carton bottom", (0, 0, bottom + t / 2), (length, width, t), carton, 0)
    for side in (-1, 1):
        box("Carton side", (0, side * (width - t) / 2, bottom + height / 2), (length, t, height), carton, 0)
        box("Carton end", (side * (length - t) / 2, 0, bottom + height / 2), (t, width - 2 * t, height), carton, 0)
        box(
            "Printed stripe",
            (-1.8, side * (width / 2 + 0.006), bottom + 0.66 * height),
            (length - 4.7, 0.01, 1.2),
            ink,
            0,
        )
        _eye(d, side, bottom, carton)
    # The silvery lining makes the open top readable from above.
    lining = material("Grey carton lining", (0.36, 0.39, 0.42), (20, 20, 20), 0.003, 0.4)
    box("Lining on the bottom", (0, 0, bottom + t + 0.01), (length - 2 * t, width - 2 * t, 0.02), lining, 0)
    for side in (-1, 1):
        place = (0, side * (width / 2 - t - 0.01), bottom + height / 2)
        box("Lining on a side", place, (length - 2 * t, 0.02, height - 0.1), lining, 0)
        place = (side * (length / 2 - t - 0.01), 0, bottom + height / 2)
        box("Lining on an end", place, (0.02, width - 2 * t, height - 0.1), lining, 0)
    cap_width, cap_depth = d["cap"]
    red = material("Red plastic cap", (0.72, 0.06, 0.04), (20, 20, 20), 0.002, 0.35)
    centre = ((length + cap_depth) / 2, 0, bottom + 3.4)
    beveled_cylinder("Screw cap on the bow", centre, cap_width / 2, cap_depth, red, horizontal=True)


def _arms(d, bottom, axis_z):
    """Tape a skewer along each side with its blunt end reaching past the stern; return the band axis."""
    length, width, _ = d["hull"]
    reach, diameter = d["skewer"]
    stern = -length / 2
    rear = stern - d["skewer_overhang"]
    if rear + reach > length / 2 or reach - d["skewer_overhang"] < d["min_taped"]:
        raise ValueError("Each skewer must stay within the bow and keep enough length taped to the side")
    if not d["tape_stop"] < d["skewer_overhang"] - d["band_from_stern"] < d["tape_stop"] + 0.5:
        raise ValueError("The band must sit just in front of the tape stop at the skewer end")
    wood = material("Bamboo", (0.56, 0.33, 0.13), (12, 12, 1), 0.008)
    tape = material("Yellow waterproof tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006, 0.4)
    arms = []
    for side in (-1, 1):
        y = side * (width / 2 + diameter / 2)
        arms.append(
            beveled_cylinder("Blunt skewer", (rear + reach / 2, y, axis_z), diameter / 2, reach, wood, horizontal=True)
        )
        stop = rear + d["tape_stop"] / 2
        beveled_cylinder("Tape stop", (stop, y, axis_z), diameter / 2 + 0.05, d["tape_stop"], tape, horizontal=True)
        for x in (stern + 3, stern + 13):
            box("Tape strip", (x, side * (width / 2 + 0.12), axis_z), (2, 0.24, 1.6), tape, 0.05)
    (x0, x1), _, _ = mesh_bounds(arms[0])
    if not isclose(x0, rear, abs_tol=0.05) or not isclose(x1 - x0, reach, abs_tol=0.05):
        raise ValueError("The skewer mesh must match its cut length")
    print(
        f"Skewers {reach:g} cm, {d['skewer_overhang']:g} cm past the stern, {reach - d['skewer_overhang']:g} cm taped"
    )
    return stern - d["band_from_stern"], width / 2 + diameter / 2


def _band(d, span):
    """Check that the relaxed band is shorter than the span so it stays stretched between the skewer ends."""
    diameter = d["skewer"][1]
    stretched = 2 * span + pi * diameter
    relaxed = 2 * d["band_flat"]
    ratio = stretched / relaxed
    if d["band_flat"] >= span or not 1.3 <= ratio <= 2.5:
        raise ValueError("The band must stretch between the skewers without overstretching")
    print(f"Band span {span:.2f} cm between skewer centres, loop stretched {ratio:.2f} times")
    return ratio


def _paddle(d, centre, arm_y, stern, carton):
    """Turn the paddle through half a turn and check every clearance and the depth of the lower blade."""
    width, height = d["paddle"]
    paddle = box("Carton paddle", centre, (d["paddle_thickness"], width, height), carton, 0)
    floor_gap, stern_gap, arm_gap, dip = [], [], [], []
    for degrees in range(0, 180, 15):
        paddle.rotation_euler.y = radians(degrees)
        bpy.context.view_layer.update()
        (_, x1), (y0, y1), (z0, _) = mesh_bounds(paddle)
        stern_gap.append(stern - x1)
        arm_gap.append(arm_y - d["skewer"][1] / 2 - max(-y0, y1))
        floor_gap.append(z0)
        dip.append(d["water_depth"] - z0)
    if min(stern_gap) < d["min_clearance"] or min(arm_gap) < d["min_clearance"]:
        raise ValueError("The turning paddle must clear the stern and both skewers")
    if dip[0] < d["min_dip"] or min(floor_gap) < d["min_floor_gap"]:
        raise ValueError("The lower blade must dip into the water and stay clear of the basin floor")
    if centre[2] <= d["water_depth"]:
        raise ValueError("Keep the band above the water so only the lower blade pushes")
    print(
        f"Paddle {width:g} × {height:g} cm: stern gap {min(stern_gap):.2f} cm, skewer gap {min(arm_gap):.2f} cm, "
        f"lower blade {dip[0]:.2f} cm deep, {min(floor_gap):.2f} cm above the floor"
    )
    small = d["small_paddle"][1] / 2
    if d["water_depth"] - (centre[2] - small) < 1:
        raise ValueError("The smaller paddle must still reach at least 1 cm into the water")
    print(f"Smaller paddle: lower blade {d['water_depth'] - (centre[2] - small):.2f} cm deep")
    return paddle


def _finish_paddle(d, centre, turn):
    """Colour the upper half on both faces and tape the band to the middle line."""
    width, height = d["paddle"]
    orange = material("Orange marker", (0.93, 0.27, 0.04), (30, 30, 30), 0.002, 0.45)
    tape = material("Yellow waterproof tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006, 0.4)
    normal, up = Vector((cos(turn), 0, -sin(turn))), Vector((sin(turn), 0, cos(turn)))
    face = d["paddle_thickness"] / 2
    for side in (-1, 1):
        middle = Vector(centre) + side * (face + 0.006) * normal + height / 4 * up
        colour = box("Coloured half", middle, (0.01, width, height / 2), orange, 0)
        over = Vector(centre) + side * (face + d["band_thickness"] + 0.03) * normal
        strip = box("Tape over the band", over, (0.05, 3.2, 1.6), tape, 0.01)
        colour.rotation_euler.y = strip.rotation_euler.y = turn


def _strands(d, centre, span, turn):
    """Lay the two band strands on either side of the paddle at the shown angle."""
    rubber = material("Red rubber band", (0.72, 0.06, 0.04), (20, 20, 20), 0.002, 0.5)
    normal = Vector((cos(turn), 0, -sin(turn)))
    offset = d["paddle_thickness"] / 2 + d["band_thickness"] / 2
    for side in (-1, 1):
        strand = box(
            "Band strand", Vector(centre) + side * offset * normal, (d["band_thickness"], span, 0.3), rubber, 0.04
        )
        strand.rotation_euler.y = turn


def assemble() -> None:
    """Float the finished boat in the basin and check the wheel at every angle before saving."""
    d = dimensions()
    length, width, height = d["hull"]
    draft = d["mass"] / (length * width)
    bottom = d["water_depth"] - draft
    axis_z = bottom + d["skewer_height"]
    if not 0 < draft < d["skewer_height"] < height or d["water_depth"] >= d["basin"][2]:
        raise ValueError("The waterline must cross the hull below the skewers and the basin rim")
    print(f"Estimated draft {draft:.2f} cm, band {axis_z - d['water_depth']:.2f} cm above the water")
    carton = material("White printed carton", (0.86, 0.87, 0.84), (30, 30, 30), 0.003, 0.42)
    _hull(d, bottom, carton)
    axis_x, arm_y = _arms(d, bottom, axis_z)
    _band(d, 2 * arm_y)
    centre = (axis_x, 0, axis_z)
    paddle = _paddle(d, centre, arm_y, -length / 2, carton)
    turn = radians(d["render_angle"])
    paddle.rotation_euler.y = turn
    _strands(d, centre, 2 * arm_y, turn)
    _finish_paddle(d, centre, turn)
    cx = (axis_x - d["paddle"][1] / 2 + length / 2) / 2
    if d["basin"][0] / 2 < length / 2 - cx + 10:
        raise ValueError("Leave water ahead of and behind the boat")
    _basin(d, cx)
    target = Vector((cx, 0, d["water_depth"]))
    light((cx - 30, -35, 45), target, 21000, 26)
    light((cx + 30, 20, 40), target, 15000, 24)
