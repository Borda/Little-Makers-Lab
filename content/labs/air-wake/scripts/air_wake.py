"""Build the tabletop air-wake setup and measure its sampling positions.

Purpose: Check the fixed thread positions and the fan travel for the can and no-can trials.
Scope: Read centimetres from the prepared lab geometry. The model shows an unopened drink can, two upright
    pencils in modelling clay and an upright cardboard fan. The thickened thread mesh depicts a hanging
    thread at rest so its location is visible in the print render.
Usage: Run make model air-wake or make render air-wake from the project root.
Outputs: Log measured spacings, free thread lengths and fan clearances. Leave the starting setup in Blender.
Failure: Raise an error before publishing a model if measured geometry does not match the setup.
Used by: The shared studio for the air-wake lab opening and preview.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, x, y, bottom, radius, height, finish, *, bevel=0.03, vertices=96):
    """Shape a vertical part with a rounded rim and a known base height."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices, radius=radius, depth=height, location=(x, y, bottom + height / 2)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    if bevel:
        rounding = obj.modifiers.new("Round edges", "BEVEL")
        rounding.width = bevel
        rounding.segments = 4
    for face in obj.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.5
    obj.modifiers.new("Restore flat ends", "WEIGHTED_NORMAL")
    return obj


def _can(d):
    """Build the sealed drink can with aluminium rims and a coloured body."""
    radius = d["can_diameter"] / 2
    height = d["can_height"]
    metal = material("Brushed aluminium", (0.66, 0.69, 0.71), (14, 14, 0.3), 0.009, 0.34)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.72
    teal = material("Deep teal printed ink", (0.007, 0.21, 0.26), (10, 10, 13), 0.003, 0.37)
    amber = material("Gold printed stripe", (0.94, 0.49, 0.029), (10, 10, 12), 0.002, 0.42)
    shell = _cylinder("Printed can", 0, 0, 0.24, radius, height - 0.45, teal, bevel=0.09)
    foot = _cylinder("Can foot", 0, 0, 0, radius - 0.28, 0.34, metal, bevel=0.09)
    lid = _cylinder("Sealed can lid", 0, 0, height - 0.32, radius - 0.22, 0.32, metal, bevel=0.075)
    stripe = _cylinder("Printed stripe", 0, 0, 2.8, radius + 0.005, 0.46, amber, bevel=0)
    tab = box("Pull tab", (-0.5, 0, height + 0.03), (1.7, 0.85, 0.06), metal, 0.025)
    return shell, foot, lid, stripe, tab


def _bounds(obj):
    """Measure finished world-space bounds after evaluating the mesh modifiers."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [(min(axis), max(axis)) for axis in zip(*(mesh.matrix_world @ Vector(v) for v in mesh.bound_box))]


def _check(label, measured, expected):
    """Reject a spacing mismatch while allowing single-precision mesh coordinates."""
    if not isclose(measured, expected, abs_tol=0.00005):
        raise ValueError(f"{label}: measured {measured:g} cm; expected {expected:g} cm")


def assemble() -> None:
    """Check thread alignment, obstacle clearances and fan positions before saving the start."""
    d = dimensions()
    shell, foot, lid, stripe, tab = _can(d)
    obstacle = (shell, foot, lid, stripe, tab)
    can_left, can_right = _bounds(shell)[0]
    _check("Can diameter", can_right - can_left, d["can_diameter"])
    _check("Can height", _bounds(lid)[2][1], d["can_height"])
    _check("Can foot contact", _bounds(foot)[2][0], 0)
    if d["edge_gap"] <= d["thread_length"] or d["base_radius"] >= d["edge_gap"]:
        raise ValueError("Keep the threads and their bases clear of the can")

    clay = material("Ochre modelling clay", (0.65, 0.29, 0.095), (5, 5, 5), 0.052)
    wood = material("Yellow painted wood", (0.9, 0.5, 0.04), (10, 10, 1.4), 0.004)
    marking = material("Yellow marking tape", (0.95, 0.6, 0.02), (14, 14, 14), 0.002)
    cotton = material("Claret thread", (0.46, 0.005, 0.023), (10, 10, 9), 0.008)
    lead = material("Dark graphite", (0.03, 0.035, 0.045), (10, 10, 10), 0)
    tape = material("Cream masking tape", (0.91, 0.79, 0.55), (14, 14, 14), 0.005)
    radius = d["pencil_radius"]
    height, length = d["thread_height"], d["thread_length"]
    near, far = can_left - d["edge_gap"], can_right + d["edge_gap"]
    if not d["base_height"] < height - length < height < d["pencil_height"]:
        raise ValueError("The threads must hang freely above the clay and attach below the pencil top")
    threads = []
    for x in (near, far):
        # The pencil is offset behind the thread, keeping both thread centres on the can centreline.
        y = radius + 0.04
        foot = _cylinder("Clay stand", x, y, 0, d["base_radius"], d["base_height"], clay, bevel=0.32)
        # The point sits in the clay, so only the blunt end shows.
        pencil = _cylinder("Pencil", x, y, 0.45, radius, d["pencil_height"] - 0.45, wood, vertices=48)
        _cylinder("Pencil lead", x, y, d["pencil_height"] - 0.2, 0.11, 0.21, lead, bevel=0, vertices=24)
        thread = _cylinder("Thread", x, 0, height - length, 0.04, length, cotton, bevel=0, vertices=24)
        tail = d["thread_under_tape"]
        box("Tape over thread end", (x, -0.035, height + tail / 2), (0.9, 0.10, tail + 0.1), tape, 0.017)
        (left, right), (front, back), (bottom, top) = _bounds(thread)
        threads.append((left + right) / 2)
        _check("Thread on can centreline", (front + back) / 2, 0)
        _check("Thread meets pencil surface", back, _bounds(pencil)[1][0])
        _check("Thread length", top - bottom, length)
        _check("Thread attachment height", top, height)
        _check("Stand touches table", _bounds(foot)[2][0], 0)
        if not _bounds(pencil)[2][0] < _bounds(foot)[2][1] < bottom:
            raise ValueError("The clay must support the pencil but leave the thread free")
    _check("Front spacing", can_left - threads[0], d["edge_gap"])
    _check("Rear spacing", threads[1] - can_right, d["edge_gap"])
    print(f"Threads: {length:g} cm long at {height:g} cm high, {d['edge_gap']:g} cm from each can edge")

    size, thickness = d["fan_size"], d["fan_thickness"]
    card = material("Sunflower corrugated card", (0.91, 0.57, 0.075), (0.4, 2.9, 15), 0.029)
    start = near - d["fan_gap"] - thickness / 2
    fan = box("Cardboard fan", (start, 0, size / 2 + 0.8), (thickness, size, size), card, 0.045)
    # Two strips of tape on the table show where every stroke starts and stops.
    for gap in (d["fan_gap"], d["fan_gap"] - d["fan_stroke"]):
        box("Stroke mark", (near - gap - 0.45, 0, 0.01), (0.9, 8, 0.02), marking, 0.005)
    # Check the same motion and rear observation point with the obstacle hidden and present.
    for with_can in (False, True):
        for part in obstacle:
            part.hide_render = not with_can
        for advance in (d["fan_stroke"], 0):
            fan.location.x = start + advance
            (_, face), (front, back), (bottom, top) = _bounds(fan)
            clearance = threads[0] - face
            _check("Fan clearance", clearance, d["fan_gap"] - advance)
            _check("Fan width", back - front, size)
            _check("Fan height", top - bottom, size)
            if clearance <= 0 or bottom <= 0 or not bottom < height - length < height < top:
                raise ValueError("Keep the fan clear of the table and threads and centred on the sampling height")
            print(f"{'Can present' if with_can else 'Control'}: fan-to-front gap {clearance:.2f} cm")

    table = material("Pale cool stone", (0.67, 0.76, 0.81), (4, 4, 4), 0.008)
    box("Table", (0, 0, -1), (250, 300, 2), table, 0.15)
    for position, power, size in [((-26, -28, 42), 15500, 25), ((12, 19, 38), 12000, 24)]:
        light(position, (-9, 0, 6), power, size)
