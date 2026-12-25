"""Check the two-joint card excavator and assemble its opening scene.

Purpose: Find both joint angles at every control mark and check reach, stroke and clearance.
Scope: Rigid planar linkage with ideal liquid displacement, without weight, friction or rolling.
Usage: Run make model two-joint-excavator or make render two-joint-excavator.
Outputs: Log angles, plunger positions and gaps, then show the model ready to load.
Failure: Raise ValueError on a blocked part, a plunger outside its stroke or a dish that does not fit.
Used by: The shared Blender studio.
"""

from math import atan2, cos, degrees, pi, radians, sin

import bpy
from liquids import clear_wall
from mathutils import Vector
from studio import box, dimensions, light, material


def _turn(x, z, angle):
    return Vector((x * cos(angle) - z * sin(angle), 0, x * sin(angle) + z * cos(angle)))


class _Linkage:
    """Solve the two joints from the length of each cylinder."""

    def __init__(self, d: dict) -> None:
        self.d = d
        front = d["hinge"][0]
        self.front = front
        self.hinge = Vector((0, 0, d["hinge"][1]))
        self.mount = Vector((front - d["cylinder_pin"][0], 0, d["cylinder_pin"][1]))
        first, *others = d["boom_holes"]
        self.pin_a, self.pin_b, self.reach = (hole - first for hole in others)
        self.low, self.high = d["lever_holes"]
        self.boom_down = -atan2(self.hinge.z - self.low, (self.reach**2 - (self.hinge.z - self.low) ** 2) ** 0.5)
        self.area = pi * (d["bore"] / 2) ** 2
        self.start_a = self.length_a(self.boom_down)
        self.start_b = self.length_b(-self.boom_down)
        neck = d["clamp_neck"] + d["clamp_card"]
        self.barrel_axis = neck + d["barrel_radius"]
        self.stem_axis = neck + d["stem_radius"]

    def boom_point(self, along, boom):
        return self.hinge + _turn(along, 0, boom)

    def length_a(self, boom):
        return (self.boom_point(self.pin_a, boom) - self.mount).length

    def length_b(self, curl):
        """Measure cylinder B along the boom, where curl is the floor angle relative to the boom."""
        return (Vector((self.reach - self.pin_b, 0, 0)) + _turn(0, self.high - self.low, curl)).length

    def _solve(self, measure, target, low, high):
        for _ in range(60):
            middle = (low + high) / 2
            if (measure(middle) < target) == (measure(low) < measure(high)):
                low = middle
            else:
                high = middle
        return low

    def boom(self, pressed):
        return self._solve(self.length_a, self.start_a + pressed / self.area, self.boom_down, radians(40))

    def curl(self, pressed):
        return self._solve(self.length_b, self.start_b + pressed / self.area, -self.boom_down, radians(-60))

    def bucket_point(self, x, z, boom, curl):
        """Place a point given from the lower back corner of the bucket floor.

        The lever ends flush with it.
        """
        return self.boom_point(self.reach, boom) + _turn(x + self.d["lever"][1] / 2, z - self.low, boom + curl)


def _segment_gap(point, start, end):
    along = (end - start).normalized()
    normal = Vector((-along.z, 0, along.x))
    return (point - start).dot(along), (point - start).dot(normal)


def _check_clamps(link: _Linkage) -> None:
    """Check the strip length, the room for the rubber band and the boom under barrel B."""
    d = link.d
    strip, _ = d["clamp"]
    legs = 2 * (d["clamp_hole"] + d["clamp_neck"])
    for name, radius in (("barrel", d["barrel_radius"]), ("stem", d["stem_radius"])):
        needed = legs + 2 * pi * (radius + d["clamp_card"] / 2)
        print(f"Clamp round the {name} takes {needed:.1f} cm of the {strip:g} cm strip.")
        if needed > strip:
            raise ValueError(f"The strip does not reach round the {name}.")
    room = d["clamp_neck"] - d["boom"][1] / 2
    start = Vector((link.reach - link.pin_b, 0, 0)) + _turn(0, link.high - link.low, -link.boom_down)
    slope = atan2(start.z, start.x)
    shoulder = d["nozzle_to_pin"] - 0.9
    above = d["clamp_neck"] * cos(slope) - shoulder * sin(slope) - d["boom"][1] / 2
    print(f"Rubber band has {room:.2f} cm above the boom. Barrel B clears the boom by {above:.2f} cm.")
    if room < d["band"] or above < 0.1:
        raise ValueError("The rubber band or barrel B rubs on the boom.")
    side, thick = d["spacer"]
    low = -(d["clamp_card"] + d["barrel_radius"])
    top = -(d["card"] + thick + d["clamp_card"] + d["stem_radius"])
    share = (d["nozzle_to_wing"] - d["nozzle_to_pin"]) / link.start_a
    front = -d["card"] - (low + (top - low) * share + d["barrel_radius"])
    beside = link.pin_b - link.pin_a - side / 2 - d["clamp"][1] / 2
    print(f"Barrel A runs {front:.2f} cm in front of the boom. Its squares end {beside:.2f} cm from clamp B.")
    if front < 0.05 or beside < 0.1:
        raise ValueError("Barrel A or its squares hit the boom or clamp B.")
    flap = d["box"][1] / 2
    height, depth = d["cab"][2], d["cab"][1]
    if height > flap or d["box"][1] - depth < depth:
        raise ValueError("The box flaps are too small for the cab and its roof.")


def _check(link: _Linkage) -> None:
    d = link.d
    depth, _ = d["bucket"]
    back, mouth = d["bucket_walls"]
    wing = d["nozzle_to_wing"] - d["nozzle_to_pin"]
    pad = wing + d["shaft_exposed"] + d["cylinder_ml"][0] / link.area
    half = d["clamp"][1] / 2
    for name, length in (("A", link.start_a), ("B", link.start_b)):
        print(
            f"Cylinder {name} starts {length:.2f} cm between pins. Stem clamp may sit {wing + half:.2f}–{pad - half:.2f} cm."
        )
        if not wing + half < length < pad - half:
            raise ValueError(f"The stem clamp of cylinder {name} misses the plunger stem.")
    if not all(0 < amount < 10 for amount in (*d["control_ml"], *d["cylinder_ml"])):
        raise ValueError("A plunger leaves its barrel.")
    _check_clamps(link)
    full = d["control_ml"][0]
    lowest = 9.0
    clearance = 9.0
    steps = range(41)
    travel = full - d["control_ml"][-1]
    for i in steps:
        for j in steps:
            boom, curl = link.boom(travel * i / 40), link.curl(travel * j / 40)
            corners = [(-depth, 0), (0, 0), (-depth, mouth), (0, back)]
            points = [link.bucket_point(x, z, boom, curl) for x, z in corners]
            lowest = min(lowest, *(p.z for p in points))
            start = link.boom_point(link.pin_b, boom)
            end = link.bucket_point(-d["lever"][1] / 2, link.high, boom, curl)
            for k in range(11):
                x = -depth * k / 10
                z = back + (mouth - back) * k / 10
                along, normal = _segment_gap(link.bucket_point(x, z, boom, curl), start, end)
                if -d["nozzle_to_pin"] < along < wing:
                    clearance = min(clearance, d["clamp_neck"] - normal)
    print(
        f"Lowest rigid bucket point {lowest:.2f} cm, taken up by the card and pin play; closest wall to barrel B {clearance:.2f} cm."
    )
    if lowest < -0.2 or clearance < 0.05:
        raise ValueError("The bucket hits the tray or barrel B.")
    boom_end = link.low - d["boom"][1] / 2
    if boom_end <= 0:
        raise ValueError("The rounded end of the boom scrapes the tray.")
    for ml in d["control_ml"]:
        boom, curled = link.boom(full - ml), link.curl(travel)
        open_floor, closed_floor = degrees(boom + link.curl(0)), degrees(boom + curled)
        lip = link.bucket_point(-depth, 0, boom, link.curl(0))
        print(
            f"A at {ml} ml: boom {degrees(boom):+.0f}°, floor {open_floor:+.0f}° open and {closed_floor:+.0f}° curled, lip {lip.z:.1f} cm high."
        )
        if closed_floor > -8:
            raise ValueError("The curled bucket does not hold the balls.")
    _, dish_width, dish_height = d["dish"]
    room = lip.z - dish_height
    print(
        f"Boom end clears the tray by {boom_end:.2f} cm. Dish slides under the raised lip with {room:.1f} cm to spare."
    )
    if room < 1 or not d["dish"][0] / 2 < lip.x - link.front:
        raise ValueError("The dish does not fit under the raised mouth.")
    if d["ball_diameter"] * 2 >= d["bucket"][1] or dish_width <= d["bucket"][1]:
        raise ValueError("Three balls or the dish do not fit the bucket.")


def _solid(name, outline, near, far, finish, bevel=0.03):
    """Extrude a side outline from the near to the far side."""
    count = len(outline)
    points = [(x, y, z) for y in (near, far) for x, z in outline]
    faces = [list(range(count)), list(range(2 * count - 1, count - 1, -1))]
    faces += [[i, i + count, (i + 1) % count + count, (i + 1) % count] for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    if bevel:
        edge = obj.modifiers.new("Rounded edges", "BEVEL")
        edge.width = bevel
        edge.segments = 3
    return obj


def _strip(start, end, half, before, after):
    """Outline a rounded strip that reaches past two holes."""
    along = (end - start).normalized()
    base = atan2(along.z, along.x)
    points = []
    for centre, reach, first in ((end, after, -90), (start, before, 90)):
        middle = centre + along * (reach if centre is end else -reach)
        for i in range(13):
            angle = base + radians(first + 15 * i)
            points.append((middle.x + half * cos(angle), middle.z + half * sin(angle)))
    return points


def _rod(name, start, end, radius, finish):
    delta = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=delta.length, location=(end + start) / 2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)
    bpy.ops.object.shade_smooth()
    return obj


def _ribbon(name, points, along, width, thickness, finish):
    """Bend a strip of card along a line of points and give it a width along the syringe."""
    side = along * (width / 2)
    vertices = [tuple(p + s) for p in points for s in (-side, side)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(points) - 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    card = obj.modifiers.new("Card", "SOLIDIFY")
    card.thickness = thickness
    card.offset = 0


def _clamp(d, pin, along, up, radius, legs, finishes):
    """Fold one strip round a syringe.

    legs holds the depth of the straight leg and of the leg that comes back to the pin.
    """
    card, elastic = finishes
    straight, returning = legs
    side = 1 if returning < straight else -1
    centre = straight - side * (radius + d["clamp_card"] / 2)
    axis = d["clamp_neck"] + d["clamp_card"] + radius
    ring = radius + d["clamp_card"] / 2
    low = -d["clamp_hole"]

    def point(height, depth):
        return pin + up * height + Vector((0, depth, 0))

    points = [point(low, straight), point(axis, straight)]
    points += [point(axis + ring * sin(radians(a)), centre + side * ring * cos(radians(a))) for a in range(10, 261, 10)]
    near = centre + side * ring * cos(radians(260))
    bend = 1 if abs(returning - straight) > 0.2 else 0.4
    points += [point(d["clamp_neck"] - 0.1, near * (1 - bend) + returning * bend)]
    points += [point(d["clamp_neck"] - 0.7, returning), point(low, returning)]
    _ribbon("Kraft card clamp", points, along, d["clamp"][1], d["clamp_card"], card)
    middle = (straight + returning) / 2
    deep = abs(straight - returning) + 0.3
    band = box("Coral rubber band", tuple(point(d["clamp_neck"] - 0.28, middle)), (1.36, deep, 0.34), elastic, 0.12)
    band.rotation_euler.y = -atan2(along.z, along.x)


def _syringe(d, nozzle, along, amount, finishes):
    """Draw one syringe from the end of its nozzle and return nothing."""
    clear, water, rubber, stem = finishes
    area = pi * (d["bore"] / 2) ** 2
    shoulder = nozzle + along * 0.9
    wing = nozzle + along * d["nozzle_to_wing"]
    seal = shoulder + along * (0.1 + amount / area)
    pad = wing + along * (d["shaft_exposed"] + amount / area)
    _rod("Nozzle", nozzle, shoulder, 0.22, clear)
    _rod("Water", shoulder, seal, 0.72, water)
    _rod("Rubber seal", seal, seal + along * 0.4, 0.74, rubber)
    _rod("Clear barrel", shoulder, wing, d["barrel_radius"], clear)
    _rod("Plunger stem", seal + along * 0.4, pad, 0.42, stem)
    _rod("Thumb pad", pad - along * 0.2, pad, 0.95, stem)
    flange = box("Finger wing", tuple(wing), (0.2, 1.7, 2 * d["finger_wing"]), stem, 0.05)
    flange.rotation_euler.y = -atan2(along.z, along.x)


def assemble() -> None:
    """Check every control mark and show the excavator before loading."""
    d = dimensions()
    link = _Linkage(d)
    _check(link)

    kraft = material("Corrugated kraft", (0.62, 0.36, 0.16), (12, 12, 12), 0.012)
    golden = material("Golden card", (0.90, 0.56, 0.10), (12, 12, 12), 0.012)
    red_card = material("Coral card", (0.85, 0.24, 0.13), (12, 12, 12), 0.012)
    paper = material("Crumpled paper", (0.93, 0.90, 0.80), (9, 9, 9), 0.04)
    dark = material("Black ink", (0.05, 0.09, 0.12), (1, 1, 1), 0)
    sky = material("Blue ink", (0.30, 0.58, 0.78), (1, 1, 1), 0)
    metal = material("Slate metal tray", (0.33, 0.42, 0.47), (1, 1, 1), 0, 0.35)
    brass = material("Brass pin", (0.75, 0.55, 0.20), (1, 1, 1), 0, 0.3)
    coral = material("Coral plastic dish", (0.80, 0.22, 0.10), (1, 1, 1), 0, 0.35)
    tape = material("Yellow tape", (0.95, 0.75, 0.15), (1, 1, 1), 0, 0.5)
    clear = material("Clear plastic", (0.80, 0.90, 0.95), (1, 1, 1), 0)
    clear_wall(clear)
    rubber = material("Black rubber", (0.03, 0.03, 0.04), (1, 1, 1), 0)
    stem = material("White plastic", (0.82, 0.86, 0.88), (1, 1, 1), 0, 0.4)
    inks = {
        "A": material("Blue plastic water", (0.20, 0.52, 0.80), (1, 1, 1), 0, 0.3),
        "B": material("Blue plastic water", (0.20, 0.52, 0.80), (1, 1, 1), 0, 0.3),
    }
    bench = material("Light wood tabletop", (0.60, 0.47, 0.33), (3, 0.4, 3), 0.004)

    length, width, height = d["box"]
    front, t = link.front, d["card"]
    tray_length, tray_width = d["tray"]
    box("Table", (0, 0, -1.4), (150, 130, 1.6), bench, 0.05)
    middle = 5.0
    box("Metal tray", (middle, 3, -0.3), (tray_length, tray_width, 0.5), metal, 0.2)
    for x in (middle - tray_length / 2, middle + tray_length / 2):
        box("Metal tray rim", (x, 3, 0.1), (0.4, tray_width, 1.2), metal, 0.15)
    for y in (3 - tray_width / 2, 3 + tray_width / 2):
        box("Metal tray rim", (middle, y, 0.1), (tray_length, 0.4, 1.2), metal, 0.15)
    # The near side of the box lies at y = 0 and the near side of the picture is negative.
    box("Kraft box", (front - length / 2, t + width / 2, height / 2), (length, width, height), kraft, 0.12)
    plate_width, plate_height = d["plate"]
    plate = [(front - plate_width, 0), (front, 0), (front, plate_height), (front - plate_width, plate_height)]
    _solid("Coral card plate", plate, 0, t, red_card)
    left = front - length
    track = _strip(Vector((left + 1.9, 0, 1.5)), Vector((front - plate_width - 1.7, 0, 1.5)), 1.1, 0, 0)
    _solid("Black ink track", track, t - 0.012, t + 0.01, dark, 0)
    for i in range(4):
        x = left + 2.1 + i * 2.2
        _rod("Blue ink wheel", Vector((x, t - 0.02, 1.5)), Vector((x, t, 1.5)), 0.55, sky)
    # The cab is cut from the near and the rear flap. Its roof is the piece left over from the rear flap.
    base, cab_depth, cab_height, top = d["cab"]
    ceiling = height + cab_height
    side_wall = [(left, height), (left + base, height), (left + top, ceiling), (left, ceiling)]
    _solid("Kraft cab side", side_wall, t, 2 * t, kraft)
    pane = [(left + 1, height + 1.6), (left + base - 1.1, height + 1.6), (left + top - 0.7, ceiling - 0.8)]
    _solid("Blue ink window", [*pane, (left + 1, ceiling - 0.8)], t - 0.02, t, sky, 0)
    wall = (left + t / 2, t + cab_depth / 2, height + cab_height / 2)
    box("Kraft cab wall", wall, (t, cab_depth, cab_height), kraft, 0.03)
    roof = (cab_height, width - cab_depth)
    box("Kraft cab roof", (left + roof[0] / 2, t + roof[1] / 2, ceiling + t / 2), (*roof, t), kraft, 0.03)

    boom, curl = link.boom_down, link.curl(0)
    joint = link.boom_point(link.reach, boom)
    half = d["boom"][1] / 2
    _solid("Golden card boom", _strip(link.hinge, joint, half, 0, 0), -t, 0, golden)
    side, thick = d["spacer"]
    spot = link.boom_point(link.pin_a, boom) - Vector((0, t + thick / 2, 0))
    box("Coral card squares", tuple(spot), (side, thick, side), red_card, 0.02).rotation_euler.y = -boom
    rear = link.bucket_point(0, 0, boom, curl).x
    lever_half = d["lever"][1] / 2
    lever = _strip(Vector((rear - lever_half, 0, 0)), Vector((rear - lever_half, 0, link.high)), lever_half, 0, 0)
    lever = [*lever[:13], (rear - 2 * lever_half, 0), (rear, 0)]
    _solid("Coral card lever", lever, 0, t, red_card)
    depth, bucket_width = d["bucket"]
    back, mouth = d["bucket_walls"]
    thin = 0.06
    side = [(rear - depth, 0), (rear, 0), (rear, back), (rear - depth, mouth)]
    for y in (t, t + bucket_width - thin):
        _solid("Golden card wall", side, y, y + thin, golden, 0)
    centre_y = t + bucket_width / 2
    box("Golden card floor", (rear - depth / 2, centre_y, 0.03), (depth, bucket_width, thin), golden, 0)
    box("Golden card back", (rear, centre_y, back / 2), (thin, bucket_width, back), golden, 0)

    controls = {"A": Vector((-9.5, -7.5, 0.95)), "B": Vector((7.0, -7.5, 0.95))}
    card = d["clamp_card"]
    elastic = material("Coral rubber", (0.80, 0.16, 0.10), (1, 1, 1), 0, 0.6)
    # A keeps both legs of a clamp in front of the plate or the boom. B holds the boom and the lever between its legs.
    pairs = {
        "A": (link.mount, link.boom_point(link.pin_a, boom), (0, -t - thick)),
        "B": (link.boom_point(link.pin_b, boom), link.bucket_point(-lever_half, link.high, boom, curl), (-t, 0)),
    }
    for mark, (start, end, faces) in pairs.items():
        along = (end - start).normalized()
        up = Vector((-along.z, 0, along.x))
        spots = []
        for pin, radius, face in zip((start, end), (d["barrel_radius"], d["stem_radius"]), faces):
            if mark == "A":
                legs = (face - card / 2, face - card * 1.6)
                depth_y = legs[0] - radius - card / 2
            else:
                legs = (face - card / 2, face + t + card / 2)
                depth_y = legs[0] + radius + card / 2
            axis = link.barrel_axis if pin is start else link.stem_axis
            spots.append(pin + up * axis + Vector((0, depth_y, 0)))
            _clamp(d, pin, along, up, radius, legs, (kraft, elastic))
            head = min(legs) - card / 2
            _rod("Brass pin head", pin + Vector((0, head - 0.09, 0)), pin + Vector((0, head, 0)), 0.36, brass)
        line = (spots[1] - spots[0]).normalized()
        nozzle = spots[0] - line * d["nozzle_to_pin"]
        _syringe(d, nozzle, line, d["cylinder_ml"][0], (clear, inks[mark], rubber, stem))
        hand = controls[mark]
        _syringe(d, hand, Vector((1, 0, 0)), d["control_ml"][0], (clear, inks[mark], rubber, stem))
        flag = hand + Vector((d["nozzle_to_wing"] + 2.2, -0.2, 0.55))
        box("Yellow tape flag", tuple(flag), (1.9, 2.6, 0.06), tape, 0.02)
        bpy.ops.object.text_add(location=flag + Vector((0, 0, 0.05)))
        letter = bpy.context.object
        letter.name = "Black ink letter"
        letter.data.body = mark
        letter.data.size = 2.4
        letter.data.align_x = letter.data.align_y = "CENTER"
        letter.data.offset = 0.03
        letter.data.materials.append(dark)
        route = bpy.data.curves.new("Clear tube " + mark, "CURVE")
        route.dimensions = "3D"
        route.bevel_depth = 0.27
        spline = route.splines.new("BEZIER")
        bends = {
            "A": [Vector((-9, -4, 1.2)), Vector((-13, -6, 0.8))],
            "B": [Vector((2.7, 0.6, 3.6)), Vector((2.6, -4, 0.8)), Vector((3.4, -7, 0.8))],
        }
        points = [nozzle, nozzle - along * 1.5, *bends[mark], hand - Vector((1.2, 0, 0)), hand]
        spline.bezier_points.add(len(points) - 1)
        for point, position in zip(spline.bezier_points, points):
            point.co = position
            point.handle_left_type = point.handle_right_type = "AUTO"
        route.materials.append(inks[mark])
        bpy.context.collection.objects.link(bpy.data.objects.new("Hose " + mark, route))
    for pin in (link.hinge, joint):
        _rod("Brass pin head", pin - Vector((0, t + 0.09, 0)), pin - Vector((0, t, 0)), 0.36, brass)

    radius = d["ball_diameter"] / 2
    for x, y in ((3.0, 2.2), (4.2, 4.0), (2.8, 5.4)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=radius, location=(x, y, radius - 0.05))
        ball = bpy.context.object
        ball.name = "Crumpled paper ball"
        for vertex in ball.data.vertices:
            q = vertex.co * 3.1 + Vector((x, y, 0))
            vertex.co *= 1 - 0.07 * abs(sin(q.x + 2 * q.y) * cos(1.7 * q.z + q.x))
        bpy.context.object.data.materials.append(paper)
    dish_length, dish_width, dish_height = d["dish"]
    dish_x, dish_y = 19.6, 8.0
    box("Coral plastic dish floor", (dish_x, dish_y, 0.12), (dish_length, dish_width, 0.24), coral, 0.05)
    for sign in (-1, 1):
        box(
            "Coral plastic dish side",
            (dish_x, dish_y + sign * dish_width / 2, dish_height / 2),
            (dish_length, 0.2, dish_height),
            coral,
            0.05,
        )
        box(
            "Coral plastic dish end",
            (dish_x + sign * dish_length / 2, dish_y, dish_height / 2),
            (0.2, dish_width, dish_height),
            coral,
            0.05,
        )
    light((-20, -26, 40), (0, 0, 6), 12000, 25)
    light((22, 12, 33), (0, 0, 5), 7500, 21)
