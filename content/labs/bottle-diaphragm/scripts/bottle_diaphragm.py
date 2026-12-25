"""Build the bottle diaphragm on its cut-off base and check the pull scale, the trapped air and the balloon fit.

Purpose: Check the cut height, the straw and its seal on the cap, the upside-down rest in the stand, the stretch of the
    sheet and the rubber band, the pull marks, the ruler and the room for the inner balloon.
Scope: Work in centimetres from the prepared geometry. The kept top is a turned shell and heights in it are
    measured up from the cut edge. The pulled sheet is bounded by a cone and a paraboloid of the same depth, and
    the swept volume is compared with the trapped air. The largest balloon assumes that the whole swept volume
    enters it as a sphere. It does not simulate rubber tension, leaks or the size the balloon really reaches.
    The view shows the model at rest on its stand.
Usage: Run make model bottle-diaphragm or make render bottle-diaphragm from the project root.
Outputs: Print measurements and leave the model at rest on its cut-off base in the shared Blender studio.
Failure: Reject a cut off the straight wall, a thin plasticine seal, a slack or overstretched sheet or band, pull marks off
    the strip, a ruler off the balloon or a balloon that could touch the wall or the sheet.
Used by: The studio for the bottle diaphragm card and the chapter preview.
"""

from itertools import pairwise
from math import atan2, cos, hypot, pi, sin, sqrt, tau

import bpy
from geometry import beveled_cylinder, mesh_bounds
from liquids import clear_wall
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = 96


def _lathe(name, origin, profile, finish, *, caps=(False, False)):
    """Sweep section rings around a vertical axis and optionally close the ends."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (a + i, a + (i + 1) % SIDES, a + (i + 1) % SIDES + SIDES, a + i + SIDES)
        for a in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if caps[0]:
        faces.append(tuple(reversed(range(SIDES))))
    if caps[1]:
        faces.append(tuple(range(len(vertices) - SIDES, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = origin
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _outer(d):
    """Return the outer profile of the kept top as (radius, height above the cut edge)."""
    r, cut = d["bottle_radius"], d["cut"]
    shoulder = [(rr, z - cut) for rr, z in d["shoulder"]]
    return [(r, 0), (r, d["wall_to"] - cut), *shoulder, (d["neck_radius"], d["bottle_height"] - cut)]


def _inner_radius(d, z):
    """Interpolate the inner radius of the kept top at a height above the cut edge."""
    points = _outer(d)
    for (r0, z0), (r1, z1) in pairwise(points):
        if z0 <= z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0) - d["wall"]
    raise ValueError(f"Height {z:g} cm lies outside the bottle")


def _air(d, top):
    """Add up the inside of the kept top from the cut edge to the given height as frustums."""
    heights = [z for _, z in _outer(d) if z < top] + [top]
    total = 0.0
    for a, b in pairwise(heights):
        ra, rb = _inner_radius(d, a), _inner_radius(d, b)
        total += pi * (b - a) / 3 * (ra * ra + ra * rb + rb * rb)
    return total


def _check_cut(d):
    """Keep the cut on the straight wall with room for the ruler above it and a stable stand below it."""
    straight = d["wall_to"] - d["cut"]
    if d["cut"] < d["wall_from"] + 5 or straight < d["min_straight"]:
        raise ValueError("Cut the bottle on its straight wall, leaving a stand and room for the balloon")
    if d["ruler_height"] + d["ruler"][1] / 2 > straight:
        raise ValueError("The ruler must sit on the straight wall")
    kept = d["bottle_height"] - d["cut"]
    print(f"Kept top {kept:g} cm tall with {straight:g} cm of straight wall, stand {d['cut']:g} cm tall")
    return kept


def _check_seal(d, kept):
    """Check the straw in the cap, the plasticine ring on top of it and the way of the balloon through the neck."""
    low, high, height = d["seal"]
    ring = high - d["straw_radius"]
    if ring < d["min_seal"] or low > d["cap"][0] or height > d["straw_out"] - d["min_gap"]:
        raise ValueError("Leave a thick ring of plasticine on the cap and keep the straw opening clear")
    end = kept + d["cap_top"] + d["straw_out"] - d["straw_length"]
    if end + d["neck_overlap"] > kept + d["cap_top"] - d["cap"][1] - d["min_gap"]:
        raise ValueError("The balloon neck must stay below the cap")
    if d["balloon_width"] > pi * d["mouth_radius"]:
        raise ValueError("The limp balloon must curl up small enough for the neck")
    needed = pi * height / 3 * (low**2 + low * high + high**2) - pi * d["straw_radius"] ** 2 * height
    ball = pi * d["clay_ball"] ** 3 / 6
    if ball < needed:
        raise ValueError("The plasticine ball must make the whole ring")
    print(f"Plasticine ring on the cap {needed:.1f} cm³, ball {ball:.1f} cm³")
    print(
        f"Plasticine ring at least {ring:.2f} cm thick, straw end {end:g} cm above the cut, {d['straw_out']:g} cm out"
    )
    return end


def _check_upside_down(d, kept):
    """Check the top rests neck down in the stand with the straw clear of the bottom."""
    rim = d["bottle_radius"] - d["wall"]
    seat = next(z0 + (z1 - z0) * (r0 - rim) / (r0 - r1) for (r0, z0), (r1, z1) in pairwise(_outer(d)) if r0 >= rim > r1)
    clear = d["cut"] - (kept + d["cap_top"] + d["straw_out"] - seat)
    if clear < d["min_straw_clear"]:
        raise ValueError("The straw must stay clear of the bottom of the stand")
    print(f"Upside down the top rests {seat:.1f} cm from its cut edge, straw {clear:.1f} cm above the bottom")


def _check_sheet(d, kept):
    """Check the stretch of the cut balloon and the share of trapped air each pull sweeps."""
    rim = d["bottle_radius"] + d["sheet"]
    stretch = 2 * pi * rim / (2 * d["sheet_flat_width"])
    low, high = d["stretch"]
    if not low <= stretch <= high:
        raise ValueError("The cut balloon must fit tight over the rim without tearing")
    radius = _inner_radius(d, 0)
    air = _air(d, kept)
    print(f"Sheet stretched {stretch:.2f} times round the rim, trapped air {air:.0f} cm³")
    for pull in d["pulls"][1:]:
        cone, dome = pi * radius**2 * pull / 3, pi * radius**2 * pull / 2
        if cone / air < d["min_share"]:
            raise ValueError("Each pull must sweep a clear share of the trapped air")
        print(f"Pull {pull:g} cm sweeps {cone:.0f}–{dome:.0f} cm³, {100 * cone / air:.1f}–{100 * dome / air:.1f} %")
    return radius


def _check_band(d):
    """Check the rubber band is tight on the rim and clamps the tape where the sheet lies underneath."""
    stretch = 2 * pi * (d["bottle_radius"] + d["sheet"]) / (2 * d["elastic"][1])
    low, high = d["elastic_stretch"]
    if not low <= stretch <= high:
        raise ValueError("The rubber band must grip the rim without tearing")
    (start, end), (tape_start, tape_end) = d["clamp"], d["tape_band"]
    if abs(end - start - d["elastic"][0]) > 0.01 or start < tape_start or end > min(tape_end, d["sheet_wrap"]):
        raise ValueError("The rubber band must sit on the tape above the sheet")
    if tape_end < d["sheet_wrap"] + 0.5:
        raise ValueError("The tape must reach from the sheet onto the bottle")
    print(f"Rubber band stretched {stretch:.2f} times, {start:g}–{end:g} cm from the cut edge on the tape")


def _check_balloon(d, end, radius):
    """Check the limp balloon hangs clear of the sheet and the largest possible balloon clears the wall."""
    top = end + d["neck_overlap"]
    low = top - d["balloon_length"]
    if low < d["sheet_clear"]:
        raise ValueError("The limp balloon must hang clear of the sheet")
    size = (6 * pi * radius**2 * max(d["pulls"]) / 2 / pi) ** (1 / 3)
    centre = end - size / 2
    if centre - size / 2 < d["min_gap"]:
        raise ValueError("The largest balloon must stay above the sheet")
    tightest = min(
        _inner_radius(d, z) - sqrt(max(0.0, (size / 2) ** 2 - (z - centre) ** 2))
        for z in (centre - size / 2 + size * i / 40 for i in range(41))
    )
    if tightest < d["min_gap"]:
        raise ValueError("The largest balloon must not touch the bottle wall")
    h = d["ruler_height"]
    if abs(h - centre) > size / 4 or not low < h < end or d["ruler"][0] < 2 * radius:
        raise ValueError("The ruler must cross the middle of the balloon and the whole bottle")
    print(
        f"Limp balloon {low:g}–{end:g} cm above the cut, largest sphere {size:.1f} cm wide at {centre:.1f} cm, "
        f"{tightest:.2f} cm from the wall, ruler at {h:g} cm"
    )
    return size


def _check_strip(d):
    """Check the strip carries every pull mark below the knot at rest."""
    bottom = d["strip_above"] - d["strip"][1]
    marks = [-d["knot_drop"] - pull for pull in d["pulls"]]
    if min(marks) < bottom + 0.5 or d["strip_above"] < 2:
        raise ValueError("The strip must hold all marks and stay taped above the rim")
    if d["cut"] - d["knot_drop"] - d["knot_radius"] < 2:
        raise ValueError("The knot must hang clear inside the stand")
    print(f"Strip marks at {', '.join(f'{m:g}' for m in marks)} cm from the rim, strip ends at {bottom:g} cm")
    return marks


def _stand_and_top(d, kept):
    """Turn the cut-off base and the kept top with taped cut edges; return the top origin and PET material."""
    r, wall, cut = d["bottle_radius"], d["wall"], d["cut"]
    pet = material("PET", (0.85, 0.95, 1.0), (1, 1, 1), 0, 0.08)
    clear_wall(pet)
    tape = material("Yellow tape", (1.0, 0.72, 0.1), (16, 16, 16), 0.004)
    base = [(0.02, 0), (3.2, 0), (4.2, 0.6), (r, d["wall_from"]), (r, d["wall_from"] + 0.3), (r, cut - 0.1), (r, cut)]
    _lathe("Stand", (0, 0, 0), [*base, *reversed([(rr - wall, z + wall) for rr, z in base])], pet)
    _lathe("Stand edge tape", (0, 0, 0), [(r + 0.02, cut - d["edge_tape"]), (r + 0.02, cut)], tape)
    origin = (0, 0, cut + d["sheet"])
    # Rings close to a rim keep the smooth shading of the wall straight, so parts behind it stay visible.
    outer = [(r, 0), (r, 0.1), *_outer(d)[1:]]
    _lathe("Kept top", origin, [*outer, *reversed([(rr - wall, z) for rr, z in outer])], pet)
    _lathe("Top edge tape", origin, [(r - wall - 0.02, 0), (r - wall - 0.02, d["edge_tape"])], tape)
    check = mesh_bounds(bpy.data.objects["Kept top"])[2]
    if abs(check[1] - check[0] - kept) > 0.01:
        raise ValueError("The kept top must be as tall as the bottle above the cut")
    return origin, tape


def _sheet(d, origin, tape):
    """Stretch the cut balloon over the rim, tape it round, add the rubber band and hang the knot at rest."""
    r, s = d["bottle_radius"], d["sheet"]
    rubber = material("Orange rubber", (0.95, 0.35, 0.04), (30, 30, 30), 0.001, 0.3)
    profile = [(0.01, -s), (r + s, -s), (r + s, d["sheet_wrap"])]
    _lathe("Sheet", origin, profile, rubber)
    (a, b), (low, high) = d["tape_band"], d["clamp"]
    _lathe("Sheet tape", origin, [(r + s + 0.02, a), (r + s + 0.02, b)], tape)
    violet = material("Violet rubber band", (0.3, 0.16, 0.6), (30, 30, 30), 0.001, 0.4)
    band = [(r + s + 0.02, low), (r + s + 0.15, low), (r + s + 0.15, high), (r + s + 0.02, high)]
    _lathe("Rubber band", origin, band, violet)
    x, y, z = origin
    beveled_cylinder("Knot neck", (x, y, z - d["knot_drop"] / 2), 0.3, d["knot_drop"], rubber)
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=d["knot_radius"], location=(x, y, z - d["knot_drop"])
    )
    bpy.context.object.name = "Knot"
    bpy.context.object.data.materials.append(rubber)


def _straw_and_balloon(d, origin, end, kept, tape):
    """Screw on the cap with the straw and its plasticine ring and hang the limp balloon from the lower end."""
    x, y, z = origin
    straw = material("Teal straw", (0.02, 0.3, 0.28), (20, 20, 20), 0.004, 0.3)
    beveled_cylinder("Straw", (x, y, z + end + d["straw_length"] / 2), d["straw_radius"], d["straw_length"], straw)
    clay = material("Brown plasticine", (0.42, 0.24, 0.12), (6, 6, 6), 0.02, 0.7)
    green = material("Green cap", (0.05, 0.36, 0.14), (14, 14, 14), 0.002, 0.35)
    (radius, height), roof = d["cap"], kept + d["cap_top"]
    shell = [(radius, roof - height), (radius, roof - 0.15), (radius - 0.12, roof)]
    _lathe("Cap", origin, shell, green, caps=(False, True))
    for i in range(36):
        a = tau * i / 36
        rib = box(
            "Cap rib", (x + radius * cos(a), y + radius * sin(a), z + roof - height / 2), (0.1, 0.12, 1.1), green, 0
        )
        rib.rotation_euler = (0, 0, a)
    low, high, thick = d["seal"]
    _lathe("Plasticine", origin, [(low, roof), (low, roof + 0.2), (high, roof + thick)], clay, caps=(True, True))
    rubber = material("Red balloon", (0.8, 0.03, 0.02), (30, 30, 30), 0.001, 0.28)
    beveled_cylinder(
        "Balloon neck", (x, y, z + end + d["neck_overlap"] / 2), d["balloon_neck"], d["neck_overlap"], rubber
    )
    beveled_cylinder("Join tape", (x, y, z + end + 1.2), d["balloon_neck"] + 0.08, 1.6, tape)
    body = d["balloon_length"] - d["neck_overlap"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=(x, y, z + end - body / 2))
    limp = bpy.context.object
    limp.name = "Limp balloon"
    limp.scale = (d["balloon_thickness"] / 2, d["balloon_width"] / 2, body / 2)
    limp.data.materials.append(rubber)
    for face in limp.data.polygons:
        face.use_smooth = True


def _scales(d, origin, marks, tape):
    """Tape the pull strip beside the knot and the clear ruler across the balloon."""
    x, y, z = origin
    r, angle = d["bottle_radius"] + 0.08, d["strip_angle"]
    paper = material("Paper strip", (0.95, 0.94, 0.9), (12, 12, 12), 0.003)
    ink = material("Pencil", (0.05, 0.05, 0.06), (10, 10, 10), 0)
    width, length = d["strip"]
    cx, cy = x + r * sin(angle), y - r * cos(angle)
    strip = box("Pull strip", (cx, cy, z + d["strip_above"] - length / 2), (width, 0.03, length), paper, 0.01)
    strip.rotation_euler = (0, 0, angle)
    for mark in marks:
        tick = box(
            "Pull mark", (cx + 0.02 * sin(angle), cy - 0.02 * cos(angle), z + mark), (width * 0.7, 0.02, 0.12), ink, 0
        )
        tick.rotation_euler = (0, 0, angle)
    held = box(
        "Strip tape",
        (cx + 0.03 * sin(angle), cy - 0.03 * cos(angle), z + d["strip_above"] + 0.3),
        (width + 1, 0.03, 1.6),
        tape,
        0.01,
    )
    held.rotation_euler = (0, 0, angle)
    length, height, depth = d["ruler"]
    front = y - d["bottle_radius"] - depth / 2 - 0.02
    clear = material("Clear ruler", (0.9, 0.97, 1.0), (1, 1, 1), 0, 0.1)
    clear_wall(clear)
    box("Ruler", (x, front, z + d["ruler_height"]), (length, depth, height), clear, 0.1)
    for cm in range(int(length) + 1):
        tall = 0.9 if cm % 5 else 1.4
        top = z + d["ruler_height"] + height / 2 - tall / 2
        box("Ruler tick", (x - length / 2 + cm, front - depth / 2 - 0.01, top), (0.06, 0.02, tall), ink, 0)
    offset, wide, long = d["ruler_tape"]
    face, wall = front - depth / 2 - 0.03, y - sqrt(d["bottle_radius"] ** 2 - offset**2) - 0.05
    rise = (long - height) / 2
    for side in (-offset, offset):
        box("Ruler tape", (x + side, face, z + d["ruler_height"]), (wide, 0.03, height), tape, 0.01)
        for end in (-1, 1):
            centre = z + d["ruler_height"] + end * (height + rise) / 2
            flap = box(
                "Ruler tape end",
                (x + side, (face + wall) / 2, centre),
                (wide, 0.03, hypot(rise, wall - face)),
                tape,
                0.01,
            )
            flap.rotation_euler = (-end * atan2(wall - face, rise), 0, 0)


def assemble() -> None:
    """Check the cut, seal, sheet, balloon and scales, then stand the model at rest on its base."""
    d = dimensions()
    kept = _check_cut(d)
    end = _check_seal(d, kept)
    _check_upside_down(d, kept)
    radius = _check_sheet(d, kept)
    _check_band(d)
    _check_balloon(d, end, radius)
    marks = _check_strip(d)
    origin, tape = _stand_and_top(d, kept)
    _sheet(d, origin, tape)
    _straw_and_balloon(d, origin, end, kept, tape)
    _scales(d, origin, marks, tape)
    kitchen_table(50, 36, material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004))
    light((-60, -90, 110), (0, 0, 16), 60000, 70)
    light((70, -40, 90), (0, 0, 18), 30000, 60)
