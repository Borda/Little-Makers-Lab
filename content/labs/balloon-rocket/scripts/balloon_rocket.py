"""Build the balloon rocket line and check both balloon sizes at the start flag.

Purpose: Check the string span, the straw bore, each balloon width, the tape reach, the peg and the free run to the far chair.
Scope: Work in centimetres from the prepared geometry. Treat the string as taut and the balloon as an ellipsoid
    whose width is the measured size. The straw hangs with its bore resting on the string. Tape follows the
    straw and the balloon section at its own position. The view freezes the start. It does not simulate thrust,
    friction, sag of the string or the stretch of rubber.
Usage: Run make model balloon-rocket or make render balloon-rocket from the project root.
Outputs: Print measurements and leave the 25 cm balloon at the start in the shared Blender studio.
Failure: Reject a string that does not span the chairs, a bore too narrow, short tape or a balloon touching the floor.
Used by: The studio for the balloon rocket card and the chapter preview.
"""

from math import asin, cos, pi, sin, sqrt

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds, mesh_object
from playroom import floorboards
from studio import box, dimensions, light, material


def _close(label, measured, expected, tolerance=0.01):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _chair(d, rail_x, side, wood):
    """Place a chair with the top rail of its back on the string line, seat facing away from the lane."""
    h, seat, rail, low = d["line_height"], d["seat"], d["rail"], d["seat_height"]
    box("Top rail", (rail_x, 0, h), (rail, seat, rail), wood, 0.6)
    for y in (-seat / 2 + 1.5, seat / 2 - 1.5):
        box("Back post", (rail_x, y, (low + h) / 2), (rail, 3, h - low), wood, 0.4)
        for x in (rail_x, rail_x + side * (seat - 3)):
            box("Leg", (x, y, low / 2), (3, 3, low), wood, 0.4)
    box("Seat", (rail_x + side * (seat / 2 - 1.5), 0, low - 1.5), (seat, seat, 3), wood, 0.8)


def _line(d):
    """Stretch the string between both top rails and return the rail positions."""
    span = d["string"] - 2 * d["knot"]
    if span <= d["start"] + d["measure_length"] + 7:
        raise ValueError("Leave room for the start and the tape measure between the chairs")
    wood = material("Beech chair", (0.62, 0.4, 0.22), (0.3, 10, 6), 0.01)
    a, b = -span / 2, span / 2
    _chair(d, a, -1, wood)
    _chair(d, b, 1, wood)
    curve = bpy.data.curves.new("Cotton", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["cord_radius"]
    path = curve.splines.new("POLY")
    path.points.add(1)
    path.points[0].co = (a, 0, d["line_height"], 1)
    path.points[1].co = (b, 0, d["line_height"], 1)
    curve.materials.append(material("Brown cotton string", (0.36, 0.13, 0.04), (14, 14, 14), 0.01))
    bpy.context.collection.objects.link(bpy.data.objects.new("String", curve))
    check_length("String with knots", path.calc_length() + 2 * d["knot"], d["string"])
    print(f"Span between rails {span:g} cm, {d['knot']:g} cm wound on each rail")
    return a, b


def _straw_and_flag(d, a):
    """Hang the straw on the string with its rear end against the tape flag."""
    if d["cord_radius"] >= d["straw_bore"] or d["straw_bore"] >= d["straw_radius"]:
        raise ValueError("The string must pass freely through the straw bore")
    h, fw = d["line_height"], d["flag_width"]
    flag_x = a + d["start"]
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    box("Start flag", (flag_x, 0, h - d["flag_drop"] / 2 + d["cord_radius"]), (fw, 0.2, d["flag_drop"]), tape, 0.05)
    axis = h + d["cord_radius"] - d["straw_bore"]
    centre = flag_x + fw / 2 + d["straw_length"] / 2
    straw = material("Teal straw", (0.05, 0.45, 0.4), (20, 20, 20), 0.004, 0.3)
    tube = beveled_cylinder("Straw", (centre, 0, axis), d["straw_radius"], d["straw_length"], straw, horizontal=True)
    (rear, _), _, _ = mesh_bounds(tube)
    check_length("Straw rear at flag", round(rear, 4), round(flag_x + fw / 2, 4))
    print(f"Straw bore {2 * d['straw_bore']:g} cm around {2 * d['cord_radius']:g} cm string")
    return centre, axis, tape


def _tape(name, d, x, profile, tape):
    """Extrude one tape profile across the strip width at position x."""
    half = d["tape_width"] / 2
    vertices = [(x + side, y, z) for y, z in profile for side in (-half, half)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    return mesh_object(name, vertices, faces, tape)


def _tape_profile(d, rc, zc, axis):
    """Lay a strip over the straw and down both sides of one balloon section; return points and foot."""
    rs = d["straw_radius"] + 0.03
    lift = 0.03
    start = asin(min(1, rs / rc))
    bridge = sqrt((rc * sin(start) - rs) ** 2 + (zc + rc * cos(start) - axis) ** 2)
    foot = (d["tape_length"] - pi * rs - 2 * bridge) / 2
    if foot < d["foot_min"]:
        raise ValueError("Each tape strip must reach the balloon on both sides of the straw")
    end = start + foot / rc
    arc = [(rs * cos(pi * i / 16), axis + rs * sin(pi * i / 16)) for i in range(17)]
    rim = [
        ((rc + lift) * sin(start + (end - start) * i / 12), zc + (rc + lift) * cos(start + (end - start) * i / 12))
        for i in range(13)
    ]
    left = [(-y, z) for y, z in reversed(rim)]
    return left + list(reversed(arc)) + rim, foot


def _peg(d, tip, zc):
    """Close the twisted neck from behind with one jaw above and one jaw below it."""
    wood = material("Beech peg", (0.62, 0.4, 0.22), (2, 10, 10), 0.01)
    r, length, x = d["neck_radius"], d["peg_length"], tip + d["peg_grip"]
    parts = [box("Peg jaw", (x - length / 2, 0, zc + s * (r + 0.4)), (length, 1, 0.8), wood, 0.12) for s in (-1, 1)]
    for part in parts:
        z0, z1 = mesh_bounds(part)[2]
        _close("Peg jaw on neck", min(abs(z0 - zc), abs(z1 - zc)), r)
    steel = material("Steel spring", (0.14, 0.17, 0.2), (10, 10, 10), 0.01)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=1.1, location=(x - 3.2, 0, zc), rotation=(pi / 2, 0, 0))
    bpy.context.object.data.materials.append(steel)
    return [*parts, bpy.context.object]


def _balloon(d, width, centre, axis, tape, chairs):
    """Add one balloon, its neck and two tape strips; check its size, tape reach and clearances."""
    half_length, b = d["stretch"] * width / 2, width / 2
    zc = axis - d["straw_radius"] - b
    rubber = material("Red balloon", (0.8, 0.03, 0.02), (30, 30, 30), 0.001, 0.28)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1, location=(centre, 0, zc))
    body = bpy.context.object
    body.name = f"Balloon {width:g} cm"
    body.scale = (half_length, b, b)
    body.data.materials.append(rubber)
    for face in body.data.polygons:
        face.use_smooth = True
    neck_x = centre - half_length - d["neck_length"] / 2 + 0.3
    neck = beveled_cylinder("Neck", (neck_x, 0, zc), d["neck_radius"], d["neck_length"], rubber, horizontal=True)
    parts = [body, neck]
    (x0, x1), (y0, y1), (z0, z1) = mesh_bounds(body)
    _close("Balloon width", y1 - y0, width)
    _close("Balloon height", z1 - z0, width)
    _close("Balloon length", x1 - x0, 2 * half_length)
    _close("Balloon under straw", z1, axis - d["straw_radius"])
    for offset in (-d["tape_offset"], d["tape_offset"]):
        rc = b * sqrt(1 - (offset / half_length) ** 2)
        profile, foot = _tape_profile(d, rc, zc, axis)
        parts.append(_tape("Tape strip", d, centre + offset, profile, tape))
    tip = mesh_bounds(neck)[0][0]
    parts += _peg(d, tip, zc)
    behind = tip + d["peg_grip"] - d["peg_length"] - (chairs[0] + d["rail"] / 2)
    run = chairs[1] - d["rail"] / 2 - x1
    neck_top = mesh_bounds(neck)[2][1]
    if z0 <= 0.2 or behind <= 0 or neck_top >= d["line_height"] - d["flag_drop"]:
        raise ValueError("Keep the balloon off the floor, the peg clear of the chair and under the flag")
    if run < d["measure_length"] - d["straw_length"] - d["flag_width"]:
        raise ValueError("Leave a run as long as the tape measure")
    print(
        f"{width:g} cm balloon: {2 * half_length:.2f} cm long, {z0:.1f} cm above floor, "
        f"peg {behind:.1f} cm from chair, tape foot {foot:.2f} cm, free run {run:.1f} cm"
    )
    return parts


def _measure(d, a):
    """Lay the tape measure on the floor with its free zero end under the start flag and its case at the far end."""
    zero = a + d["start"]
    tape = material("Measuring tape", (0.98, 0.78, 0.1), (20, 20, 20), 0.003, 0.4)
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    box("Tape measure", (zero + d["measure_length"] / 2, 0, 0.05), (d["measure_length"], 1.9, 0.1), tape, 0.02)
    for cm in range(0, int(d["measure_length"]) + 1, 10):
        box("Tick", (zero + cm, -0.45 if cm % 50 else 0, 0.11), (0.25, 1.0 if cm % 50 else 1.9, 0.02), ink, 0)
    box(
        "End hook",
        (zero - 0.1, 0, 0.6),
        (0.2, 1.9, 1.2),
        material("Steel hook", (0.6, 0.62, 0.65), (9, 9, 9), 0.003),
        0,
    )
    box(
        "Tape case",
        (zero + d["measure_length"] + 3.5, 0, 3),
        (7, 7, 6),
        material("Grey case", (0.2, 0.22, 0.25), (9, 9, 9), 0.005),
        1,
    )


def assemble() -> None:
    """Check both balloon sizes at the start, then keep the 25 cm balloon for the opening view."""
    d = dimensions()
    chairs = _line(d)
    centre, axis, tape = _straw_and_flag(d, chairs[0])
    for width in d["widths"]:
        parts = _balloon(d, width, centre, axis, tape, chairs)
        if width != d["widths"][-1]:
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)
    _measure(d, chairs[0])
    floorboards(0)
    light((-60, -150, 190), (-120, 0, 70), 200000, 110)
    light((120, 80, 170), (-60, 0, 60), 110000, 100)
