"""Check the punched-strip card excavator and assemble its opening scene.

Purpose: Find both joint angles at each control mark, then play both strips and check the reader.
Scope: Rigid planar linkage with ideal liquid displacement, without weight, friction or rolling.
Usage: Run make model replaying-excavator or make render replaying-excavator.
Outputs: Log angles, plunger positions, gaps and the emptying row, then show the loaded model.
Failure: Raise ValueError on a blocked part, a plunger outside its stroke or a strip that does not fit.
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


def _check(link: _Linkage) -> None:
    d = link.d
    depth, _ = d["bucket"]
    back, mouth = d["bucket_walls"]
    wing = d["nozzle_to_wing"] - d["nozzle_to_pin"]
    pad = wing + d["shaft_exposed"] + d["cylinder_ml"][0] / link.area
    half_tab = d["tab"][1] / 2
    for name, length in (("A", link.start_a), ("B", link.start_b)):
        print(
            f"Cylinder {name} starts {length:.2f} cm between pins. Stem tab may sit {wing + half_tab:.2f}–{pad - half_tab:.2f} cm."
        )
        if not wing + half_tab < length < pad - half_tab:
            raise ValueError(f"The stem tab of cylinder {name} misses the plunger stem.")
    if not all(0 < amount < 10 for amount in (*d["control_ml"], *d["cylinder_ml"])):
        raise ValueError("A plunger leaves its barrel.")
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
                    clearance = min(clearance, d["tab_axis"] - d["barrel_radius"] - normal)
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
    room = lip.z - d["ball_diameter"]
    print(f"Boom end clears the tray by {boom_end:.2f} cm. The ball falls out {lip.z:.1f} cm above the tray.")
    if room < 1 or d["ball_diameter"] >= d["bucket"][1]:
        raise ValueError("The ball cannot leave the raised bucket freely.")


def _emptying_row(link: _Linkage, rows: list[str]) -> int:
    """Play a strip, A before B in each row, and return the first row that tips the mouth down."""
    travel = link.d["control_ml"][0] - link.d["control_ml"][-1]
    pressed = {"A": 0, "B": 0}
    for number, holes in enumerate(rows, 1):
        for mark in "AB":
            pressed[mark] = travel if mark in holes else 0
            if degrees(link.boom(pressed["A"]) + link.curl(pressed["B"])) > 10:
                return number
    raise ValueError("The strip never empties the bucket.")


def _check_reader(link: _Linkage) -> None:
    d = link.d
    width, length = d["strip"]
    first, pitch = d["strip_rows"]
    base_width, base_height = d["reader"]
    channel = base_width - 2 * d["rail"]
    window = base_height - 2 * d["cover"]
    hole = d["punch_hole"]
    print(
        f"Reader channel {channel:.1f} cm for a {width:.1f} cm strip. Window {window:.1f} cm for rows {pitch:.1f} cm apart."
    )
    if not 0.1 <= channel - width <= 0.4:
        raise ValueError("The strip jams or slips sideways in the reader.")
    if not hole < window < 2 * pitch - window - hole:
        raise ValueError("The window shows holes from two rows.")
    if first + 3 * pitch + base_height / 2 > length:
        raise ValueError("The strip leaves the reader before row 4.")
    emptying = {name: _emptying_row(link, rows) for name, rows in d["punches"].items()}
    print("Emptying row: " + ", ".join(f"strip {name} row {row}" for name, row in emptying.items()))
    if len(set(emptying.values())) != len(emptying):
        raise ValueError("Both strips empty the bucket in the same row.")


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


def _reader(d, centre, finishes) -> None:
    """Lay the reader flat on the table with row 1 of strip I in its window."""
    kraft, white_card, teal, dark = finishes
    base_width, base_height = d["reader"]
    width, length = d["strip"]
    first, pitch = d["strip_rows"]

    def part(name, x, y, z, size, finish):
        box(name, tuple(centre + Vector((x, y, z))), size, finish, 0.02)

    part("Kraft reader base", 0, 0, 0.15, (base_width, base_height, 0.3), kraft)
    for side in (-1, 1):
        part("Kraft rail", side * (base_width - d["rail"]) / 2, 0, 0.45, (d["rail"], base_height, 0.3), kraft)
        y = side * (base_height - d["cover"]) / 2
        part("Teal card cover", 0, y, 0.63, (base_width, d["cover"], 0.06), teal)
    part("White card strip", 0, first - length / 2, 0.36, (width, length, 0.06), white_card)
    for number, holes in enumerate(d["punches"]["I"]):
        for mark, side in (("A", -1), ("B", 1)):
            if mark in holes:
                spot = centre + Vector((side * (width / 2 - d["punch_inset"]), -number * pitch, 0.395))
                _rod("Black shade in a punched hole", spot, spot + Vector((0, 0, 0.012)), d["punch_hole"] / 2, dark)


def assemble() -> None:
    """Check every control mark and show the excavator before loading."""
    d = dimensions()
    link = _Linkage(d)
    _check(link)
    _check_reader(link)

    kraft = material("Corrugated kraft", (0.62, 0.36, 0.16), (12, 12, 12), 0.012)
    golden = material("Golden card", (0.90, 0.56, 0.10), (12, 12, 12), 0.012)
    red_card = material("Coral card", (0.85, 0.24, 0.13), (12, 12, 12), 0.012)
    paper = material("Crumpled paper", (0.93, 0.90, 0.80), (9, 9, 9), 0.04)
    dark = material("Black ink", (0.05, 0.09, 0.12), (1, 1, 1), 0)
    sky = material("Blue ink", (0.30, 0.58, 0.78), (1, 1, 1), 0)
    metal = material("Slate metal tray", (0.33, 0.42, 0.47), (1, 1, 1), 0, 0.35)
    brass = material("Brass pin", (0.75, 0.55, 0.20), (1, 1, 1), 0, 0.3)
    teal = material("Teal card", (0.27, 0.61, 0.56), (12, 12, 12), 0.012)
    white_card = material("White card strip", (0.93, 0.91, 0.84), (12, 12, 12), 0.012)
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
    middle = 3.2
    box("Metal tray", (middle, 3, -0.3), (tray_length, tray_width, 0.5), metal, 0.2)
    for x in (middle - tray_length / 2, middle + tray_length / 2):
        box("Metal tray rim", (x, 3, 0.1), (0.4, tray_width, 1.2), metal, 0.15)
    for y in (3 - tray_width / 2, 3 + tray_width / 2):
        box("Metal tray rim", (middle, y, 0.1), (tray_length, 0.4, 1.2), metal, 0.15)
    # The near side of the box lies at y = 0 and the near side of the picture is negative.
    box("Kraft box", (front - length / 2, width / 2, height / 2), (length, width, height), kraft, 0.12)
    track = _strip(Vector((front - length + 2.2, 0, 1.5)), Vector((front - 4.6, 0, 1.5)), 1.1, 0, 0)
    _solid("Black ink track", track, -0.012, 0.01, dark, 0)
    for i in range(4):
        x = front - length + 2.6 + i * 2.05
        _rod("Blue ink wheel", Vector((x, -0.02, 1.5)), Vector((x, 0, 1.5)), 0.55, sky)
    cab = [(-9.6, 5.2), (-5.4, 5.2), (-5.4, 7.2), (-6.4, 9.2), (-9.6, 9.2)]
    _solid("Black ink cab", cab, -0.012, 0.01, dark, 0)
    _solid("Blue ink window", [(-9.1, 6.9), (-5.9, 6.9), (-6.7, 8.8), (-9.1, 8.8)], -0.02, 0, sky, 0)

    boom, curl = link.boom_down, link.curl(0)
    joint = link.boom_point(link.reach, boom)
    half = d["boom"][1] / 2
    _solid("Golden card boom", _strip(link.hinge, joint, half, 0, 0), -t, 0, golden)
    rear = link.bucket_point(0, 0, boom, curl).x
    _solid("Coral card lever", [(rear - 1.4, 0), (rear, 0), (rear, 5), (rear - 1.4, 5)], 0, t, red_card)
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
    pairs = {
        "A": (link.mount, link.boom_point(link.pin_a, boom), -t - d["barrel_radius"], -t),
        "B": (
            link.boom_point(link.pin_b, boom),
            link.bucket_point(-d["lever"][1] / 2, link.high, boom, curl),
            d["barrel_radius"] + t,
            0,
        ),
    }
    for mark, (start, end, depth_y, tab_y) in pairs.items():
        along = (end - start).normalized()
        up = Vector((-along.z, 0, along.x))
        aside = Vector((0, depth_y, 0))
        nozzle = start - along * d["nozzle_to_pin"] + up * d["tab_axis"] + aside
        _syringe(d, nozzle, along, d["cylinder_ml"][0], (clear, inks[mark], rubber, stem))
        for pin in (start, end):
            reach = d["tab"][0] - 2 * d["tab_hole"]
            outline = _strip(pin, pin + up * reach, d["tab_hole"], 0, 0)
            _solid("Kraft tab", outline, tab_y, tab_y + t, kraft)
            face = Vector((0, tab_y - 0.02 if mark == "A" else -t, 0))
            _rod("Brass pin head", pin + face - Vector((0, 0.09, 0)), pin + face, 0.36, brass)
            wrap = pin + up * d["tab_axis"] + aside
            _rod(
                "Tape band",
                wrap - along * 0.45,
                wrap + along * 0.45,
                d["barrel_radius"] + 0.05 if pin is start else 0.62,
                tape,
            )
        hand = controls[mark]
        _syringe(d, hand, Vector((1, 0, 0)), d["control_ml"][0], (clear, inks[mark], rubber, stem))
        box("Tape band", tuple(hand + Vector((1.7, 0, 0.0))), (0.95, 1.8, 1.8), tape, 0.1)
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
    x, y, z = rear - 1.15, centre_y, radius + 0.05
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=radius, location=(x, y, z))
    ball = bpy.context.object
    ball.name = "Crumpled paper ball"
    for vertex in ball.data.vertices:
        q = vertex.co * 3.1
        vertex.co *= 1 - 0.07 * abs(sin(q.x + 2 * q.y) * cos(1.7 * q.z + q.x))
    ball.data.materials.append(paper)
    _reader(d, Vector((28.4, -1.0, -0.6)), (kraft, white_card, teal, dark))
    light((-20, -26, 38), (0, 0, 4), 12000, 25)
    light((22, 12, 33), (0, 0, 5), 7500, 21)
