"""Build the bottle water clock on its box and check outlet, levels, bowl and tipping.

Purpose: Give the illustrator the upturned bottle, the box with its round hole, the marks and the bowl at scale.
Scope: Read centimetres from out/geometry.json. The levels come from an ideal tank with an assumed flow share, so
    they are illustrative. Real flow, timing and the strength of the box need a physical trial.
Usage: Run make model water-clock or make render water-clock from the project root.
Outputs: Add the clock, box and bowl to the shared studio and print the gaps, volume and tipping angles.
Failure: Raise ValueError if the outlet is closed, a mark leaves the straight body, the bowl is too small or the
    bottle or box could tip easily.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import atan, cos, degrees, isclose, pi, radians, sin, sqrt, tau

import bpy
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material

_SEGMENTS = 96
_GRAVITY = 981


def _rings(name, profile, finish, *, loop=False):
    """Turn a profile round the z axis.

    A loop joins the last ring to the first and leaves both ends open.
    """
    n = _SEGMENTS
    vertices = [(r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    count = len(profile)
    faces = [] if loop else [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for ring in range(count if loop else count - 1):
        start, above = ring * n, (ring + 1) % count * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((start + i, start + j, above + j, above + i))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _bore(body, z, diameter, depth):
    """Cut an upright round hole on the z axis and check that it is open while the material beside it stays."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=diameter / 2, depth=4 * depth, location=(0, 0, z))
    cutter = bpy.context.object
    bpy.context.view_layer.objects.active = body
    for modifier in list(body.modifiers):
        bpy.ops.object.modifier_apply(modifier=modifier.name)
    modifier = body.modifiers.new("Hole", "BOOLEAN")
    modifier.object = cutter
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    into = body.matrix_world.inverted()
    down = Vector((0, 0, -1))
    for x, blocked in ((0, False), (0.45 * diameter, False), (0.6 * diameter, True)):
        if body.ray_cast(into @ Vector((x, 0, z + depth)), down, distance=2 * depth)[0] != blocked:
            raise ValueError(f"The {diameter:g} cm hole in {body.name} is wrong at {x:.2f} cm from its centre")


def _outer(d, z):
    """Return the outer radius of the upturned bottle at a height above the underside of the cap."""
    neck, body = d["neck_diameter"] / 2, d["bottle_diameter"] / 2
    if z <= d["neck_end"]:
        return neck
    if z >= d["shoulder_end"]:
        return body
    share = (z - d["neck_end"]) / (d["shoulder_end"] - d["neck_end"])
    return neck + (body - neck) * (1 - (1 - share) ** 1.6)


def _water(d, top):
    """Return the volume in cubic centimetres and the height of its centre above the cap."""
    step = 0.02
    heights = [step * (i + 0.5) for i in range(int(top / step))]
    slices = [pi * (_outer(d, z) - 0.03) ** 2 * step for z in heights]
    volume = sum(slices)
    return volume, sum(z * v for z, v in zip(heights, slices, strict=True)) / volume


def _seat(d):
    """Return the height above the cap at which the shoulder fills the hole in the roof."""
    z = d["neck_end"]
    while _outer(d, z) < d["roof_hole"] / 2:
        z += 0.005
    return z


def _levels(d, seat):
    """Return the water height above the cap at the start line and after each of three minutes."""
    area = pi * (d["bottle_diameter"] / 2 - 0.03) ** 2
    hole = pi * (d["opening_diameter"] / 2) ** 2
    slope = 60 * d["flow_share"] * hole / area * sqrt(_GRAVITY / 2)
    start = sqrt(seat + d["start_line"])
    return [(start - slope * minute) ** 2 for minute in range(4)]


def _check(d, seat, levels):
    """Check the marks, the bowl and both ways of tipping, then print the results."""
    width, depth, height = d["box"]
    gaps = [a - b for a, b in pairwise(levels)]
    if levels[-1] < d["shoulder_end"]:
        raise ValueError("The third mark must stay on the straight part of the bottle")
    if min(a - b for a, b in pairwise(gaps)) < 0.3:
        raise ValueError("Neighbouring gaps must differ by a readable 3 mm")
    full = levels[0] + d["overfill"]
    rim = d["bottle_height"] - d["cut_height"]
    if rim - full < 1:
        raise ValueError("Leave at least 1 cm of bottle above the water")
    volume, centre = _water(d, full)
    bowl = pi * (d["bowl_radius"] - 0.4) ** 2 * (d["bowl_height"] - 0.45)
    if bowl < 1.5 * volume:
        raise ValueError("The bowl must hold all the water with room to spare")
    air = height - seat - d["card"] - d["bowl_height"]
    if air < 2:
        raise ValueError("The cap must hang at least 2 cm above the bowl")
    if min(width, depth) - 2 * d["card"] < 2 * d["bowl_radius"] + 1:
        raise ValueError("The bowl must slide into the box")
    # Loose bottle: it would have to climb over the edge of the hole.
    bottle = degrees(atan(d["roof_hole"] / 2 / (centre - seat)))
    # Whole clock: full bottle, light box 250 g on its base, empty bowl 150 g.
    masses = [(volume, height - seat + centre), (250, height / 2), (150, d["bowl_height"] / 2)]
    weight = sum(m for m, _ in masses)
    clock = degrees(atan(min(width, depth) / 2 / (sum(m * z for m, z in masses) / weight)))
    push = weight / 1000 * 9.81 * min(width, depth) / 2 / (height - seat + rim)
    if bottle < 30 or clock < 25:
        raise ValueError("The full clock must lean at least 25 degrees before it tips")
    marks = [round(v - seat, 1) for v in levels]
    print(f"Marks {marks} cm above the roof. Gaps {[round(10 * g) for g in gaps]} mm.")
    print(f"Water {volume:.0f} ml in a bowl of {bowl:.0f} ml. Cap {air:.2f} cm above the bowl, seat {seat:.2f} cm.")
    print(f"Loose bottle tips at {bottle:.0f} degrees, whole clock at {clock:.0f} degrees or {push:.1f} N at the rim.")


def _house(d, kraft):
    """Stand the box on its side with the open side to the child and cut the round hole in the roof."""
    width, depth, height = d["box"]
    card = d["card"]
    box("Floor", (0, 0, card / 2), (width, depth, card), kraft, 0.05)
    for side in (-1, 1):
        box("Side", (side * (width - card) / 2, 0, height / 2), (card, depth, height - 2 * card), kraft, 0.05)
    box("Back", (0, (depth - card) / 2, height / 2), (width - 2 * card, card, height - 2 * card), kraft, 0.05)
    roof = box("Roof", (0, 0, height - card / 2), (width, depth, card), kraft, 0.05)
    _bore(roof, height - card / 2, d["roof_hole"], card)


def _bottle(d, foot, clear, lid):
    """Hang the open bottle neck down and close its neck with the pierced cap."""
    wall, rim = d["wall"], d["bottle_height"] - d["cut_height"]
    count = 26
    span = d["shoulder_end"] - d["neck_end"]
    curve = [d["neck_end"] + span * i / count for i in range(count + 1)]
    # Close rings at the rim keep the long clear wall free of bent reflections.
    heights = [0.16, 0.2, *curve, d["shoulder_end"] + 0.1, rim - 0.05, rim]
    outside = [(_outer(d, z), foot + z) for z in heights]
    inside = [(_outer(d, z) - wall, foot + z) for z in reversed(heights)]
    _rings("Bottle", [*outside, *inside], clear, loop=True)
    r, high = d["cap"][0] / 2, d["cap"][1]
    inner = d["neck_diameter"] / 2 + 0.01
    cap = _rings("Cap", [(r, foot), (r, foot + high), (inner, foot + high), (inner, foot + 0.15)], lid)
    _bore(cap, foot + 0.075, d["opening_diameter"], 0.15)


def assemble() -> None:
    """Check the clock and show it full to the start line with water running into the bowl."""
    d = dimensions()
    seat = _seat(d)
    levels = _levels(d, seat)
    _check(d, seat, levels)
    height, card = d["box"][2], d["card"]
    foot, body = height - seat, d["bottle_diameter"] / 2
    rim = foot + d["bottle_height"] - d["cut_height"]
    bowl_r, bowl_h = d["bowl_radius"], d["bowl_height"]

    clear = material("Clear molded plastic", (0.53, 0.86, 1), (1, 1, 1), 0)
    clear_wall(clear)
    water = material("Water", (0.08, 0.51, 0.83), (1, 1, 1), 0)
    # A stronger tint keeps the waterline and the stream legible at card size.
    liquid(water, (0.3, 0.7, 0.92), ripple=0.02, transmission=0.3)
    kraft = material("Kraft box", (0.68, 0.41, 0.18), (18, 8, 3), 0.01)
    lid = material("Red plastic cap", (0.72, 0.1, 0.06), (1, 1, 1), 0, 0.25)
    teal = material("Deep teal plastic", (0.012, 0.27, 0.25), (1, 1, 1), 0, 0.18)
    tape = material("Masking tape", (0.98, 0.82, 0.35), (9, 9, 9), 0.002)
    ink = material("Marker ink", (0.028, 0.045, 0.06), (1, 1, 1), 0)

    _house(d, kraft)
    _bottle(d, foot, clear, lid)
    top = foot + levels[0]
    heights = [0.17 + (levels[0] - 0.17) * i / 60 for i in range(61)]
    fill = _rings("Water", [(_outer(d, z) - d["wall"] - 0.01, foot + z) for z in heights], water)
    if not isclose(max(v.co.z for v in fill.data.vertices), top, abs_tol=0.001):
        raise ValueError("The opening scene must show the starting level")
    # Tape covers the cut edge, and one strip on each side holds the bottle to the roof.
    edge = [(body + 0.04, rim - 0.9), (body + 0.04, rim + 0.04), (body - 0.16, rim + 0.04), (body - 0.16, rim - 0.9)]
    _rings("Tape on the cut edge", edge, tape, loop=True)
    for side in (-1, 1):
        strap = box("Side tape", (side * (body + 1.15), 0, height + 1.45), (0.08, 2, 3.9), tape, 0.02)
        strap.rotation_euler.y = -side * radians(40)
    box("Marking strip", (0, -body - 0.03, height + 9.1), (1.9, 0.1, 14), tape, 0.04)
    # Only the start line is visible. Later marks would give the answer away before the test.
    box("Start line", (0, -body - 0.1, top), (1.6, 0.05, 0.16), ink, 0.01)

    basin = [
        (bowl_r - 0.25, card),
        (bowl_r, card + 0.35),
        (bowl_r, card + bowl_h - 0.32),
        (bowl_r + 0.10, card + bowl_h - 0.16),
        (bowl_r + 0.06, card + bowl_h),
        (bowl_r - 0.4, card + bowl_h),
        (bowl_r - 0.4, card + 0.45),
    ]
    _rings("Molded plastic catch bowl", basin, teal)
    _rings("Collected water", [(bowl_r - 0.41, card + 0.46), (bowl_r - 0.41, card + 0.8)], water)
    # The stream is drawn thicker than the real one so that it shows.
    _rings("Stream", [(0.13, card + 0.7), (0.13, foot - 0.01)], water)

    surface = material("Warm off-white table", (0.82, 0.74, 0.57), (4, 4, 4), 0.006)
    box("Table", (0, 0, -0.5), (300, 300, 1), surface, 0)
    light((-20, -42, 45), (0, 0, 16), 13500, 25)
    light((25, 16, 50), (0, 0, 20), 7600, 22)
    light((0, -45, 14), (0, 0, 9), 2600, 14)
