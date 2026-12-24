"""Build the Archimedes screw: a bottle wound with clear tubing, resting tilted in a bowl over a catch box.

Purpose: Check the tube length, the windings on the straight bottle wall, the water pockets at the set tilt,
    the inlet dipping and rising each turn, the bottle clearing the bowl rim and the outlet over the box
    through its swing, and the guide triangle showing the same tilt.
Scope: Work in centimetres from the prepared geometry. The tube centreline follows a right-handed helix on the
    bottle wall. The bowl is a frustum, the catch a box and the bottle a solid of revolution. The view freezes the start
    with an empty tube and box. The pocket volume is a static upper bound; it does not simulate flow, the water
    each turn actually scoops, tube kinks or tape hold.
Usage: Run make model archimedes-screw or make render archimedes-screw from the project root.
Outputs: Print measurements and leave the tilted screw in the bowl beside the empty box in the shared studio.
Failure: Reject a tube too short, windings off the straight wall, a tilt with no water pockets, a dry inlet,
    a bottle touching the bowl rim, an outlet missing the box, a guide triangle at another slope or a tray too small.
Used by: The studio for the Archimedes screw card and the chapter preview.
"""

from itertools import pairwise
from math import asin, atan, cos, degrees, pi, radians, sin, sqrt, tan

import bpy
from geometry import mesh_bounds, mesh_object
from liquids import clear_wall, liquid
from mathutils import Vector
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = 64


def _close(label, measured, expected, tolerance=0.05):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _lathe(name, profile, point, finish):
    """Revolve (height, radius) pairs into a mesh; point(h, angle, radius) places each vertex."""
    vertices, rings = [], []
    for h, radius in profile:
        if radius == 0:
            rings.append([len(vertices)])
            vertices.append(tuple(point(h, 0, 0)))
            continue
        rings.append(list(range(len(vertices), len(vertices) + SIDES)))
        vertices += [tuple(point(h, 2 * pi * i / SIDES, radius)) for i in range(SIDES)]
    faces = []
    for low, high in pairwise(rings):
        for i in range(SIDES):
            j = (i + 1) % SIDES
            if len(low) == 1:
                faces.append((low[0], high[i], high[j]))
            elif len(high) == 1:
                faces.append((low[i], low[j], high[0]))
            else:
                faces.append((low[i], low[j], high[j], high[i]))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _upright(x, y, z):
    """Place lathe points around a vertical axis standing at (x, y, z)."""
    return lambda h, a, radius: Vector((x + radius * cos(a), y + radius * sin(a), z + h))


class Frame:
    """Bottle coordinates: s along the axis from the base, phi from the top towards the viewer."""

    def __init__(self, contact, foot, radius, tilt):
        self.u = Vector((cos(tilt), 0, sin(tilt)))
        self.n = Vector((-sin(tilt), 0, cos(tilt)))
        self.w = Vector((0, -1, 0))
        self.base = contact - foot * self.u + radius * self.n

    def at(self, s, phi, radius):
        return self.base + s * self.u + radius * (cos(phi) * self.n + sin(phi) * self.w)


def _pocket(d, tilt):
    """Return the tube length and volume one winding holds below the crest it spills over."""
    radius = d["bottle_radius"] + d["tube_radius"]
    drift, swing = d["pitch"] * sin(tilt) / (2 * pi), radius * cos(tilt)
    if drift >= swing:
        return 0, 0
    steps = 8000
    height = [drift * 4 * pi * i / steps - swing * cos(4 * pi * i / steps) for i in range(steps + 1)]
    lows = [i for i in range(1, steps) if height[i - 1] > height[i] <= height[i + 1]]
    highs = [i for i in range(1, steps) if height[i - 1] < height[i] >= height[i + 1]]
    low_point = next(i for i in lows if any(h < i for h in highs))
    crest = max(h for h in highs if h < low_point)
    end = low_point
    while height[end] < height[crest]:
        end += 1
    length = (end - crest) * 4 * pi / steps * sqrt(radius**2 + (d["pitch"] / (2 * pi)) ** 2)
    return length, length * pi * d["tube_bore"] ** 2


def _tray_bowl_water(d, floor):
    """Stand the bowl with water on the tray and return the bowl centre and inner floor height."""
    fr, tr, h, wall = d["bowl_floor_radius"], d["bowl_top_radius"], d["bowl_height"], d["bowl_wall"]
    centre_x = -tr - wall - d["cup_gap"] / 2
    bowl = material("White moulded bowl", (0.92, 0.94, 0.95), (6, 6, 6), 0.002, 0.32)
    outer, inner = [(0, 0), (0, fr + wall), (h, tr + wall)], [(h, tr), (wall, fr), (wall, 0)]
    _lathe("Bowl", outer + inner, _upright(centre_x, 0, floor), bowl)
    water = material("Bowl water", (0.1, 0.36, 0.42), (1, 1, 2), 0.001, 0.1)
    liquid(water)
    depth = d["water_depth"]
    level = fr + (tr - fr) * depth / (h - wall)
    _lathe(
        "Water",
        [(wall, 0), (wall, fr - 0.02), (wall + depth, level - 0.02), (wall + depth, 0)],
        _upright(centre_x, 0, floor),
        water,
    )
    return centre_x, floor + wall


def _catch(d, floor, rim_x):
    """Stand the empty clear catch box on the tray beside the bowl and return its centre x."""
    length, width, height, wall = d["catch"][0], d["catch"][1], d["catch_height"], 0.25
    centre_x = rim_x + d["cup_gap"] + length / 2
    plastic = material("Clear box", (0.9, 0.95, 1.0), (4, 4, 4), 0.001, 0.05)
    clear_wall(plastic)
    box("Catch floor", (centre_x, 0, floor + wall / 2), (length, width, wall), plastic, 0.1)
    for x, y, sx, sy in (
        (centre_x, (width - wall) / 2, length, wall),
        (centre_x, -(width - wall) / 2, length, wall),
        (centre_x - (length - wall) / 2, 0, wall, width),
        (centre_x + (length - wall) / 2, 0, wall, width),
    ):
        box("Catch wall", (x, y, floor + height / 2), (sx, sy, height), plastic, 0.1)
    return centre_x


def _guide(d, floor, catch_x, tilt):
    """Stand the card triangle behind the box and check that its slope matches the tilt and clears the bottle."""
    length, height = d["guide"]
    slope = atan(height / length)
    if abs(degrees(slope - tilt)) > 1:
        raise ValueError(f"The triangle slopes {degrees(slope):.1f} deg instead of the working tilt")
    if length > d["catch"][0]:
        raise ValueError("The triangle must fit on the long side of the box")
    x, y, thick = catch_x - length / 2, d["catch"][1] / 2, 0.1
    if y < d["bottle_radius"] + 2 * d["tube_radius"] + 0.5:
        raise ValueError("The triangle must stand clear of the turning bottle")
    corners = [(x, floor), (x + length, floor), (x + length, floor + height)]
    vertices = [(cx, side, cz) for side in (y, y + thick) for cx, cz in corners]
    faces = [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]
    mesh_object("Guide triangle", vertices, faces, material("Cream card", (0.98, 0.88, 0.62), (10, 10, 10), 0.003, 0.7))
    print(f"Guide triangle {length:g} x {height:g} cm slopes {degrees(slope):.1f} deg")


def _bottle(d, frame):
    """Revolve the bottle and its cap about the tilted axis."""
    r, nr = d["bottle_radius"], d["neck_radius"]
    neck_end = d["bottle_length"] - d["cap_length"]
    shoulder = [(d["wall_end"] + k, r - (r - nr) * (1 - cos(pi * k / 5)) / 2) for k in range(1, 6)]
    foot = d["foot"]
    profile = [(0, 0), (0, r - foot), (foot, r), (d["wall_end"], r), *shoulder, (neck_end, nr), (neck_end, 0)]
    pet = material("Clear PET", (0.92, 0.97, 1.0), (3, 3, 3), 0.001, 0.05)
    clear_wall(pet)
    body = _lathe("Bottle", profile, frame.at, pet)
    cap = material("Blue cap", (0.05, 0.32, 0.7), (30, 30, 30), 0.003, 0.4)
    cr = d["cap_radius"]
    _lathe("Cap", [(neck_end, 0), (neck_end, cr), (d["bottle_length"], cr), (d["bottle_length"], 0)], frame.at, cap)
    return body


def _tube(d, frame):
    """Wind the tube as a right-handed helix starting and ending at the bottom of the bottle; return its ends."""
    radius = d["bottle_radius"] + d["tube_radius"]
    turn = sqrt((2 * pi * radius) ** 2 + d["pitch"] ** 2)
    helix = d["turns"] * turn
    tail = (d["tube_length"] - helix) / 2
    if not d["tail"] <= tail <= 3 * d["tail"]:
        raise ValueError(f"The cut tube leaves {tail:.2f} cm tails beyond the end dots")
    reach = 2 * pi * tail / turn
    start, end = pi - reach, pi + 2 * pi * d["turns"] + reach
    s0 = d["first_dot"] - d["pitch"] * reach / (2 * pi)
    s1 = d["first_dot"] + d["pitch"] * (d["turns"] + reach / (2 * pi))
    if s0 < d["wall_start"] or s1 > d["wall_end"]:
        raise ValueError("Keep the windings and their taped ends on the straight bottle wall")
    count = 120 * d["turns"] + 1
    curve = bpy.data.curves.new("Clear tube", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["tube_radius"]
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(count - 1)
    points = []
    for i in range(count):
        phi = start + (end - start) * i / (count - 1)
        s = d["first_dot"] + d["pitch"] * (phi - pi) / (2 * pi)
        points.append(frame.at(s, phi, radius))
        path.points[i].co = (*points[-1], 1)
    tube = material("Clear tubing", (0.62, 0.86, 0.9), (20, 20, 20), 0.001, 0.18)
    curve.materials.append(tube)
    bpy.context.collection.objects.link(bpy.data.objects.new("Tube", curve))
    _close("Tube along the bottle", path.calc_length(), d["tube_length"])
    print(
        f"Tube {d['tube_length']:g} cm: {d['turns']} turns of {turn:.2f} cm, tails {tail:.2f} cm, s {s0:.2f}-{s1:.2f} cm"
    )
    return points[0], points[-1], (start, end, s0, s1)


def _tape(d, frame, ends):
    """Lay four long strips along the windings and one short strip over each tube end."""
    yellow = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    over = d["bottle_radius"] + 2 * d["tube_radius"] + 0.03
    middle = (d["first_dot"] + d["first_dot"] + d["turns"] * d["pitch"]) / 2
    strips = [(middle, pi / 4 + k * pi / 2, d["tape_length"]) for k in range(4)]
    strips += [(ends[2] + 1, ends[0] + 0.25, 5), (ends[3] - 1, ends[1] - 0.25, 5)]
    for s, phi, length in strips:
        strip = box("Tape strip", tuple(frame.at(s, phi, over)), (length, d["tape_width"], 0.04), yellow, 0)
        strip.rotation_euler = (phi, -frame_tilt(frame), 0)
    if middle - d["tape_length"] / 2 < d["wall_start"] or middle + d["tape_length"] / 2 > d["wall_end"]:
        raise ValueError("Keep the long tape strips on the straight bottle wall")


def frame_tilt(frame):
    """Recover the tilt angle from the bottle axis."""
    return asin(frame.u.z)


def _checks(d, frame, tilt, bowl_x, inner_floor, cup_x, tray_floor, inlet, outlet_s):
    """Check the inlet, rim, outlet swing and measuring cup and print the measurements."""
    radius, tr = d["bottle_radius"] + d["tube_radius"], d["tube_radius"]
    water = inner_floor + d["water_depth"]
    top_inlet = frame.at(d["first_dot"], 0, radius).z
    if inlet.z > water - tr or top_inlet < water + tr:
        raise ValueError("The lower tube end must dip under the water and rise above it each turn")
    rim_x, rim_z = bowl_x + d["bowl_top_radius"] + d["bowl_wall"], tray_floor + d["bowl_height"]
    outer = radius + tr
    s_rim = (rim_x - frame.base.x - outer * sin(tilt)) / cos(tilt)
    under = frame.at(s_rim, pi, outer).z
    if under < rim_z + d["clearance"]:
        raise ValueError("The wound bottle must pass above the bowl rim")
    top_back = frame.base + (d["bottle_radius"] - d["foot"]) * frame.n
    wall_x = (
        bowl_x
        - d["bowl_floor_radius"]
        - (d["bowl_top_radius"] - d["bowl_floor_radius"])
        * (min(top_back.z - inner_floor, d["bowl_height"]) / d["bowl_height"])
    )
    if top_back.x < wall_x:
        raise ValueError("The bottle base must fit inside the bowl")
    rim = tray_floor + d["catch_height"]
    sweep = radians(d["drip_sweep"])
    end_s = outlet_s
    samples = [frame.at(end_s, pi + sweep * (i / 10 - 1), radius) for i in range(21)]
    margin_x = min(d["catch"][0] / 2 - abs(p.x - cup_x) for p in samples)
    margin_y = min(d["catch"][1] / 2 - abs(p.y) for p in samples)
    drip = min(p.z for p in samples) - tr - rim
    if min(margin_x, margin_y, drip) < d["clearance"]:
        raise ValueError("The upper tube end must stay over the catch box while it swings past the bottom")
    length, volume = _pocket(d, tilt)
    limit = degrees(atan(2 * pi * radius / d["pitch"]))
    if not volume or tan(tilt) * d["pitch"] / (2 * pi * radius) >= 1:
        raise ValueError("The tilt is too steep for the windings to hold water")
    area = pi * (d["cup_radius_bottom"] - 0.1) ** 2
    full = volume * (d["turns_per_test"] - d["turns"]) / area
    if full >= d["cup_height"] - 1:
        raise ValueError("The measuring cup must hold the most water the test could lift")
    print(f"Tilt {degrees(tilt):g} deg, pockets vanish above {limit:.1f} deg")
    print(f"Inlet centre {water - inlet.z:.2f} cm under the water, {top_inlet - water:.2f} cm above it at the top")
    print(f"Wound bottle {under - rim_z:.2f} cm above the bowl rim")
    print(
        f"Outlet over +/-{d['drip_sweep']:g} deg of its swing: {drip:.2f} cm above the box rim, "
        f"{margin_x:.2f} cm and {margin_y:.2f} cm inside its length and width"
    )
    print(f"Lift from water surface to the lowest outlet point {min(p.z for p in samples) - water:.2f} cm")
    print(
        f"Pocket per turn at most {length:.1f} cm of tube, {volume:.2f} ml; full cup depth after the test {full:.2f} cm"
    )


def assemble() -> None:
    """Check the screw at its working tilt in the bowl, then keep the start scene for the opening."""
    d = dimensions()
    tilt = radians(d["tilt"])
    tray_floor = 0.3
    blue = material("Blue plastic tray", (0.13, 0.38, 0.62), (10, 10, 10), 0.002, 0.4)
    bowl_x, inner_floor = _tray_bowl_water(d, tray_floor)
    rim_x = bowl_x + d["bowl_top_radius"] + d["bowl_wall"]
    cup_x = _catch(d, tray_floor, rim_x)
    _guide(d, tray_floor, cup_x, tilt)
    left = bowl_x - d["bowl_top_radius"] - d["bowl_wall"]
    right = cup_x + d["catch"][0] / 2
    tx, ty = d["tray"]
    if right - left > tx - 2 or max(2 * (d["bowl_top_radius"] + d["bowl_wall"]), d["catch"][1]) > ty - 2:
        raise ValueError("The tray must hold the bowl and the catch box")
    centre = (left + right) / 2
    box("Tray floor", (centre, 0, tray_floor / 2), (tx, ty, tray_floor), blue, 0.1)
    for x, y, sx, sy in (
        (centre, ty / 2, tx, 0.4),
        (centre, -ty / 2, tx, 0.4),
        (centre - tx / 2, 0, 0.4, ty),
        (centre + tx / 2, 0, 0.4, ty),
    ):
        box("Tray rim", (x, y, d["tray_rim"] / 2), (sx, sy, d["tray_rim"]), blue, 0.1)
    contact = Vector((bowl_x - d["bowl_floor_radius"] + d["base_from_back"], 0, inner_floor))
    frame = Frame(contact, d["foot"], d["bottle_radius"], tilt)
    body = _bottle(d, frame)
    _close("Bottle base on the bowl floor", mesh_bounds(body)[2][0], inner_floor)
    inlet, _, ends = _tube(d, frame)
    _tape(d, frame, ends)
    _checks(d, frame, tilt, bowl_x, inner_floor, cup_x, tray_floor, inlet, ends[3])
    kitchen_table(64, 44, material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004))
    light((-40, -70, 90), (0, 0, 8), 9000, 50)
    light((50, 30, 80), (0, 0, 6), 5000, 50)
