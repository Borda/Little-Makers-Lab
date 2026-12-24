"""Build the nail electromagnet on a table and check both coils against the 2 m of bell wire.

Purpose: Check that 10 and 20 single-layer turns fit the nail with a bare tip, that the coil and both leads use
    exactly the 2 m of wire, and that the AA holder sits well away from the nail with the circuit open.
Scope: Work in centimetres from the prepared geometry. The nail lies on its head and coil. The coil is an ideal
    helix of touching turns. The leads lie on the table as straight runs with flat loops of slack. The view
    freezes the open circuit before a trial. It does not simulate current, heating or magnetism.
Usage: Run make model nail-electromagnet or make render nail-electromagnet from the project root.
Outputs: Print measurements and leave the 20-turn coil, the open circuit and both dishes in the shared studio.
Failure: Reject a coil that covers the tip, wire that runs short, a holder too close or a closed circuit.
Used by: The studio for the nail electromagnet card and the chapter preview.
"""

from itertools import pairwise
from math import atan, cos, dist, isclose, pi, sin

import bpy
from geometry import beveled_cylinder, check_length, insulated_lead
from mathutils import Vector
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the evaluated surface in world space, including swept curves."""
    graph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    points = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
    evaluated.to_mesh_clear()
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _wire(name, points, radius, finish):
    """Sweep a round wire along straight segments and return the object and its centre-line length."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, co in zip(path.points, points):
        point.co = (*co, 1)
    curve.materials.append(finish)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    return obj, sum(dist(a, b) for a, b in pairwise(points))


def _nail(d, steel):
    """Model the nail along +x with its head at the origin and return its parts and pivot."""
    r, head = d["shank_diameter"] / 2, d["head_diameter"] / 2
    axis = head
    shank = d["nail_length"] - d["head_thickness"] - d["point_length"]
    parts = [
        beveled_cylinder(
            "Nail head", (d["head_thickness"] / 2, 0, axis), head, d["head_thickness"], steel, horizontal=True
        ),
        beveled_cylinder("Nail shank", (d["head_thickness"] + shank / 2, 0, axis), r, shank, steel, horizontal=True),
    ]
    tip = d["nail_length"] - d["point_length"] / 2
    bpy.ops.mesh.primitive_cone_add(
        vertices=48, radius1=r, radius2=0, depth=d["point_length"], location=(tip, 0, axis), rotation=(0, pi / 2, 0)
    )
    parts.append(bpy.context.object)
    parts[-1].name = "Nail point"
    parts[-1].data.materials.append(steel)
    pivot = bpy.data.objects.new("Nail pivot", None)
    bpy.context.collection.objects.link(pivot)
    for part in parts:
        part.parent = pivot
    return parts, pivot, axis


def _coil(d, turns, axis, insulation):
    """Wind touching turns from the tape near the point towards the head in the nail's own frame."""
    pitch = d["wire_diameter"]
    radius = d["shank_diameter"] / 2 + pitch / 2
    x0 = d["nail_length"] - d["coil_start"]
    steps = 24 * turns
    points = [
        (x0 - pitch * i / 24, radius * sin(2 * pi * i / 24), axis + radius * cos(2 * pi * i / 24))
        for i in range(steps + 1)
    ]
    coil, length = _wire(f"Coil {turns} turns", points, pitch / 2, insulation)
    bare = d["coil_start"] - d["tape_width"]
    if bare < d["free_tip"]:
        raise ValueError("The tape must leave the tip bare for the clips")
    if x0 - pitch * d["most_turns"] < d["grip"]:
        raise ValueError("The longest coil must leave room to hold the nail by its head")
    print(f"{turns} turns: coil {pitch * turns:.2f} cm long, {length:.1f} cm of wire, tip bare {bare:.2f} cm")
    return coil, length, points[0], points[-1]


def _rest(parts, coil, pivot, axis, d):
    """Tip the nail until the head rim and the coil both touch the table, then check the contact."""
    coil_radius = d["shank_diameter"] / 2 + d["wire_diameter"]
    pivot.rotation_euler.y = atan((axis - coil_radius) / (d["nail_length"] - d["coil_start"]))
    bpy.context.view_layer.update()
    low = min(_bounds(part)[2][0] for part in parts)
    pivot.location.z -= low
    bpy.context.view_layer.update()
    if not isclose(_bounds(coil)[2][0], 0, abs_tol=0.02):
        raise ValueError("The nail must rest on its head and coil")
    print(f"Nail tilted {pivot.rotation_euler.y * 180 / pi:.1f} degrees, resting on head and coil")


def _route(start, side, end, target, loop_x, rounds, wire):
    """Run a lead down to the table, lay its slack as stacked loops on the given side and run on to its end."""
    corner = (start[0], start[1] + 1.5 * side, 0.055)
    via = (loop_x, corner[1], corner[2])
    path = [start, corner, via, end]
    used = sum(dist(a, b) for a, b in pairwise(path))
    if used > target:
        raise ValueError("The lead is too short to reach the holder")
    sides = 48
    radius = (target - used) / (2 * sides * rounds * sin(pi / sides))
    x, y, z = via
    loop = [
        (x + radius * sin(2 * pi * i / sides), y + side * radius * (1 - cos(2 * pi * i / sides)), z + wire * i / sides)
        for i in range(sides * rounds + 1)
    ]
    return path[:2] + loop + path[3:], radius


def _holder(d, plastic, cell):
    """Place the open AA holder with its two leads and return the stripped lead tips."""
    (w, depth, h), (x, y) = d["holder"], d["holder_at"]
    box("AA holder", (x, y, h / 2), (w, depth, h), plastic, 0.12)
    beveled_cylinder("AA cell", (x, y, h - 0.25), d["cell_diameter"] / 2, d["cell_length"], cell, horizontal=True)
    red = material("Red lead", (0.75, 0.05, 0.03), (20, 20, 20), 0.002, 0.4)
    black = material("Black lead", (0.03, 0.03, 0.035), (20, 20, 20), 0.002, 0.4)
    tips = []
    for side, finish in ((-1, red), (1, black)):
        base = (x + w / 2, y + side * depth / 4, 0.4)
        tip = (base[0] + d["holder_lead"], y + side * 2.5, 0.1)
        insulated_lead("Holder lead", [base, ((base[0] + tip[0]) / 2, tip[1], 0.1), tip], finish)
        tips.append(tip)
    return tips


def _flat_clip(d, centre, angle, z, steel):
    """Lay one paper clip flat in a dish as two nested loops of steel wire."""
    half, wide = d["clip_length"] / 2 - d["clip_width"] / 2, d["clip_width"] / 2
    points = []
    for x, r, start in ((half, wide, -pi / 2), (-half + 0.2, wide - 0.12, pi / 2), (half - 0.4, wide - 0.24, -pi / 2)):
        points += [(x + r * cos(start + pi * i / 12), r * sin(start + pi * i / 12)) for i in range(13)]
    c, s = cos(angle), sin(angle)
    world = [(centre[0] + c * px - s * py, centre[1] + s * px + c * py, z) for px, py in points]
    return _wire("Steel paper clip", world, d["clip_wire"] / 2, steel)[0]


def _dishes(d, steel, ceramic):
    """Set the dish with the clip pile beside an empty dish and check every clip lies inside."""
    rim = d["bowl_diameter"] / 2
    for name, (x, y) in (("Clip dish", d["clip_bowl_at"]), ("Empty dish", d["empty_bowl_at"])):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96, radius=rim, depth=d["bowl_height"], location=(x, y, d["bowl_height"] / 2)
        )
        dish = bpy.context.object
        dish.name = name
        dish.data.materials.append(ceramic)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96, radius=rim - 0.3, depth=d["bowl_height"], location=(x, y, d["bowl_height"] / 2 + 0.3)
        )
        hollow = bpy.context.object
        cut = dish.modifiers.new("Hollow", "BOOLEAN")
        cut.object = hollow
        bpy.context.view_layer.objects.active = dish
        bpy.ops.object.modifier_apply(modifier="Hollow")
        bpy.data.objects.remove(hollow, do_unlink=True)
    cx, cy = d["clip_bowl_at"]
    for i in range(d["clips"]):
        a = 2 * pi * i / d["clips"]
        clip = _flat_clip(d, (cx + 1.6 * cos(a), cy + 1.6 * sin(a)), a * 1.7, 0.35 + i * d["clip_wire"], steel)
        (x0, x1), (y0, y1), _ = _bounds(clip)
        if max(dist((x, y), (cx, cy)) for x in (x0, x1) for y in (y0, y1)) > rim - 0.3:
            raise ValueError("Every clip must lie inside the dish")
    print(f"{d['clips']} clips inside the {d['bowl_diameter']:g} cm dish, empty dish beside it")


def _leads(d, pivot, start, end, coil_length, insulation, tips):
    """Route both leads, check the 2 m budget, the holder clearance and the open contact."""
    world = [pivot.matrix_world @ Vector(p) for p in (start, end)]
    a_tip, b_end = Vector(tips[0]), Vector(tips[1]) + Vector((d["contact_gap"], 0, 0))
    lead_a, ra = _route(tuple(world[0]), -1, tuple(a_tip), d["lead_a"], world[0].x - 3, 1, d["wire_diameter"])
    lead_b_length = d["wire_length"] - d["lead_a"] - coil_length
    lead_b, rb = _route(
        tuple(world[1]), 1, tuple(b_end), lead_b_length, world[1].x, d["slack_loops"], d["wire_diameter"]
    )
    print(f"Slack loops: {ra:.1f} cm radius in front, {rb:.1f} cm radius behind the nail")
    _, a_len = _wire("Lead to holder", lead_a, d["wire_diameter"] / 2, insulation)
    _, b_len = _wire("Free lead", lead_b, d["wire_diameter"] / 2, insulation)
    check_length("Bell wire", round(a_len + coil_length + b_len, 2), d["wire_length"])
    gap = dist(b_end, tips[1])
    clearance = dist(d["holder_at"], (world[0].x, world[0].y))
    if gap < d["contact_gap"] - 0.01 or clearance < d["holder_clearance"]:
        raise ValueError("Keep the circuit open and the holder away from the nail")
    print(f"Leads {a_len:.1f} cm and {b_len:.1f} cm, holder {clearance:.1f} cm from the nail, open gap {gap:.1f} cm")


def assemble() -> None:
    """Check both coils, then keep the 20-turn electromagnet with the circuit open for the opening view."""
    d = dimensions()
    steel = material("Bright steel", (0.68, 0.74, 0.79), (15, 15, 16), 0.002, 0.24)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.56
    insulation = material("Orange bell wire", (0.9, 0.36, 0.08), (18, 18, 18), 0.002, 0.38)
    parts, pivot, axis = _nail(d, steel)
    for turns in d["turns"]:
        coil, length, start, end = _coil(d, turns, axis, insulation)
        coil.parent = pivot
        if turns != d["turns"][-1]:
            print(f"{turns} turns leave {d['wire_length'] - d['lead_a'] - length:.1f} cm for the free lead")
            bpy.data.objects.remove(coil, do_unlink=True)
    tape_x = d["nail_length"] - d["coil_start"] + d["tape_width"] / 2
    yellow = material("Yellow tape", (0.9, 0.55, 0.08), (16, 16, 16), 0.002, 0.5)
    tape = beveled_cylinder(
        "Tape", (tape_x, 0, axis), d["shank_diameter"] / 2 + 0.05, d["tape_width"], yellow, horizontal=True
    )
    tape.parent = pivot
    _rest(parts, coil, pivot, axis, d)
    plastic = material("Black holder", (0.05, 0.05, 0.06), (14, 14, 14), 0.003, 0.5)
    cell = material("Blue AA cell", (0.06, 0.2, 0.55), (16, 16, 16), 0.002, 0.3)
    tips = _holder(d, plastic, cell)
    _leads(d, pivot, start, end, length, insulation, tips)
    ceramic = material("Turquoise glazed earthenware", (0.08, 0.46, 0.49), (11, 11, 11), 0.004, 0.28)
    _dishes(d, steel, ceramic)
    kitchen_table(70, 50, material("Blue mat", (0.075, 0.16, 0.23), (12, 12, 12), 0.004))
    light((-10, -40, 45), (4, -4, 0), 26000, 30)
    light((30, 20, 35), (8, -4, 0), 14000, 25)
