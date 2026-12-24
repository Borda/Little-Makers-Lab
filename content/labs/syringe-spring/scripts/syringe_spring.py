"""Build the air spring syringe on its towel and check the start, the push and the band marker.

Purpose: Check that the seal starts at the 20 ml line, that a 2 cm push stays inside the barrel, that the
    rubber band marker and the tape target fit on the plunger, and that the ruler covers the reading.
Scope: Work in centimetres from the prepared geometry of a common 20 ml needle-free syringe. Treat the barrel as a
    straight tube, the plunger rod as two crossed fins and the band as three rings that the flange pushes along the rod.
    Print an ideal estimate of the trapped air pressure and the push force with Boyle's law, and of how far water
    would give at the same force. Friction, leaks, rubber give, trapped bubbles and real thumb strength need a trial.
Usage: Run make model syringe-spring or make render syringe-spring from the project root.
Outputs: Print measurements and leave the air-filled syringe at the start on the towel in the shared studio.
Failure: Reject a seal outside the barrel, a push beyond the scale, a band and tape with no room on the rod, a ruler too
    short or a push force above the design limit.
Used by: The studio for the air spring card and the chapter preview.
"""

from math import cos, pi, sin, tau

import bpy
from geometry import beveled_cylinder, mesh_bounds
from liquids import clear_wall, liquid
from playroom import kitchen_table
from studio import box, dimensions, light, material

TOP = -8.0  # x of the open end of the barrel, where the ruler zero lies


def _close(label, measured, expected, tolerance=0.01):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _lathe(name, rings, finish, *, centre=(0.0, 0.0, 0.0), axis="x", n=64, smooth=True):
    """Spin a closed profile of (radius, position) pairs around the x or z axis through centre."""
    cx, cy, cz = centre
    vertices = []
    for radius, pos in rings:
        for i in range(n):
            a, b = radius * cos(i * tau / n), radius * sin(i * tau / n)
            vertices.append((pos, cy + a, cz + b) if axis == "x" else (cx + a, cy + b, pos))
    faces = []
    for start in range(0, len(vertices), n):
        for i in range(n):
            p, q = start + i, start + (i + 1) % n
            faces.append((p, q, (q + n) % len(vertices), (p + n) % len(vertices)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = smooth
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _barrel(d, zc, clear):
    """Build the clear barrel with its tip and check the bore and the scale length."""
    r, w = d["bore"] / 2, d["barrel_wall"]
    base = TOP - d["barrel_length"]
    tip, hole, front = d["tip_od"] / 2, d["tip_bore"] / 2, base - w - d["tip_length"]
    rings = [(tip, front), (tip, base - w), (r + w, base - w), (r + w, TOP), (r, TOP), (r, base), (hole, base)]
    barrel = _lathe("Syringe barrel", [*rings, (hole, front)], clear, centre=(0, 0, zc))
    inner = min(abs(v.co.y) for v in barrel.data.vertices if abs(v.co.x - TOP) < 1e-6 and abs(v.co.z - zc) < 1e-6)
    _close("Bore", 2 * inner, d["bore"])
    area = pi * r**2
    scale = d["start_ml"] / area
    print(
        f"Bore {d['bore']:g} cm, area {area:.3f} cm2, 1 ml = {10 / area:.2f} mm, 20 ml line {scale:.2f} cm from the inner front"
    )
    return base, area, scale


def _plunger(d, zc, front, black, white):
    """Place the rubber seal with its front face at x = front, the crossed rod and the thumb plate."""
    r, seal = d["bore"] / 2, d["seal_length"]
    beveled_cylinder("Rubber seal", (front + seal / 2, 0, zc), r - 0.005, seal, black, horizontal=True)
    fin_w, fin_t = d["rod_fin"]
    rod0 = front + seal
    centre = rod0 + d["rod_length"] / 2
    box("Rod fin", (centre, 0, zc), (d["rod_length"], fin_w, fin_t), white, 0.03)
    box("Rod fin", (centre, 0, zc), (d["rod_length"], fin_t, fin_w), white, 0.03)
    end = rod0 + d["rod_length"]
    plate = beveled_cylinder(
        "Thumb plate",
        (end + d["plate_thickness"] / 2, 0, zc),
        d["plate_diameter"] / 2,
        d["plate_thickness"],
        white,
        horizontal=True,
    )
    return end, plate


def _check_travel(d, base, area, scale):
    """Check the start, the pushed pose and the band marker along the axis; return the rod end at the start."""
    seal, push = d["seal_length"], d["push"]
    start = base + scale
    if start + seal > TOP - 0.3:
        raise ValueError("The seal must stay inside the barrel at the 20 ml line")
    pushed = start - push
    if pushed - base < 1:
        raise ValueError("The 2 cm push must stay on the scale")
    rod_end = start + seal + d["rod_length"]
    exposed = rod_end - TOP
    room = exposed - d["band"][0] - push - d["tape_width"]
    if room < 3:
        raise ValueError("The band, the gap and the tape must leave 3 cm of rod free for the pushing hand")
    if exposed - scale < d["band"][0]:
        raise ValueError("The band must still fit on the rod when the plunger is fully in for filling")
    if d["fingertip"] <= d["tip_od"] or d["ruler"][0] < rod_end + d["plate_thickness"] - (
        base - d["barrel_wall"] - d["tip_length"]
    ):
        raise ValueError("The fingertip must cover the tip and the syringe must fit along the ruler")
    v1 = d["start_ml"] - push * area
    print(
        f"Start: seal front at 20 ml, rod sticks out {exposed:.2f} cm past the flange. "
        f"Push {push:g} cm: the band meets the tape, seal front at {v1:.2f} ml. "
        f"{room:.2f} cm of rod left between tape and thumb plate."
    )
    return v1, rod_end


def _estimates(d, area, v1):
    """Print ideal pressure, force and water give for the 2 cm push; reject a push beyond the design limit."""
    p0 = d["air_pressure_kpa"]
    gauge = p0 * d["start_ml"] / v1 - p0
    force = gauge * 1000 * area * 1e-4
    tip = gauge * 1000 * pi * (d["tip_bore"] / 2) ** 2 * 1e-4
    give_mm = d["start_ml"] * gauge / (d["water_bulk_gpa"] * 1e6) / area * 10
    if force > d["push_limit_n"]:
        raise ValueError(f"A {force:.1f} N push exceeds the {d['push_limit_n']} N design limit for a child's thumb")
    print(
        f"Estimate, air: {gauge:.1f} kPa above room pressure, {force:.1f} N on the plunger, {tip:.2f} N on the fingertip. "
        f"Estimate, water at the same force: {give_mm:.5f} mm of travel."
    )


def _scene(d, zc, base, area, scale):
    """Add the wound band, tape target, scale marks, ruler, towel, bowl and table around the syringe."""
    r, w = d["bore"] / 2, d["barrel_wall"]
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.004)
    fin = d["rod_fin"][0] / 2
    near = TOP + d["band"][0] + d["push"]
    far = near + d["tape_width"]
    rings = [(fin + 0.01, near), (fin + 0.06, near), (fin + 0.06, far), (fin + 0.01, far)]
    _lathe("Tape target", rings, tape, centre=(0, 0, zc), n=4, smooth=False)
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    for ml in range(int(d["start_ml"]) + 1):
        long = ml % 5 == 0
        box("Scale mark", (base + ml / area, 0, zc + r + w), (0.03, 0.8 if long else 0.45, 0.05), ink, 0)
    wound, turns = d["band"]
    half = wound / turns / 2
    red = material("Red rubber band", (0.78, 0.06, 0.04), (20, 20, 20), 0.002, 0.5)
    for turn in range(turns):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=fin + half,
            minor_radius=half,
            location=(TOP + half * (2 * turn + 1), 0, zc),
            rotation=(0, pi / 2, 0),
        )
        band = bpy.context.object
        band.name = "Rubber band"
        band.data.materials.append(red)
    ftop = d["towel"][2]
    length, width, thick = d["ruler"]
    wood = material("Maple ruler", (0.9, 0.71, 0.37), (8, 24, 6), 0.008)
    y_ruler = -(d["flange"][1] / 2 + width / 2 + 0.6)
    box("Ruler", (TOP + length / 2, y_ruler, ftop + thick / 2), (length, width, thick), wood, 0.03)
    for cm in range(int(length) + 1):
        tick = 0.9 if cm % 5 else 1.4
        box("Ruler tick", (TOP + cm, y_ruler + width / 2 - tick / 2, ftop + thick), (0.04, tick, 0.02), ink, 0)
    towel = material("Green cotton towel", (0.42, 0.66, 0.58), (30, 30, 6), 0.02, 0.9)
    tw, td, tt = d["towel"]
    box("Folded towel", (-2, 1, tt / 2), (tw, td, tt), towel, 0.15)
    radius, height, level = d["bowl"]
    bowl_xy = (base - 1, 11.5, 0)
    ceramic = material("White bowl", (0.92, 0.93, 0.95), (4, 4, 4), 0.001, 0.25)
    profile = [
        (radius - 1.2, 0),
        (radius, height),
        (radius - 0.3, height),
        (radius - 1.45, 0.3),
        (0.01, 0.3),
        (0.01, 0),
    ]
    _lathe("Bowl", profile, ceramic, centre=bowl_xy, axis="z")
    water = material("Cold water", (0.035, 0.32, 0.7), (1, 1, 1), 0, 0.19)
    liquid(water, (0.6, 0.86, 0.98), ripple=0)
    slope = (level - 0.3) / (height - 0.3) * 1.15
    surface = [(0.01, 0.31), (radius - 1.47, 0.31), (radius - 1.47 + slope, level), (0.01, level)]
    _lathe("Water in bowl", surface, water, centre=bowl_xy, axis="z")
    mat = material("Blue washable mat", (0.16, 0.38, 0.62), (10, 10, 10), 0.004)
    kitchen_table(*d["mat"], mat)


def assemble() -> None:
    """Check the syringe at the start and at the 2 cm push, then keep the start pose for the opening view."""
    d = dimensions()
    zc = d["towel"][2] + max(d["bore"] / 2 + d["barrel_wall"], d["plate_diameter"] / 2)
    if d["flange"][2] / 2 >= zc - d["towel"][2]:
        raise ValueError("The flange must clear the towel so the syringe lies on its barrel and plate")
    clear = material("Clear syringe plastic", (0.63, 0.9, 0.98), (1, 1, 1), 0, 0.14)
    clear_wall(clear)
    base, area, scale = _barrel(d, zc, clear)
    v1, rod_end = _check_travel(d, base, area, scale)
    _estimates(d, area, v1)
    white = material("White plunger", (0.9, 0.92, 0.93), (3, 3, 3), 0.001, 0.4)
    black = material("Black rubber seal", (0.03, 0.034, 0.038), (2, 2, 2), 0.002)
    ft, fw, fh = d["flange"]
    box("Finger flange", (TOP - ft / 2, 0, zc), (ft, fw, fh), white, 0.08)
    end, plate = _plunger(d, zc, base + scale, black, white)
    _close("Rod end", end, rod_end)
    lowest = mesh_bounds(plate)[2][0]
    if lowest < d["towel"][2] - 0.01:
        raise ValueError("The thumb plate must rest on the towel, not sink into it")
    _scene(d, zc, base, area, scale)
    light((-30, -45, 45), (-2, 0, 1), 9000, 35)
    light((30, -10, 40), (-2, 0, 1), 5000, 30)
