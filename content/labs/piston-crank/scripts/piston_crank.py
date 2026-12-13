"""Model a hand-turned cardboard crank, connecting rod and guided piston.

Purpose: Check the assembled layers and compare the two pin offsets in the printable activity.
Scope: Use centimetres from out/geometry.json. Sample rigid poses and measure the guide clearances
    and end positions. Fasteners use a cylindrical envelope through each punched hole. Card flex,
    friction and the slight unevenness of the folded legs under the base are outside this model.
Usage: Run make model piston-crank or make render piston-crank from the repository root.
Outputs: Populate the shared Blender studio with a single raised crank pose and log the fit results.
Failure: Reject dimensions that cannot accommodate the full slider travel or the fastener stack.
Used by: The local book builder via tools/studio.py.
"""

from math import atan2, cos, dist, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the finished mesh in tabletop coordinates, including rounded edges."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _round_part(name, x, y, z, radius, height, finish):
    """Create a vertical cylinder for a punch, pin or round head."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=height, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    if finish:
        obj.data.materials.append(finish)
    return obj


def _ink_shape(name, x, y, z, outline, finish):
    """Lay a flat patch of marker colour on top of the cardboard."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x + u, y + v, z) for u, v in outline], [], [tuple(range(len(outline)))])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _punch(part, x, d):
    """Punch a through-hole at a local offset before moving the cardboard."""
    tool = _round_part(
        "Punch", part.location.x + x, part.location.y, part.location.z, d["hole"] / 2, 2 * d["card"], None
    )
    cut = part.modifiers.new("Pin hole", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.object = tool
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_move_to_index(modifier=cut.name, index=0)
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(tool, do_unlink=True)


def _pin(x, y, bottom, top, d, metal, tape):
    """Fold the unused leg length across the underside and cover it with tape."""
    if not d["pin_width"] < d["hole"] < 2 * d["head_radius"]:
        raise ValueError("The pin must turn in the hole without losing its head")
    shaft = top - bottom
    leg = d["pin_length"] - shaft
    if not 0.35 < leg < 1:
        raise ValueError("Pin legs must fold flat within the part")
    _round_part("Pin", x, y, (top + bottom) / 2, d["pin_width"] / 2, shaft, metal)
    head = _round_part("Brass head", x, y, top + d["head_height"] / 2, d["head_radius"], d["head_height"], metal)
    bevel = head.modifiers.new("Smooth rim", "BEVEL")
    bevel.width = 0.05
    bevel.segments = 4
    box("Spread legs", (x, y, bottom - 0.015), (0.18, 2 * leg, 0.03), metal, 0.01)
    box("Safety tape", (x, y, bottom - 0.04), (0.7, 2 * leg + 0.12, 0.02), tape, 0.005)
    return head


def _check(label, measured, expected):
    """Allow only Blender's coordinate rounding when comparing centimetres."""
    if not isclose(measured, expected, abs_tol=1e-5):
        raise ValueError(f"{label}: measured {measured} cm, expected {expected} cm")


def assemble() -> None:
    """Check both crank radii, then keep the outer setting for the illustration."""
    d = dimensions()
    kraft = material("Reclaimed carton", (0.69, 0.44, 0.21), (7, 22, 12), 0.028)
    teal = material("Teal card", (0.008, 0.32, 0.34), (22, 18, 14), 0.018)
    red = material("Poppy card", (0.88, 0.096, 0.036), (9, 20, 20), 0.018)
    blue = material("Blue card", (0.035, 0.27, 0.58), (15, 18, 18), 0.018)
    yellow = material("Marigold card", (1, 0.59, 0.02), (18, 16, 16), 0.018)
    metal = material("Brass", (0.9, 0.52, 0.12), (10, 10, 10), 0.002, 0.28)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.68
    tape = material("Paper tape", (1, 0.82, 0.41), (14, 14, 14), 0.008)
    graphite = material("Pencil", (0.13, 0.08, 0.04), (24, 24, 24), 0.002)
    width, depth = d["board"]
    t = d["card"]
    origin = d["origin"] - width / 2
    board = box("Base", (0, 0, t / 2), (width, depth, t), kraft, 0.035)
    _punch(board, origin, d)
    for start, end in ((-width / 2, origin - 0.2), (origin + 0.2, width / 2)):
        box("Centre line", ((start + end) / 2, 0, t), (end - start, 0.038, 0.006), graphite, 0)
    length, breadth = d["rail"]
    rx = (width - length) / 2
    rails = []
    for side in (-1, 1):
        outside = side * (d["channel"] / 2 + breadth)
        rails.append(box("Guide", (rx, outside - side * breadth / 2, 1.5 * t), (length, breadth, t), teal, 0.028))
        for z, sign in ((t, 1), (2 * t, -1)):
            box("Tape", (rx, outside + sign * side * 0.35, z + 0.01), (length - 0.15, 0.7, 0.02), tape, 0.008)
        box("Tape fold", (rx, outside, 1.5 * t), (length - 0.15, 0.02, t), tape, 0.006)
    lower, upper = map(_bounds, rails)
    _check("Guide width", upper[1][0] - lower[1][1], d["channel"])
    land = _bounds(board)
    # Leave space for the paper tape and flattened fastener legs under all moving parts.
    bottom = land[2][1] + 0.05
    crank = box("Crank", (origin, 0, bottom + t / 2), (*d["crank"], t), red, 0.035)
    for x in [0, *d["offsets"]]:
        _punch(crank, x, d)
    piston = box("Piston", (0, 0, bottom + t / 2), (*d["piston"], t), blue, 0.032)
    tip = d["piston"][0] / 2 - d["piston_inset"]
    _punch(piston, -tip, d)
    rod = box("Connecting rod", (0, 0, bottom + 2.5 * t), (*d["rod"], t), yellow, 0.026)
    span = d["rod"][0] - 2 * d["rod_inset"]
    for sign in (-1, 1):
        _punch(rod, sign * span / 2, d)
    hub = _pin(origin, 0, 0, _bounds(crank)[2][1], d, metal, tape)
    clearance = _bounds(rod)[2][0] - _bounds(hub)[2][1]
    if clearance <= 0:
        raise ValueError("Rod catches on the fixed pin")
    sweep = dist((0, 0), d["crank"]) / 2
    if sweep >= min(origin - land[0][0], lower[0][0] - origin, depth / 2):
        raise ValueError("Crank reaches a rail or the edge of the base")
    for radius in d["offsets"]:
        if radius <= d["head_radius"] + d["spacer"] / sqrt(2):
            raise ValueError("A spacer corner may catch the fixed head")
        positions = []
        # Include both dead centres and end on a pose with all joints visible.
        for index in range(-10, 2):
            angle = index * pi / 6
            crank.rotation_euler.z = angle
            x, y = origin + radius * cos(angle), radius * sin(angle)
            joint = x + sqrt(span**2 - y**2)
            piston.location.x = joint + tip
            rod.location.xy = ((x + joint) / 2, y / 2)
            rod.rotation_euler.z = atan2(-y, joint - x)
            (left, right), (near, far), height = _bounds(piston)
            if not (lower[0][0] < left < right < lower[0][1] and lower[1][1] < near < far < upper[1][0]):
                raise ValueError("Piston leaves its guide")
            positions.append(right - land[0][0])
            for local, target in ((-span / 2, (x, y)), (span / 2, (joint, 0))):
                end = rod.matrix_world @ Vector((local, 0, 0))
                _check("Rod pin alignment", dist(end.xy, target), 0)
            pin = crank.matrix_world @ Vector((radius, 0, 0))
            _check("Crank pin alignment", dist(pin.xy, (x, y)), 0)
        _check("Stroke", max(positions) - min(positions), 2 * radius)
        # Check the on-rail play target with the same edge used for the stroke measurement.
        fish = width - d["fish_from_right"]
        reaches = max(positions) >= fish
        if reaches != (radius == max(d["offsets"])):
            raise ValueError("The fish must be reached only with the outer hole")
        print(
            f"Offset {radius:g} cm: piston edge {min(positions):.2f} to {max(positions):.2f} cm, "
            f"side gap {upper[1][0] - far:.2f} cm, rod clears hub by {clearance:.2f} cm, "
            f"fish mark at {fish:.2f} cm {'reached' if reaches else 'out of reach'}"
        )
    for px, py in ((x, y), (joint, 0)):
        spacer = box("Spacer", (px, py, bottom + 1.5 * t), (d["spacer"], d["spacer"], t), kraft, 0.012)
        _punch(spacer, 0, d)
        _check("Spacer base", _bounds(spacer)[2][0], height[1])
        _check("Spacer top", _bounds(spacer)[2][1], _bounds(rod)[2][0])
        _pin(px, py, bottom, _bounds(rod)[2][1], d, metal, tape)

    # The artwork sits on the original parts and travels with the right edge of the slider.
    green = material("Leaf green pencil", (0.29, 0.66, 0.10), (26, 24, 25), 0.004)
    white = material("Cream pencil", (0.98, 0.92, 0.71), (24, 24, 24), 0.002)
    croc = (
        (-4.65, -0.75),
        (-4.65, 0.45),
        (-4.4, 1.27),
        (-3.82, 1.56),
        (-3.25, 1.55),
        (-2.72, 1.0),
        (-0.75, 1.0),
        (-0.23, 0.88),
        (-0.05, 0.55),
        (-0.05, -0.1),
        (-2.55, -0.4),
        (-0.14, -0.7),
        (-0.21, -1.27),
        (-0.68, -1.58),
        (-3.5, -1.57),
        (-4.28, -1.29),
    )
    if not all(left <= right + u <= right and near < v < far for u, v in croc):
        raise ValueError("The crocodile artwork crosses the slider edges")
    z = height[1] + 0.006
    _ink_shape("Crocodile head", right, 0, z, croc, green)
    for position in (-1.6, -0.8):
        _ink_shape("Crocodile tooth", right + position, -0.26, z + 0.008, [(-0.2, 0), (0.2, 0), (0, -0.3)], white)
    _round_part("Eye white", right - 3.55, 0.68, z + 0.008, 0.47, 0.006, white)
    _round_part("Eye pupil", right - 3.4, 0.68, z + 0.014, 0.19, 0.006, graphite)
    _round_part("Snout dot", right - 0.5, 0.42, z + 0.008, 0.15, 0.006, graphite)
    fish_x, fish_y = fish - width / 2, -(d["channel"] / 2 + 0.57)
    fish_shape = [(-0.8, 0), (-1.38, 0.4), (-2.05, 0.19), (-2.55, 0.46), (-2.55, -0.46), (-2.05, -0.19), (-1.38, -0.38)]
    if not all(
        lower[0][0] <= fish_x + u <= lower[0][1] and lower[1][0] < fish_y + v < lower[1][1] for u, v in fish_shape
    ):
        raise ValueError("The fish artwork crosses the rail edges")
    _ink_shape("Fish", fish_x, fish_y, 2 * t + 0.007, fish_shape, red)
    _round_part("Fish eye", fish_x - 1.12, fish_y + 0.08, 2 * t + 0.015, 0.09, 0.005, graphite)
    box("Fish target mark", (fish_x, fish_y - 0.26, 2 * t + 0.02), (0.13, 1.60, 0.035), graphite, 0)
    for offset in (-d["offsets"][0], d["offsets"][0]):
        mark = origin + span + d["piston"][0] - d["piston_inset"] + offset
        box("Pencil stroke mark", (mark, -fish_y, 2 * t + 0.011), (0.08, 1.13, 0.015), graphite, 0)
    desk = material("Blue painted desk", (0.10, 0.23, 0.33), (4, 33, 18), 0.01)
    box("Desk", (0, 18, -1.05), (80, 55, 2), desk, 0.14)
    box("Plywood desk edge", (0, -9.43, -1.03), (79.8, 0.14, 1.8), kraft, 0.06)
    for location, power, size in [((-16, -14, 24), 8200, 12), ((15, 18, 25), 3900, 20)]:
        light(location, Vector((0, 0, 0)), power, size)
