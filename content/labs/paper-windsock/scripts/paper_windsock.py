"""Hang the tapered paper windsock from a pencil on a full bottle and measure the space for the fan.

Purpose: Check the tapered tube, its three bands, the hanging loop, the bottle mast and both approaches of the fan.
Scope: Work in centimetres from the prepared geometry. Roll the flat sheet into an exact cone and treat the cotton as
    taut. Spare tape overlaps the seam and is not drawn twice. The view freezes the start of a stroke. It does not
    simulate airflow, tape adhesion or motion. Tipping uses a rigid full bottle and an assumed drag.
Usage: Run make model paper-windsock or make render paper-windsock from the project root.
Outputs: Print measurements and leave the left-hand setup in the shared Blender studio.
Failure: Reject insufficient material, contact with the bottle, a wrong starting gap or an unsteady mast.
Used by: The studio for the windsock card and the chapter preview.
"""

from itertools import pairwise
from math import acos, atan, atan2, cos, degrees, dist, hypot, pi, sin, sqrt, tau

import bpy
from geometry import check_length, mesh_object
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

_COUNT = 160


class _Cone:
    """Roll the flat sheet so that its slanted sides meet at the back."""

    def __init__(self, d):
        self.top, self.low, self.height = d["top_width"], d["bottom_width"], d["height"]
        # Distance from the tip of the cone to the lower edge of the flat sheet.
        self.start = self.height * self.low / (self.top - self.low)
        self.half = atan(self.low / 2 / self.start)
        self.slope = self.half / pi

    def width(self, up):
        """Return the width of the flat sheet at a height above its lower edge."""
        return self.low + (self.top - self.low) * up / self.height

    def point(self, across, up, out=0.0):
        """Return the place of a flat point.

        The front of the tube faces the child.
        """
        far = hypot(across, self.start + up)
        turn = atan2(across, self.start + up) / self.slope
        radius = far * self.slope + out
        return radius * sin(turn), -radius * cos(turn), far * sqrt(1 - self.slope**2)


def _strip(name, cone, low, high, base, finish, out, thickness):
    """Roll one level strip of the flat sheet and return its mesh object."""
    vertices = []
    for i in range(_COUNT + 1):
        share = i / _COUNT - 0.5
        for up in (low, high):
            x, y, z = cone.point(share * cone.width(up), up, out)
            vertices.append((x, y, z + base))
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, 2 * _COUNT, 2)]
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True
    part.modifiers.new("Layer", "SOLIDIFY").thickness = thickness
    return part


def _loop(d, reach):
    """Find the rim depth below the pencil axis and the arc for a taut half of the free string."""
    free = d["string"] / 2 - d["tape_width"]
    bend = d["pencil_radius"] + d["cord_radius"]
    if free <= reach + bend:
        raise ValueError("Allow enough string to lift the loop above the tube")

    def half(drop):
        away = hypot(reach, drop)
        lift = atan2(reach, drop) + acos(bend / away)
        return sqrt(away**2 - bend**2) + bend * (pi - lift), lift

    low, high = bend, free
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if half(middle)[0] < free else (low, middle)
    return low, half(low)[1], bend


def _sleeve(d, cone, base, y):
    """Roll the paper with its three bands and check the seam and the tape."""
    red = material("Vermilion paper", (0.95, 0.069, 0.018), (16, 16, 16), 0.011)
    gold = material("Golden tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008)
    thin, wide, height = d["paper_thickness"], d["tape_width"], d["height"]
    parts = [_strip("Sleeve", cone, 0, height, base, red, 0, thin)]
    lows = [height - wide, (height - wide) / 2, 0]
    for name, low, length in zip(("Top band", "Middle band", "Tail"), lows, d["tape_lengths"], strict=True):
        parts.append(_strip(name, cone, low, low + wide, base, gold, thin, thin))
        spare = length - cone.width(low + wide)
        if not 0.8 <= spare <= 2:
            raise ValueError(f"{name}: the tape must reach about 1 cm past the seam, not {spare:.2f} cm")
        print(f"{name}: {length} cm of tape, {spare:.2f} cm past the sheet")
    paper = parts[0].data.vertices
    for up in (0, 1):
        check_length("Closed seam", dist(paper[up].co, paper[2 * _COUNT + up].co) + 1, 1)
        edge = [v.co for v in paper][up::2]
        turn = sum(dist(a, b) for a, b in pairwise(edge))
        if abs(turn - (d["bottom_width"], d["top_width"])[up]) > 0.02:
            raise ValueError("The rolled rim must keep the length of the flat edge")
        print(f"{('Tail', 'Mouth')[up]} rim {turn:.2f} cm around")
    for part in parts:
        part.location.y = y
    return parts[-1]


def _hang(d):
    """Hang the sleeve by its loop and return the tail and its lowest height."""
    cone = _Cone(d)
    across = d["top_width"] / 2 - d["string_inset"]
    x, y, z = cone.point(across, d["height"], d["cord_radius"])
    drop, lift, bend = _loop(d, x)
    axis = d["bottle"][1] + d["pencil_radius"]
    base = axis - drop - z
    place = -d["loop_from_lid"]
    tail = _sleeve(d, cone, base, place - y)
    end = cone.point(across, d["height"] - d["tape_width"], d["cord_radius"])
    side = [(end[0], end[1] - y, end[2] + base), (x, 0, z + base)]
    arc = 24
    side += [
        (bend * sin(lift + (pi - lift) * i / arc), 0, axis - bend * cos(lift + (pi - lift) * i / arc))
        for i in range(arc + 1)
    ]
    points = side + [(-a, b, c) for a, b, c in reversed(side[:-1])]
    curve = bpy.data.curves.new("Cotton", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["cord_radius"]
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, (a, b, c) in zip(path.points, points, strict=True):
        point.co = (a, b + place, c, 1)
    curve.materials.append(material("Blue cotton", (0.015, 0.04, 0.088), (11, 11, 11), 0.015))
    bpy.context.collection.objects.link(bpy.data.objects.new("String", curve))
    # The taped ends follow the slope of the tube, so the length differs by a hair.
    if abs(path.calc_length() - d["string"]) > 0.03:
        raise ValueError(f"String length: measured {path.calc_length():g} cm")
    low = min(v.co.z for v in tail.data.vertices)
    room = min(-v.co.y - tail.location.y for v in bpy.data.objects["Sleeve"].data.vertices) - d["bottle"][0] / 2
    if room < 2 or low < 8:
        raise ValueError("Keep the tube clear of the bottle and the table")
    print(f"String {path.calc_length():.2f} cm, mouth {drop:.2f} cm below the pencil axis")
    print(f"Tail {low:.2f} cm above the table, tube {room:.2f} cm from the bottle")
    return tail, low


def _turned(name, profile, finish, *, loop=False):
    """Turn a profile round the upright axis of the bottle."""
    n = 96
    vertices = [(r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    count = len(profile)
    faces = [] if loop else [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for ring in range(count if loop else count - 1):
        start, above = ring * n, (ring + 1) % count * n
        faces += [(start + i, start + (i + 1) % n, above + (i + 1) % n, above + i) for i in range(n)]
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def _bottle_radius(d, z):
    """Return the outer radius of the bottle at a height above the table."""
    body, neck = d["bottle"][0] / 2, 1.35
    shoulder, end = d["bottle"][1] - 10, d["bottle"][1] - 2.4
    if z < 0.8:
        return body - 0.8 + sqrt(max(0, 0.64 - (0.8 - z) ** 2))
    if z <= shoulder:
        return body
    if z >= end:
        return neck
    return neck + (body - neck) * (1 - ((z - shoulder) / (end - shoulder)) ** 1.6)


def _mast(d):
    """Fill the bottle, tape the pencil across its lid and check how steady it stands."""
    width, height = d["bottle"]
    clear = material("Clear bottle", (0.53, 0.86, 1), (1, 1, 1), 0)
    clear_wall(clear)
    water = material("Water", (0.08, 0.51, 0.83), (1, 1, 1), 0)
    liquid(water, (0.3, 0.7, 0.92), ripple=0.02, transmission=0.3)
    top = height - 0.3
    steps = [0, 0.1, 0.25, 0.5, 0.8, 0.9, height - 10.1, *(height - 10 + 7.6 * i / 24 for i in range(25)), top]
    outer = [(_bottle_radius(d, z), z) for z in steps]
    inner = [(_bottle_radius(d, z) - 0.1, max(z, 0.1)) for z in reversed(steps)]
    _turned("Bottle", [*outer, *inner], clear, loop=True)
    level = d["water_level"]
    fill = [0.12 + (level - 0.12) * i / 80 for i in range(81)]
    _turned("Water", [(_bottle_radius(d, z) - 0.11, z) for z in fill], water)
    lid = d["lid"][0] / 2
    red = material("Red plastic lid", (0.72, 0.1, 0.06), (1, 1, 1), 0, 0.25)
    _turned("Lid", [(lid, height - d["lid"][1]), (lid, height - 0.1), (lid - 0.1, height)], red)

    radius, axis = d["pencil_radius"], height + d["pencil_radius"]
    centre = -d["pencil_out"] + d["pencil_length"] / 2
    paint = material("Ochre painted wood", (0.75, 0.38, 0.03), (6, 6, 6), 0.004)
    rubber = material("Pink rubber", (0.75, 0.16, 0.13), (6, 6, 6), 0.004)
    shaft = d["pencil_length"] - 1
    parts = [
        ("Pencil", 6, radius, shaft, centre + 0.5, paint),
        ("Eraser", 32, 0.95 * radius, 1.0, -d["pencil_out"] + 0.5, rubber),
    ]
    for name, sides, size, length, y, finish in parts:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=sides, radius=size, depth=length, location=(0, y, axis), rotation=(pi / 2, 0, 0)
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(finish)
    gold = material("Clear yellow tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008, finish="paper")
    for turn in (0.5, -0.5):
        _strap(d, turn, gold)
    foot = width / 2
    for side in (-1, 1):
        # The tape runs down the bottle and out over the table.
        line = [(foot + 0.03, 3), (foot + 0.03, 0.7), (foot + 0.3, 0.03), (foot + 3, 0.03)]
        vertices = [(side * x, y, z) for x, z in line for y in (-0.95, 0.95)]
        faces = [(i, i + 1, i + 3, i + 2) for i in range(0, 6, 2)]
        mesh_object("Bottle tape", vertices, faces, gold)
    _steady(d)


def _strap(d, turn, finish):
    """Bend one piece of tape over the pencil and down both sides of the lid."""
    r, top, high = d["lid"][0] / 2 + 0.03, d["bottle"][1], 2 * d["pencil_radius"] + 0.03
    line = [
        (-r, -1.9),
        (-r, -0.05),
        (-r + 0.2, 0.05),
        (-0.36, high),
        (0.36, high),
        (r - 0.2, 0.05),
        (r, -0.05),
        (r, -1.9),
    ]
    vertices = []
    for along, z in line:
        for side in (-0.75, 0.75):
            # Wrap the hanging ends round the lid.
            reach = sqrt(max(r**2 - side**2, 0)) / r if abs(along) >= r else 1
            x, y = along * reach, side
            vertices.append((x * cos(turn) - y * sin(turn), x * sin(turn) + y * cos(turn), top + z))
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh_object("Pencil tape", vertices, faces, finish)


def _steady(d):
    """Estimate how far the full bottle leans and what wind would tip it."""
    foot = d["bottle"][0] / 2 - 0.8
    step = 0.02
    heights = [step * (i + 0.5) for i in range(int(d["water_level"] / step))]
    slices = [pi * (_bottle_radius(d, z) - 0.03) ** 2 * step for z in heights]
    volume = sum(slices)
    centre = sum(z * v for z, v in zip(heights, slices, strict=True)) / volume
    lean = degrees(atan(foot / centre))
    hold = volume / 1000 * 9.81 * foot / 100
    # Newton metres per squared metre per second, for the bottle and the tube with a drag factor of 1.2.
    areas = [(d["bottle"][0] * d["bottle"][1], d["bottle"][1] / 2), (17.5 * d["height"] / pi, d["bottle"][1] - 4)]
    drag = sum(0.6 * 1.2 * area / 1e4 * arm / 100 for area, arm in areas)
    wind = sqrt(hold / drag)
    if lean < 14 or wind < 8:
        raise ValueError("The full bottle must stand firmly in a moderate wind")
    push = hold / (d["bottle"][1] / 100)
    print(
        f"Mast: {volume:.0f} ml, leans {lean:.0f} degrees before it tips, {push:.1f} N at the lid, wind {wind:.0f} m/s"
    )


def assemble() -> None:
    """Check the still reference, then set the same fan on either side at each trial distance."""
    d = dimensions()
    tail, base = _hang(d)
    _mast(d)
    card = material("Brown cardboard", (0.62, 0.36, 0.15), (17, 15, 15), 0.017)
    size, thickness, place = d["fan_size"], d["fan_thickness"], -d["loop_from_lid"]
    # The tail sits inside the lower half of the card.
    centre = base + 5
    fan = box("Cardboard fan", (0, place, centre), (thickness, size, size), card, 0.045)
    for gap in reversed(d["starting_gaps"]):
        for side in (1, -1):
            fan.location.x = side * (gap + thickness / 2)
            graph = bpy.context.evaluated_depsgraph_get()
            mesh = fan.evaluated_get(graph)
            vertices = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
            near = min(side * v.x for v in vertices)
            edge = max(side * v.co.x for v in tail.evaluated_get(graph).data.vertices)
            bottom, top = min(v.z for v in vertices), max(v.z for v in vertices)
            # The stroke stops halfway to the pencil.
            if near / 2 <= max(edge, d["bottle"][0] / 2) or bottom < 3 or bottom >= base or top >= d["bottle"][1]:
                raise ValueError("Keep the stopped card clear of tube, bottle and table and level with the tail")
            check_length("Gap to pencil", near, gap)
            check_length("Fan height", top - bottom, size)
            print(f"Fan on {'left' if side < 0 else 'right'}: {near:.2f} cm to pencil, {near - edge:.2f} cm to tail")
            print(f"Stopped halfway: {near / 2 - edge:.2f} cm to tail, {bottom:.2f} cm above the table")
    gold = material("Clear yellow tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008, finish="paper")
    for x in (-d["starting_gaps"][0], d["starting_gaps"][0]):
        box("Distance mark", (x, place, 0.01), (0.8, 3, 0.02), gold, 0)
    table = material("Pale limestone", (0.65, 0.73, 0.77), (4, 4, 4), 0.012)
    box("Table", (0, 0, -1.25), (160, 90, 2.5), table, 0.15)
    for pos, power, spread in [((34, -50, 50), 14500, 25), ((-34, -40, 44), 9000, 24)]:
        light(pos, (-8, -8, 17), power, spread)
