"""Build the two glasses of leaf discs at the start and check the lamp, the box and the syringe.

Purpose: Check that ten discs lie in each glass under the same depth of soda water, that the lamp hangs a set distance
    over glass A, that a box fits over glass B, that a disc passes the straw and the syringe barrel, and that the
    syringe has room to pull a vacuum.
Scope: Work in centimetres from the prepared geometry. Discs are flat cylinders. The leaf is a flat outline with a
    midrib. The model freezes the start with every disc on the glass floor. It does not simulate gas, floating, heat or
    light. Disc size, solution depth and lamp distance are design values that need a physical trial.
Usage: Run make model sunlit-leaf-discs or make render sunlit-leaf-discs from the project root.
Outputs: Print measurements and leave glass A under the lamp and glass B under a box in the shared Blender studio.
Failure: Reject overlapping discs, a lamp off the target distance, a box that does not clear the glass, a disc that
    does not pass the straw or the barrel, a leaf with too few punch positions or a syringe without headroom.
Used by: The studio for the leaf discs card and the chapter preview.
"""

from math import cos, hypot, isclose, pi, sin, tau

import bmesh
import bpy
from geometry import beveled_cylinder, flat_disc, mesh_object
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

_SEGMENTS = 96


def _vessel(name, profile, finish):
    """Join circular sections into a closed vessel or a liquid column."""
    n = _SEGMENTS
    vertices = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4 and abs(face.normal.z) < 0.85
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _volume(obj):
    """Measure the enclosed volume of a closed mesh in millilitres."""
    cut = bmesh.new()
    try:
        cut.from_mesh(obj.data)
        return cut.calc_volume()
    finally:
        cut.free()


def _positions(count, radius_step, pitch):
    """Place discs in rings around the glass centre, nearest ring first."""
    spots = [(0.0, 0.0)]
    ring, per_ring = 1, 6
    while len(spots) < count:
        for i in range(per_ring):
            angle = tau * i / per_ring + ring * 0.5
            spots.append((ring * radius_step * cos(angle), ring * radius_step * sin(angle)))
        ring, per_ring = ring + 1, per_ring + 3
    return spots[:count]


def _glass(d, cx, finish, solution):
    """Stand one clear glass with its soda water and return the floor and the water level."""
    r, wall, height = d["glass_radius"], d["wall"], d["glass_height"]
    outer = r + wall
    glass = _vessel("Clear glass", [(outer, 0), (outer, height), (r, height), (r, wall)], finish)
    glass.location.x = cx
    area = pi * r**2
    level = wall + d["solution_ml"] / area
    fill = _vessel("Soda water", [(r - 0.002, wall), (r - 0.002, level)], solution)
    fill.location.x = cx
    measured = _volume(fill)
    if not isclose(measured, d["solution_ml"], rel_tol=0.01):
        raise ValueError(f"Solution measures {measured:.1f} ml, expected {d['solution_ml']:g} ml")
    capacity = area * (height - wall)
    if d["solution_ml"] > capacity / 2:
        raise ValueError("Fill the glass no more than half so the discs have room above them")
    return level, capacity


def _discs(d, cx, finish):
    """Lay the discs on the glass floor and check that they neither touch each other nor the wall."""
    r, wall, size = d["glass_radius"], d["wall"], d["disc_diameter"]
    spots = _positions(d["discs_per_glass"], size + d["disc_gap"], size)
    for i, (x, y) in enumerate(spots):
        flat_disc(
            "Leaf disc", (cx + x, y, wall + d["disc_thickness"] / 2), size / 2, d["disc_thickness"], finish, sides=24
        )
        for u, v in spots[:i]:
            if hypot(x - u, y - v) < size + d["disc_gap"] - 1e-6:
                raise ValueError("Two discs overlap")
    reach = max(hypot(x, y) for x, y in spots) + size / 2
    if reach >= r - 0.2:
        raise ValueError("The discs must lie clear of the glass wall")
    return reach


def _lamp(d, cx, level, head_finish, body):
    """Hang the lamp head the set distance over the water and check that it covers the glass."""
    head_z = level + d["lamp_distance"]
    thick, radius = d["lamp_thickness"], d["lamp_radius"]
    outer = d["glass_radius"] + d["wall"]
    top = head_z + thick
    arm_z = top + 5.5
    flat_disc("LED panel", (cx, 0, head_z + thick / 2), radius, thick, body, sides=64)
    flat_disc("LED light", (cx, 0, head_z - 0.02), radius - 0.4, 0.06, head_finish, sides=64)
    base_x = cx - 10
    flat_disc("Lamp base", (base_x, 0, 0.5), 5, 1, body, sides=48)
    box("Lamp pole", (base_x, 0, arm_z / 2), (0.9, 0.9, arm_z), body, 0.2)
    box("Lamp arm", ((base_x + cx) / 2, 0, arm_z), (abs(cx - base_x) + 0.9, 0.9, 0.9), body, 0.2)
    box("Lamp neck", (cx, 0, (top + arm_z) / 2), (0.9, 0.9, arm_z - top), body, 0.2)
    if radius < outer:
        raise ValueError("The lamp head must be wider than the glass")
    rim = d["glass_height"]
    if head_z - rim < 5:
        raise ValueError("Keep the lamp head clear of the rim")
    return head_z, base_x - 5


def _cover(d, cx, finish):
    """Stand an open-bottomed cardboard box over glass B and check its clearances."""
    inner, height, wall = d["box_inner"], d["box_inner_height"], d["box_wall"]
    outer = d["glass_radius"] + d["wall"]
    side = (inner + wall) / 2
    box("Box top", (cx, 0, height + wall / 2), (inner + 2 * wall, inner + 2 * wall, wall), finish, 0.05)
    for sign in (-1, 1):
        box("Box side", (cx + sign * side, 0, height / 2), (wall, inner + 2 * wall, height), finish, 0.05)
        box("Box face", (cx, sign * side, height / 2), (inner, wall, height), finish, 0.05)
    sides = (inner - 2 * outer) / 2
    above = height - d["glass_height"]
    if sides < 1 or above < 1:
        raise ValueError("The box must clear the glass by 1 cm at the sides and on top")
    return sides, above, inner + 2 * wall


def _leaf(d, cx, cy, finish, rib):
    """Draw a flat spinach leaf with a midrib and count the discs it can give."""
    length, width = d["leaf_length"], d["leaf_width"]

    def half(x):
        t = x / length + 0.5
        return width / 2 * sin(pi * min(max(t, 0), 1)) ** 0.8

    steps = 24
    top = [(x := length * (i / steps - 0.5), half(x)) for i in range(steps + 1)]
    outline = top + [(x, -y) for x, y in reversed(top[1:-1])]
    leaf = mesh_object(
        "Spinach leaf", [(cx + x, cy + y, 0.03) for x, y in outline], [tuple(range(len(outline)))], finish
    )
    box("Midrib", (cx, cy, 0.05), (length * 0.9, 0.18, 0.04), rib, 0.01)
    pitch, margin, clear = d["punch_pitch"], d["leaf_margin"], d["midrib_clear"]
    count = 0
    for i in range(-int(length / pitch), int(length / pitch) + 1):
        for j in range(-int(width / pitch), int(width / pitch) + 1):
            x, y = i * pitch, j * pitch
            if abs(y) >= clear and abs(y) + margin <= half(x) and abs(x) <= length / 2 - margin:
                count += 1
    needed = d["discs_cut"]
    if 2 * count < needed or needed < 2 * d["discs_per_glass"]:
        raise ValueError(f"Two leaves give {2 * count} punch positions, {needed} needed to fill both glasses")
    return leaf, count


def _syringe(d, x0, y, glass, plastic):
    """Lay the syringe with its plunger at the loaded mark and check disc passage and vacuum headroom."""
    r, wall = d["syringe_radius"], d["syringe_wall"]
    area = pi * r**2
    length = d["syringe_ml"] / area
    barrel = _vessel("Syringe barrel", [(r + wall, 0), (r + wall, length), (r, length), (r, 0.3)], glass)
    barrel.rotation_euler.y = pi / 2
    barrel.location = (x0, y, r + wall)
    beveled_cylinder("Syringe tip", (x0 - 0.7, y, r + wall), 0.35, 1.4, plastic, horizontal=True)
    for sign in (-1, 1):
        box("Finger flange", (x0 + length + 0.15, y + sign * (r + 0.9), r + wall), (0.3, 1.8, 0.6), plastic, 0.08)
    load = d["syringe_load_ml"]
    stop = x0 + 0.3 + load / area
    beveled_cylinder("Plunger stopper", (stop, y, r + wall), r - 0.03, 0.8, plastic, horizontal=True)
    rod_end = x0 + length + 3
    beveled_cylinder("Plunger rod", ((stop + rod_end) / 2, y, r + wall), 0.3, rod_end - stop, plastic, horizontal=True)
    beveled_cylinder("Plunger thumb pad", (rod_end, y, r + wall), 1.1, 0.35, plastic, horizontal=True)
    disc = d["disc_diameter"]
    if not d["syringe_tip_bore"] < disc < 2 * r:
        raise ValueError("A disc must pass the open barrel but not the tip bore")
    discs = d["discs_cut"] * pi * (disc / 2) ** 2 * d["disc_thickness"]
    room = d["syringe_ml"] - load - discs
    if room < 8:
        raise ValueError("Leave at least 8 ml of draw for the vacuum")
    return length, room


def _straw_and_punch(d, x, y, finish):
    """Lay the straw that punches the discs and check that a disc fits its bore."""
    bore = d["straw_radius"] - 0.02
    if d["disc_diameter"] > 2 * bore:
        raise ValueError("The straw bore must be at least as wide as the disc")
    beveled_cylinder(
        "Drinking straw", (x, y, d["straw_radius"]), d["straw_radius"], d["straw_length"], finish, horizontal=True
    )
    return bore


def assemble() -> None:
    """Check the start for both glasses, then stage the table for the opening view."""
    d = dimensions()
    clear = material("Clear glass", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.09)
    clear_wall(clear)
    water = material("Soda water", (0.60, 0.85, 0.92), (1, 1, 1), 0, 0.06)
    liquid(water, ripple=0)
    green = material("Spinach green", (0.07, 0.42, 0.05), (9, 6, 9), 0.02, 0.5)
    rib = material("Pale rib", (0.55, 0.68, 0.30), (3, 3, 3), 0.008)
    cardboard = material("Cardboard", (0.62, 0.43, 0.24), (10, 10, 10), 0.012)
    plastic = material("White plastic", (0.9, 0.9, 0.86), (8, 8, 8), 0.004, 0.4)
    straw = material("Blue straw", (0.04, 0.33, 0.75), (20, 20, 20), 0.004, 0.3)
    body = material("Warm white lamp", (0.82, 0.8, 0.74), (9, 9, 9), 0.005, 0.35)
    led = material("LED panel", (1, 0.97, 0.88), (4, 4, 4), 0.001)
    shader = led.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Emission Color"].default_value = (1, 0.96, 0.85, 1)
    shader.inputs["Emission Strength"].default_value = 18
    table = material("Slate blue table", (0.22, 0.38, 0.5), (5, 5, 5), 0.013)

    a, b = -d["spacing"] / 2, d["spacing"] / 2
    discs = []
    for cx in (a, b):
        level, capacity = _glass(d, cx, clear, water)
        reach = _discs(d, cx, green)
        discs.append(reach)
    depth = level - d["wall"]
    if not isclose(level, d["ruler_level"], abs_tol=0.05) or 2 * d["solution_ml"] > d["mix_ml"]:
        raise ValueError(
            f"The water stands {level:.2f} cm above the table or the jug holds too little for both glasses"
        )
    print(
        f"Two glasses, each {d['solution_ml']:g} ml of soda water {depth:.2f} cm deep in {capacity:.0f} ml, {level:.2f} cm above the table, "
        f"{d['discs_per_glass']} discs each lie within {max(discs):.2f} cm of the centre"
    )

    head_z, _ = _lamp(d, a, level, led, body)
    print(
        f"Lamp head {head_z - level:.2f} cm above the water of glass A, {head_z - d['glass_height']:.1f} cm above its rim"
    )
    sides, above, outer = _cover(d, b, cardboard)
    print(f"Box {outer:.1f} cm wide over glass B: {sides:.2f} cm clear at the sides and {above:.1f} cm above")
    if b - outer / 2 - (a + d["lamp_radius"]) < 3:
        raise ValueError("Keep the lamp head and the box apart")

    _, count = _leaf(d, 10, -15, green, rib)
    length, room = _syringe(d, -15, -16, clear, plastic)
    bore = _straw_and_punch(d, -3, -21, straw)
    print(
        f"Leaf {d['leaf_length']:g} by {d['leaf_width']:g} cm gives {count} punch positions; straw bore {2 * bore:.2f} cm "
        f"holds a {d['disc_diameter']:g} cm disc; syringe barrel {length:.2f} cm for {d['syringe_ml']:g} ml, {room:.1f} ml spare"
    )
    box("Table", (0, 0, -1), (140, 130, 2), table, 0.1)
    target = (-5, 0, 10)
    light((-30, -24, 30), target, 17000, 16)
    light((16, 14, 26), target, 12000, 14)
    light((20, -26, 12), target, 3000, 12)
