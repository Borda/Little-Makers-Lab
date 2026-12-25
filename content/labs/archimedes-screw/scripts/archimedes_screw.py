"""Build the Archimedes screw: a bottle wound with clear tubing, cranked in a carton tower over a trough.

Purpose: Find the tilt set by the notch, then check the windings on the straight wall, the water pockets,
    the inlet dipping and rising each turn, the outlet over the trough, the neck in the notch and the swing
    of the crank past the tower.
Scope: Work in centimetres from the prepared geometry. The tube centreline follows a right-handed helix on the
    bottle wall. The bowl is a frustum, the cartons are thin plates and the bottle is a solid of revolution. The view
    freezes the start with an empty tube and trough. The pocket volume is a static upper bound; it does not
    simulate flow, the water each turn scoops, tube kinks, tape hold or the grip of the crank.
Usage: Run make model archimedes-screw or make render archimedes-screw from the project root.
Outputs: Print measurements and leave the tilted screw in its stand in the shared studio.
Failure: Reject a tube too short, windings off the straight wall, a tilt with no water pockets, a dry inlet,
    a bottle touching the bowl rim, an outlet missing the trough, a neck that leaves the notch, a crank that
    hits the tower, tape over a tube mouth or a tray too small.
Used by: The studio for the Archimedes screw card and the chapter preview.
"""

from itertools import pairwise
from math import asin, atan, cos, degrees, hypot, pi, radians, sin, sqrt, tan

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
    surface = _lathe(
        "Water",
        [(wall - 0.05, 0), (wall - 0.05, fr + 0.1), (wall + depth, level + 0.1), (wall + depth, 0)],
        _upright(centre_x, 0, floor),
        water,
    )
    for face in surface.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.9
    return centre_x, floor + wall


def _plate(name, corners, offset, finish):
    """Extrude a flat outline by an offset into a thin plate."""
    count = len(corners)
    vertices = [tuple(Vector(c)) for c in corners] + [tuple(Vector(c) + Vector(offset)) for c in corners]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    return mesh_object(name, vertices, faces, finish)


def _bar(name, centre, along, across, size, finish):
    """Place a straight bar by its centre, two directions and its length, width and thickness."""
    long, wide = along.normalized() * size[0] / 2, across.normalized() * size[1] / 2
    thick = along.cross(across).normalized() * size[2]
    start = centre - thick / 2
    return _plate(name, [start + i * long + j * wide for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], thick, finish)


def _finishes():
    """Return the printed carton outside, its blue band and the water in the tower."""
    card = material("Cream printed carton", (0.94, 0.87, 0.67), (9, 9, 9), 0.003, 0.32)
    band = material("Blue carton print", (0.05, 0.32, 0.7), (9, 9, 9), 0.002, 0.4)
    return card, band


def _trough(d, floor, rim_x):
    """Lay the cut carton beside the bowl and return its centre and far edge."""
    long, deep, height, wall = d["carton"][2], d["carton"][1], d["trough_height"], d["carton_wall"]
    left = rim_x + d["cup_gap"]
    middle = left + deep / 2
    card, band = _finishes()
    box("Trough floor", (middle, 0, floor + wall / 2), (deep, long, wall), card, 0)
    for x in (left + wall / 2, left + deep - wall / 2):
        box("Trough wall", (x, 0, floor + height / 2), (wall, long, height), card, 0)
    for y in (-(long - wall) / 2, (long - wall) / 2):
        box("Trough wall", (middle, y, floor + height / 2), (deep, wall, height), card, 0)
        box("Trough band", (middle, y * 1.002, floor + 2), (deep + 0.02, wall + 0.02, 1.6), band, 0)
    return middle, left + deep


def _tower(d, floor, near):
    """Stand the notched carton behind the trough with its water ballast."""
    wide, deep, high = d["carton"]
    wall, half, low = d["carton_wall"], wide / 2, floor + d["low_wall"]
    top, radius = floor + high, d["notch_width"] / 2
    centre = floor + d["notch_height"] + radius
    if centre > top + radius - 1.5:
        raise ValueError("The notch must hold at least 1.5 cm of the neck")
    card, band = _finishes()
    arc = [
        (near, radius * cos(a), centre + radius * sin(a))
        for a in (-pi * i / 16 for i in range(17))
        if centre + radius * sin(a) < top
    ]
    notch = [(near, arc[0][1], top), *arc, (near, arc[-1][1], top)]
    outline = [(near, -half, floor), (near, half, floor), (near, half, top), *notch, (near, -half, top)]
    _plate("Tower notch wall", outline, (wall, 0, 0), card)
    far = near + deep
    for y, step in ((-half, wall), (half, -wall)):
        side = [(near, y, floor), (far, y, floor), (far, y, low), (near, y, top)]
        _plate("Tower side", side, (0, step, 0), card)
        skin = -0.02 if step > 0 else 0.02
        strip = [(near, y, floor + 2), (far, y, floor + 2), (far, y, floor + 4.5), (near, y, floor + 4.5)]
        _plate("Tower band", strip, (0, skin, 0), band)
    box("Tower low wall", (far - wall / 2, 0, floor + d["low_wall"] / 2), (wall, wide, d["low_wall"]), card, 0)
    box("Tower floor", (near + deep / 2, 0, floor + wall / 2), (deep, wide, wall), card, 0)
    water = material("Tower water", (0.1, 0.36, 0.42), (1, 1, 2), 0.001, 0.1)
    liquid(water)
    depth = d["ballast_depth"]
    inside = (deep - 2 * wall - 0.02, wide - 2 * wall - 0.02, depth)
    box("Ballast", (near + deep / 2, 0, floor + wall + depth / 2), inside, water, 0)
    mass = inside[0] * inside[1] * depth
    print(f"Ballast {mass:.0f} g, sideways push at the notch to tip {mass * 9.81e-3 * half / d['notch_height']:.2f} N")
    return far


def _tilt(d, contact, near, floor):
    """Find the tilt at which the neck rests on the bottom of the notch."""
    low, high = radians(20), radians(50)
    for _ in range(60):
        angle = (low + high) / 2
        frame = Frame(contact, d["foot"], d["bottle_radius"], angle)
        s = (near - frame.base.x - d["neck_radius"] * sin(angle)) / cos(angle)
        if frame.at(s, pi, d["neck_radius"]).z < floor + d["notch_height"]:
            low = angle
        else:
            high = angle
    if not d["shoulder_end"] < s < d["bottle_length"] - d["cap_length"] - d["carton_wall"]:
        raise ValueError(f"The notch must meet the narrow neck, not {s:.2f} cm along the bottle")
    print(
        f"Notch {d['notch_height']:g} cm high meets the neck {s:.2f} cm from the base and sets {degrees(angle):.1f} deg"
    )
    return angle


def _crank(d, frame, near, floor):
    """Clamp two sticks on the cap, join them with a peg and check the full swing past the tower."""
    wood = material("Flat craft sticks", (0.86, 0.68, 0.44), (14, 1, 13), 0.006)
    beech = material("Beech clothes peg", (0.74, 0.48, 0.25), (14, 1, 13), 0.006)
    rubber = material("Red rubber band", (0.72, 0.1, 0.07), (9, 9, 9), 0.004)
    length, width, thick = d["stick"]
    s = d["bottle_length"] - d["cap_length"] / 2
    if width > d["cap_length"]:
        raise ValueError("The sticks must fit on the side of the cap")
    phi = radians(d["crank_angle"])
    out = cos(phi) * frame.n + sin(phi) * frame.w
    side = frame.u.cross(out)
    lean = asin((d["cap_radius"] + thick / 2) / d["crank_radius"])
    reach = length - d["short_end"]
    if not d["crank_radius"] < reach:
        raise ValueError("The peg must bite inside the ends of the sticks")
    hub = frame.at(s, 0, 0)
    tip = hub + d["crank_radius"] * out
    for sign in (1, -1):
        along = cos(lean) * out - sign * sin(lean) * side
        middle = tip + along * (length / 2 - d["short_end"] - d["crank_radius"] * cos(lean))
        _bar("Crank stick", middle + sign * side * 0.02, along, frame.u, (length, width, thick), wood)
    for t in (-d["cap_radius"] - 0.6, d["cap_radius"] + 0.6):
        gap = 2 * (d["crank_radius"] - t) * tan(lean) + 2 * thick
        for k in (-0.22, 0, 0.22):
            for edge in (-1, 1):
                offset = frame.u * (edge * (width / 2 + 0.06) + k * 0.1) + out * (t + k)
                _bar("Rubber band", hub + offset, side, out, (gap, 0.18, 0.12), rubber)
                wrap = side * edge * gap / 2 + out * (t + k)
                _bar("Rubber band", hub + wrap, frame.u, out, (width + 0.2, 0.18, 0.12), rubber)
    peg_long, peg_wide, peg_thick = d["peg"]
    handle = tip + frame.u * (peg_long / 2 - width / 2 - 0.2)
    for sign in (1, -1):
        leg = handle + sign * side * (peg_thick / 4 + 0.08)
        _bar("Peg leg", leg, frame.u, out, (peg_long, peg_wide, peg_thick / 2), beech)
    wide, deep, high = d["carton"]
    gaps = []
    for i in range(72):
        a = 2 * pi * i / 72
        for r in (0.5 * k for k in range(int(2 * reach) + 1)):
            p = frame.at(s - width / 2 - 0.2, a, r)
            if abs(p.y) < wide / 2 + 0.5 and near <= p.x <= near + deep + 1:
                slope = (high - d["low_wall"]) / deep
                edge = floor + high - slope * min(p.x - near, deep)
                gaps.append((p.z - edge) / hypot(1, slope))
    if min(gaps) < d["clearance"]:
        raise ValueError(f"The crank passes only {min(gaps):.2f} cm from the tower")
    print(f"Crank radius {d['crank_radius']:g} cm passes at least {min(gaps):.2f} cm from the tower")


def _bottle(d, frame):
    """Revolve the bottle and its cap about the tilted axis."""
    r, nr = d["bottle_radius"], d["neck_radius"]
    neck_end = d["bottle_length"] - d["cap_length"]
    shoulder = [(d["wall_end"] + k / 4, r - (r - nr) * (1 - cos(pi * k / 20)) / 2) for k in range(1, 21)]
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
    """Lay four strips along the windings, one over each tube end and two closed rings over the strip ends."""
    yellow = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    over = d["bottle_radius"] + 2 * d["tube_radius"] + 0.03
    middle = d["first_dot"] + d["turns"] * d["pitch"] / 2
    strips = [(middle, pi / 4 + k * pi / 2, d["tape_length"]) for k in range(4)]
    strips += [(ends[2] + 1, ends[0] + 0.25, d["start_tape"]), (ends[3] - 1, ends[1] - 0.25, d["start_tape"])]
    for s, phi, length in strips:
        strip = box("Tape strip", tuple(frame.at(s, phi, over)), (length, d["tape_width"], 0.04), yellow, 0)
        strip.rotation_euler = (phi, -frame_tilt(frame), 0)
    half = d["tape_width"] / 2
    for s in d["ring_centres"]:
        if s - half < ends[2] + d["clearance"] and s + half > ends[2]:
            raise ValueError("A tape ring must leave the lower tube mouth free")
        if s + half > ends[3] - d["clearance"] and s - half < ends[3]:
            raise ValueError("A tape ring must leave the upper tube mouth free")
        profile = [(s - half, over + 0.03), (s + half, over + 0.03)]
        _lathe("Tape ring", profile, frame.at, yellow)
    reach = middle - d["tape_length"] / 2, middle + d["tape_length"] / 2
    if abs(reach[0] - (d["ring_centres"][0] - half)) > 0.1 or abs(reach[1] - (d["ring_centres"][1] + half)) > 0.1:
        raise ValueError("The rings must cover the ends of the long strips")
    if d["ring_length"] < 2 * pi * over + 0.5:
        raise ValueError("Each tape ring must close on itself")


def frame_tilt(frame):
    """Recover the tilt angle from the bottle axis."""
    return asin(frame.u.z)


def _checks(d, frame, tilt, bowl_x, inner_floor, trough_x, tray_floor, inlet, outlet_s):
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
    rim = tray_floor + d["trough_height"]
    sweep = radians(d["drip_sweep"])
    end_s = outlet_s
    samples = [frame.at(end_s, pi + sweep * (i / 10 - 1), radius) for i in range(21)]
    margin_x = min(d["carton"][1] / 2 - abs(p.x - trough_x) for p in samples)
    margin_y = min(d["carton"][2] / 2 - abs(p.y) for p in samples)
    drip = min(p.z for p in samples) - tr - rim
    if min(margin_x, margin_y, drip) < d["clearance"]:
        raise ValueError("The upper tube end must stay over the trough while it swings past the bottom")
    length, volume = _pocket(d, tilt)
    limit = degrees(atan(2 * pi * radius / d["pitch"]))
    if not volume or tan(tilt) * d["pitch"] / (2 * pi * radius) >= 1:
        raise ValueError("The tilt is too steep for the windings to hold water")
    area = pi * (d["cup_radius_bottom"] - 0.1) ** 2
    full = volume * (d["turns_per_test"] - d["turns"]) / area
    if full >= d["cup_height"] - 1:
        raise ValueError("The measuring cup must hold the most water the test could lift")
    print(f"Tilt {degrees(tilt):.1f} deg, pockets vanish above {limit:.1f} deg")
    print(f"Inlet centre {water - inlet.z:.2f} cm under the water, {top_inlet - water:.2f} cm above it at the top")
    print(f"Wound bottle {under - rim_z:.2f} cm above the bowl rim")
    print(
        f"Outlet over +/-{d['drip_sweep']:g} deg of its swing: {drip:.2f} cm above the trough rim, "
        f"{margin_x:.2f} cm and {margin_y:.2f} cm inside its width and length"
    )
    print(f"Lift from water surface to the lowest outlet point {min(p.z for p in samples) - water:.2f} cm")
    print(
        f"Pocket per turn at most {length:.1f} cm of tube, {volume:.2f} ml; full cup depth after the test {full:.2f} cm"
    )


def assemble() -> None:
    """Check the cranked screw in its stand, then keep the start scene for the opening."""
    d = dimensions()
    tray_floor = 0.3
    blue = material("Dark teal plastic tray", (0.028, 0.26, 0.25), (7, 7, 7), 0.002, 0.26)
    bowl_x, inner_floor = _tray_bowl_water(d, tray_floor)
    rim_x = bowl_x + d["bowl_top_radius"] + d["bowl_wall"]
    trough_x, trough_edge = _trough(d, tray_floor, rim_x)
    near = trough_edge + d["tower_gap"]
    right = _tower(d, tray_floor, near)
    left = bowl_x - d["bowl_top_radius"] - d["bowl_wall"]
    tx, ty = d["tray"]
    if right - left > tx - 2 or max(2 * (d["bowl_top_radius"] + d["bowl_wall"]), d["carton"][2]) > ty - 2:
        raise ValueError("The tray must hold the bowl, the trough and the tower")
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
    tilt = _tilt(d, contact, near, tray_floor)
    frame = Frame(contact, d["foot"], d["bottle_radius"], tilt)
    body = _bottle(d, frame)
    _close("Bottle base on the bowl floor", mesh_bounds(body)[2][0], inner_floor)
    inlet, _, ends = _tube(d, frame)
    _tape(d, frame, ends)
    _crank(d, frame, near, tray_floor)
    _checks(d, frame, tilt, bowl_x, inner_floor, trough_x, tray_floor, inlet, ends[3])
    print(f"Tray items {right - left:.2f} cm long")
    kitchen_table(68, 46, material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004))
    light((-40, -70, 90), (0, 0, 8), 9000, 50)
    light((50, 30, 80), (0, 0, 6), 5000, 50)
