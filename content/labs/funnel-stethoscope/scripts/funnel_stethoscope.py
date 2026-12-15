"""Build the funnel stethoscope and check how the funnels, hose and tape fit together.

Purpose: Check the funnel stems, the hose sleeve, the tape wrap and the length of hose between the two funnels.
Scope: Work in centimetres from the prepared geometry. Treat the funnels as thin cones with a cylindrical stem and the
    hose as a round tube that slips over each stem. The arch of the hose is a staging choice for the picture. The model
    freezes the finished stethoscope. It does not simulate sound, the stretch of the hose or the shape of a body.
Usage: Run make model funnel-stethoscope or make render funnel-stethoscope from the project root.
Outputs: Print measurements and leave the stethoscope with a paper, a pencil and a timer on a kitchen table.
Failure: Reject a hose too wide for the stem, a sleeve longer than the stem, loose tape or funnels that touch.
Used by: The studio for the funnel stethoscope card and the chapter preview.
"""

from math import cos, pi, sin

import bpy
from geometry import beveled_cylinder, check_length, flat_disc, mesh_bounds, mesh_object
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = 64


def _close(label, measured, expected, tolerance=0.01):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _checks(d):
    """Reject measurements that cannot give a tight, short and safe stethoscope."""
    if not d["mouth_min"] <= 2 * d["mouth_radius"] <= d["mouth_max"]:
        raise ValueError("Use a funnel mouth between 6 and 8 cm across")
    if d["cone_height"] < d["cone_min"]:
        raise ValueError("Keep the narrow stem at least 4 cm behind the mouth")
    if not d["hose_bore"] < d["stem_radius"] <= 1.2 * d["hose_bore"]:
        raise ValueError("The hose must stretch a little over the stem and not more than 20 percent")
    if d["overlap"] > d["stem_length"]:
        raise ValueError("The hose sleeve cannot be longer than the stem")
    if d["tape_below"] > d["stem_length"] - d["overlap"]:
        raise ValueError("The tape must start on bare stem below the hose")


def _funnel(d, x, y, finish):
    """Revolve one funnel wall around a vertical axis with its rim on the table."""
    rim, cone, tip = d["mouth_radius"], d["cone_height"], d["cone_height"] + d["stem_length"]
    r, b, w = d["stem_radius"], d["stem_bore"], d["wall"]
    profile = [(r, tip), (r, cone), (rim, 0), (rim - w, 0), (b, cone), (b, tip)]
    vertices = [
        (x + radius * cos(2 * pi * k / SIDES), y + radius * sin(2 * pi * k / SIDES), z)
        for k in range(SIDES)
        for radius, z in profile
    ]
    n = len(profile)
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % SIDES * n + (j + 1) % n, (k + 1) % SIDES * n + j)
        for k in range(SIDES)
        for j in range(n)
    ]
    funnel = mesh_object("Funnel", vertices, faces, finish)
    for face in funnel.data.polygons:
        face.use_smooth = True
    (x0, x1), _, (z0, z1) = mesh_bounds(funnel)
    _close("Mouth width", x1 - x0, 2 * rim, 0.02)
    _close("Funnel height", z1 - z0, tip)
    return funnel


def _hose(d, y, finish):
    """Run the hose up each stem, over a semicircle and down the other stem; return the stem axis offset."""
    sleeve, tip = d["overlap"], d["cone_height"] + d["stem_length"]
    radius = (d["hose_length"] - 2 * sleeve) / pi
    steps = 96
    arch = [(-radius * cos(pi * i / steps), y, tip + radius * sin(pi * i / steps)) for i in range(steps + 1)]
    points = [(-radius, y, tip - sleeve)] + arch + [(radius, y, tip - sleeve)]
    curve = bpy.data.curves.new("Hose", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["hose_bore"] + d["hose_wall"]
    curve.bevel_resolution = 6
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, (px, py, pz) in zip(path.points, points, strict=True):
        point.co = (px, py, pz, 1)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Hose", curve))
    _close("Hose length", path.calc_length(), d["hose_length"])
    return radius


def _tape(d, x, y, finish):
    """Wrap a strip round the hose end and the bare stem under it."""
    end = d["cone_height"] + d["stem_length"] - d["overlap"]
    outer = d["hose_bore"] + d["hose_wall"] + 0.03
    turns = d["tape_length"] / (2 * pi * outer)
    if turns < d["tape_turns_min"]:
        raise ValueError("The tape strip is too short to wrap the joint")
    up = d["tape_width"] - d["tape_below"]
    beveled_cylinder("Tape on hose", (x, y, end + up / 2), outer, up, finish)
    beveled_cylinder(
        "Tape on stem", (x, y, end - d["tape_below"] / 2), d["stem_radius"] + 0.03, d["tape_below"], finish
    )
    return turns


def _desk(d):
    """Lay a blank record sheet, a pencil and a timer beside the stethoscope."""
    pw, pd = d["paper"]
    sheet = material("White paper", (0.93, 0.92, 0.88), (30, 30, 30), 0.002, 0.8)
    ink = material("Pencil line", (0.07, 0.09, 0.12), (10, 10, 10), 0.001, 0.5)
    box("Record sheet", (d["paper_x"], d["paper_y"], 0.04), (pw, pd, 0.06), sheet, 0.01)
    for row in (-1, 1):
        y = d["paper_y"] + row * pd / 6
        box("Row line", (d["paper_x"], y, 0.09), (pw - 1, 0.08, 0.03), ink, 0)
    paint = material("Yellow pencil", (1.0, 0.72, 0.05), (14, 14, 14), 0.002, 0.4)
    pencil = beveled_cylinder(
        "Pencil", (d["paper_x"] + 18, d["paper_y"] + 1.5, 0.4), 0.35, d["pencil_length"], paint, horizontal=True
    )
    pencil.rotation_euler.z = 0.18
    lead = beveled_cylinder(
        "Pencil lead", (d["paper_x"] + 10.9, d["paper_y"] + 1.25, 0.4), 0.18, 1.0, ink, horizontal=True
    )
    lead.rotation_euler.z = 0.18
    x, y, r = d["timer_x"], d["timer_y"], d["timer_radius"]
    flat_disc("Timer case", (x, y, 0.6), r, 1.2, material("Grey timer", (0.2, 0.22, 0.25), (9, 9, 9), 0.005))
    flat_disc("Timer face", (x, y, 1.23), r - 0.5, 0.06, sheet)
    flat_disc(
        "Timer button", (x, y + r - 0.2, 1.4), 0.5, 0.4, material("Red button", (0.8, 0.05, 0.03), (9, 9, 9), 0.003)
    )


def assemble() -> None:
    """Check the stethoscope, then stage it on a kitchen table with a record sheet."""
    d = dimensions()
    _checks(d)
    mat = material("Sage table mat", (0.34, 0.5, 0.42), (14, 14, 14), 0.006)
    kitchen_table(d["mat"][0], d["mat"][1], mat)
    plastic = material("Red kitchen plastic", (0.85, 0.12, 0.05), (30, 30, 30), 0.001, 0.32)
    hose_finish = material("Blue hose", (0.1, 0.5, 0.78), (40, 40, 40), 0.001, 0.25)
    tape_finish = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    y = 8
    radius = _hose(d, y, hose_finish)
    for x in (-radius, radius):
        _funnel(d, x, y, plastic)
        turns = _tape(d, x, y, tape_finish)
    tip = d["cone_height"] + d["stem_length"]
    gap = 2 * radius - 2 * d["mouth_radius"]
    if gap <= 0:
        raise ValueError("The funnel mouths must stand apart")
    route = 2 * tip + d["hose_length"] - 2 * d["overlap"]
    print(
        f"Stem {2 * d['stem_radius']:g} cm across inside hose bore {2 * d['hose_bore']:g} cm, sleeve {d['overlap']:g} cm"
    )
    print(f"Funnel mouth {2 * d['mouth_radius']:g} cm, cone {d['cone_height']:g} cm, stems {2 * radius:.2f} cm apart")
    print(f"Gap between mouths {gap:.2f} cm, mouth to mouth through the tubing {route:.1f} cm")
    print(f"Tape wraps the joint {turns:.1f} turns and reaches {d['tape_below']:g} cm onto bare stem")
    print(f"Arch peaks {tip + radius:.1f} cm above the table")
    _desk(d)
    check_length("Hose sleeve plus arch", 2 * d["overlap"] + pi * radius, d["hose_length"])
    light((-60, -80, 120), (0, 8, 5), 150000, 90)
    light((70, -30, 100), (0, 4, 5), 80000, 80)
