"""Build the carton paddle boat and check the paddle wheel against the stern, the skewer arms and the water.

Purpose: Check that both skewers run from a stern hole above the water to the taped front end inside the hull, that the
    rubber band stretches between them, that the turning paddle clears the stern and both skewers, that the lower blade
    dips into the water and that the paddle and the pointed bow fit on the cut-off lid.
Scope: Work in centimetres from the prepared geometry. Treat the carton as a thin open box and estimate the waterline
    and the tilt from planned masses with water at 1 g per cubic centimetre. Check the paddle every 15 degrees through
    half a turn. The model does not simulate the twisted band, thrust, the hold of the tape or the speed of the boat.
Usage: Run make model paddle-boat or make render paddle-boat from the project root.
Outputs: Print clearances and leave the finished boat floating in a shallow basin in the shared Blender studio.
Failure: Raise ValueError before saving if the band, skewers, paddle, bow, strips or water depth do not fit.
Used by: The studio for the paddle boat card and the chapter preview.
"""

from math import atan2, cos, degrees, isclose, pi, radians, sin, sqrt

import bpy
from geometry import beveled_cylinder, mesh_bounds, mesh_object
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


def _prism(name, outline, y0, y1, finish):
    """Extrude a side view given as x and z points between two widths."""
    count = len(outline)
    points = [(x, y, z) for y in (y0, y1) for x, z in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    return mesh_object(name, points, faces, finish)


def _hull(d, bottom, carton):
    """Build the open hull with sides that rise from the low stern to the full height at the bow."""
    length, width, height = d["hull"]
    t, low = d["wall"], d["stern_height"]
    half = length / 2
    ink = material("Blue carton print", (0.05, 0.27, 0.66), (30, 30, 30), 0.002, 0.45)
    lining = material("Grey carton lining", (0.36, 0.39, 0.42), (20, 20, 20), 0.003, 0.4)
    box("Carton bottom", (0, 0, bottom + t / 2), (length, width, t), carton, 0)
    box("Lining on the bottom", (0, 0, bottom + t + 0.01), (length - 2 * t, width - 2 * t, 0.02), lining, 0)
    outline = [(-half, bottom), (half, bottom), (half, bottom + height), (-half, bottom + low)]
    inner = [(-half + t, bottom + t), (half - t, bottom + t), (half - t, bottom + height - 0.1)]
    inner.append((-half + t, bottom + low - 0.1))
    for side in (-1, 1):
        _prism("Carton side", outline, *sorted((side * width / 2, side * (width / 2 - t))), carton)
        _prism("Lining on a side", inner, *sorted((side * (width / 2 - t), side * (width / 2 - t - 0.02))), lining)
        stripe = (-0.6, side * (width / 2 + 0.006), bottom + 1.3)
        box("Printed stripe", stripe, (length - 2.4, 0.01, 0.9), ink, 0)
    for side, tall in ((-1, low), (1, height)):
        inside = width - 2 * t
        box("Carton end", (side * (length - t) / 2, 0, bottom + tall / 2), (t, inside, tall), carton, 0)
        place = (side * (half - t - 0.01), 0, bottom + tall / 2)
        box("Lining on an end", place, (0.02, inside, tall - 0.1), lining, 0)
    cap_width, cap_depth, cap_height = d["cap"]
    red = material("Red plastic cap", (0.72, 0.06, 0.04), (20, 20, 20), 0.002, 0.35)
    centre = ((length + cap_depth) / 2, 0, bottom + cap_height)
    beveled_cylinder("Screw cap on the bow", centre, cap_width / 2, cap_depth, red, horizontal=True)


def _prow(d, bottom, carton, tape):
    """Bend one strip into a pointed bow, tape its tabs to the sides and return how far it reaches."""
    length, width, height = d["hull"]
    tall, slant, tab = d["prow"]
    if slant <= width / 2:
        raise ValueError("The slanted sides of the bow must meet in front of the hull")
    reach = sqrt(slant**2 - (width / 2) ** 2)
    cap_width, cap_depth, _ = d["cap"]
    room = width / 2 * (1 - cap_depth / reach)
    if room < cap_width / 2 + 0.5:
        raise ValueError("The pointed bow must clear the screw cap")
    front, low = length / 2, bottom + d["prow_top"] - tall
    if low - d["water_depth"] < d["min_hole_above_water"]:
        raise ValueError("Keep the paper edges of the pointed bow above the water")
    rim = d["stern_height"] + (height - d["stern_height"]) * (length - tab) / length
    if d["prow_top"] > rim:
        raise ValueError("The tabs of the bow strip must not stand above the rising side")
    y = width / 2 + 0.03
    plan = [(front - tab, -y), (front, -y), (front + reach, 0), (front, y), (front - tab, y)]
    points = [(px, py, z) for z in (low, low + tall) for px, py in plan]
    strip = mesh_object("Pointed bow", points, [(i, i + 1, i + 6, i + 5) for i in range(4)], carton)
    strip.modifiers.new("Carton thickness", "SOLIDIFY").thickness = d["wall"]
    dark = material("Dark marker", (0.02, 0.04, 0.07), (30, 30, 30), 0.001, 0.5)
    eye_height, diameter = d["eye"]
    for side in (-1, 1):
        box("Tape on the bow", (front - tab, side * (y + 0.06), low + tall / 2), (2, 0.06, tall), tape, 0.02)
        normal = Vector((width / 2, side * reach, 0)).normalized()
        middle = Vector((front + reach / 2, side * width / 4, bottom + eye_height))
        for name, size, finish, lift in (
            ("Eye outline", 1, dark, 0.05),
            ("Eye", 0.84, carton, 0.07),
            ("Pupil", 0.42, dark, 0.09),
        ):
            eye = beveled_cylinder(name, middle + lift * normal, size * diameter / 2, 0.04, finish)
            eye.rotation_euler = (pi / 2, 0, atan2(normal.x, -normal.y))
    print(
        f"Bow strip {2 * (slant + tab):g} × {tall:g} cm reaches {reach:.2f} cm ahead of the hull, "
        f"{room - cap_width / 2:.2f} cm beside the cap, {low - d['water_depth']:.2f} cm above the water"
    )
    return front + reach


def _arms(d, axis_z, tape):
    """Thread a skewer through each stern hole along the inside of the side; return the band axis and half its span."""
    length, width, _ = d["hull"]
    reach, diameter = d["skewer"]
    stern, inside = -length / 2, reach - d["skewer_overhang"]
    if inside > length - 2 * d["wall"] or inside < d["min_support_span"]:
        raise ValueError("Each skewer must end inside the hull, far from its stern hole")
    if not d["tape_stop"] < d["skewer_overhang"] - d["band_from_stern"] < d["tape_stop"] + 0.5:
        raise ValueError("The band must sit just in front of the tape stop at the skewer end")
    hole_y, front_y = width / 2 - d["hole_from_side"], width / 2 - d["wall"] - diameter / 2
    if hole_y > front_y:
        raise ValueError("The stern hole must leave room for the skewer beside the wall")
    lean = (front_y - hole_y) / inside
    wood = material("Bamboo", (0.56, 0.33, 0.13), (12, 12, 1), 0.008)

    def across(x):
        return hole_y + lean * (x - stern)

    rear = stern - d["skewer_overhang"]
    for side in (-1, 1):
        middle = (rear + reach / 2, side * across(rear + reach / 2), axis_z)
        arm = beveled_cylinder("Blunt skewer", middle, diameter / 2, reach, wood, horizontal=True)
        stop_x = rear + d["tape_stop"] / 2
        stop = (stop_x, side * across(stop_x), axis_z)
        stop = beveled_cylinder("Tape stop", stop, diameter / 2 + 0.05, d["tape_stop"], tape, horizontal=True)
        arm.rotation_euler.z = stop.rotation_euler.z = side * atan2(lean, 1)
        for x in (stern + 6, stern + 14):
            box("Tape inside the hull", (x, side * (width / 2 - 0.24), axis_z), (2, 0.38, 1.6), tape, 0.05)
        bpy.context.view_layer.update()
        (x0, x1), _, _ = mesh_bounds(arm)
        if not isclose(x0, rear, abs_tol=0.05) or not isclose(x1 - x0, reach, abs_tol=0.05):
            raise ValueError("The skewer mesh must match its cut length")
    axis = stern - d["band_from_stern"]
    print(
        f"Skewers {reach:g} cm: {d['skewer_overhang']:g} cm past the stern, {inside:g} cm inside between the hole and "
        f"the front end, {hole_y - across(axis):.2f} cm closer together at the band on each side"
    )
    return axis, across(axis)


def _band(d, span):
    """Check that the relaxed band is shorter than the span so it stays stretched between the skewer ends."""
    diameter = d["skewer"][1]
    stretched = 2 * span + pi * diameter
    relaxed = 2 * d["band_flat"]
    ratio = stretched / relaxed
    if d["band_flat"] >= span or not 1.3 <= ratio <= 2.5:
        raise ValueError("The band must stretch between the skewers without overstretching")
    print(f"Band span {span:.2f} cm between skewer centres, loop stretched {ratio:.2f} times")


def _lid(d):
    """Check that the folded paddle strip and the bow strip fit side by side on the flat part of the lid."""
    length, width, _ = d["hull"]
    paddle, prow = d["paddle"], d["prow"]
    if 2 * paddle[1] > length or 2 * (prow[1] + prow[2]) > length or paddle[0] + prow[0] > width:
        raise ValueError("The paddle strip and the bow strip must fit on the cut-off lid")
    print(f"Strips use {paddle[0] + prow[0]:g} of the {width:g} cm width of the lid")


def _paddle(d, centre, arm_y, stern, carton):
    """Turn the paddle through half a turn and check every clearance and the depth of the lower blade."""
    width, height = d["paddle"]
    paddle = box("Carton paddle", centre, (d["paddle_thickness"], width, height), carton, 0)
    floor_gap, stern_gap, arm_gap, dip = [], [], [], []
    for angle in range(0, 180, 15):
        paddle.rotation_euler.y = radians(angle)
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
    return paddle


def _finish_paddle(d, centre, turn, tape):
    """Colour the folded half on both faces, seal the open end and wrap tape round the band at the middle line."""
    width, height = d["paddle"]
    orange = material("Orange marker", (0.93, 0.27, 0.04), (30, 30, 30), 0.002, 0.45)
    normal, up = Vector((cos(turn), 0, -sin(turn))), Vector((sin(turn), 0, cos(turn)))
    face = d["paddle_thickness"] / 2
    for side in (-1, 1):
        middle = Vector(centre) + side * (face + 0.006) * normal + height / 4 * up
        box("Coloured half", middle, (0.01, width, height / 2), orange, 0).rotation_euler.y = turn
        over = Vector(centre) + side * (face + d["band_thickness"] + 0.03) * normal
        box("Tape over the band", over, (0.05, width + 0.1, d["belt"]), tape, 0.01).rotation_euler.y = turn
    end = Vector(centre) - (height / 2 - 0.45) * up
    box("Tape over the open end", end, (2 * face + 0.04, width, 1), tape, 0.01).rotation_euler.y = turn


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


def _trim(d, axis_x, front):
    """Estimate how far the overhanging paddle and bow tip the boat from the areas of their strips."""
    length, width, _ = d["hull"]
    sheet = 0.03  # Grams per square centimetre of drink carton, a planning estimate.
    moment = 2 * d["paddle"][0] * d["paddle"][1] * sheet * axis_x
    moment += 2 * (d["prow"][1] + d["prow"][2]) * d["prow"][0] * sheet * (length / 2 + front) / 2
    tilt = degrees(moment * 12 / (width * length**3))
    if abs(tilt) > 1:
        raise ValueError("The boat must float almost level")
    print(f"Estimated tilt {abs(tilt):.2f}° towards the {'stern' if tilt < 0 else 'bow'}")


def assemble() -> None:
    """Float the finished boat in the basin and check the wheel at every angle before saving."""
    d = dimensions()
    length, width, height = d["hull"]
    draft, loaded = d["mass"] / (length * width), (d["mass"] + d["cargo"]) / (length * width)
    bottom = d["water_depth"] - draft
    axis_z = bottom + d["skewer_height"]
    if not d["skewer_height"] + 1 <= d["stern_height"] < height or d["water_depth"] >= d["basin"][2]:
        raise ValueError("Leave at least 1 cm of stern above the holes and keep the water below the basin rim")
    if d["skewer_height"] - loaded - d["skewer"][1] / 2 < d["min_hole_above_water"]:
        raise ValueError("The stern holes must stay above the water, even with the coins on board")
    print(
        f"Estimated draft {draft:.2f} cm, {loaded:.2f} cm with the coins, band {d['skewer_height'] - draft:.2f} cm up"
    )
    _lid(d)
    carton = material("White printed carton", (0.86, 0.87, 0.84), (30, 30, 30), 0.003, 0.42)
    tape = material("Yellow waterproof tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006, 0.4)
    _hull(d, bottom, carton)
    front = _prow(d, bottom, carton, tape)
    axis_x, arm_y = _arms(d, axis_z, tape)
    _band(d, 2 * arm_y)
    _trim(d, axis_x, front)
    centre = (axis_x, 0, axis_z)
    paddle = _paddle(d, centre, arm_y, -length / 2, carton)
    turn = radians(d["render_angle"])
    paddle.rotation_euler.y = turn
    _strands(d, centre, 2 * arm_y, turn)
    _finish_paddle(d, centre, turn, tape)
    cx = (axis_x - d["paddle"][1] / 2 + front) / 2
    if d["basin"][0] / 2 < front - cx + 10:
        raise ValueError("Leave water ahead of and behind the boat")
    _basin(d, cx)
    target = Vector((cx, 0, d["water_depth"]))
    light((cx - 30, -35, 45), target, 21000, 26)
    light((cx + 30, 20, 40), target, 15000, 24)
