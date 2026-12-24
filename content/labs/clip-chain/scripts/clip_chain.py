"""Build the unhooked paper clip chain in a standing box and measure the gaps below the magnet.

Purpose: Let the studio illustrate the touching arrangement and confirm room for the chain at both lines.
Scope: Read centimetres from the isolated lab settings, build the steel wires and measure their finished
    geometry. The fixed poses represent the experiment's starting arrangement and do not simulate magnetism.
Usage: Run make model clip-chain or make render clip-chain from the repository root.
Outputs: Add the box, taped case, lines and suspended clip arrangement to the studio and log their fit.
Failure: Reject clip overlap, short tape or a chain that would reach the floor before saving the scene.
Used by: The shared Blender studio for chapter previews and the illustrated lab card.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _clip(d, level, steel):
    """Sweep a single wire through three bent loops without interlocking neighbouring clips."""
    wire = d["wire_diameter"]
    radius = (d["clip_width"] - wire) / 2
    end = (d["clip_length"] - wire) / 2
    pitch = 1.5 * wire
    bends = [
        (0, end - radius, radius, 0),
        (-pitch / 2, -end + radius - pitch / 2, radius - pitch / 2, pi),
        (0, end - radius - pitch, radius - pitch, 0),
    ]
    curve = bpy.data.curves.new("Spring wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire / 2
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    path = [(radius, -end + 2 * radius)]
    for x, z, r, start in bends:
        for i in range(25):
            a = start + i * pi / 24
            path.append((x + r * cos(a), z + r * sin(a)))
    path.append((-radius + pitch, -end + 2 * radius))
    line = curve.splines.new("POLY")
    line.points.add(len(path) - 1)
    for point, (x, z) in zip(line.points, path):
        point.co = (x, 0, z, 1)
    curve.materials.append(steel)
    clip = bpy.data.objects.new(f"Steel paper clip {level + 1}", curve)
    bpy.context.collection.objects.link(clip)
    # The outer turns have slightly offset tips. Align each lower tip with the next upper one.
    face = d["box_inside"][1] - d["case_height"] - d["tape_thickness"]
    low = face - d["clip_count"] * d["clip_length"]
    clip.location = (level * pitch / 2, 0, low + (level + 0.5) * d["clip_length"])
    return clip


def _open_box(d, card):
    """Stand a shoebox on its long side with the opening towards the reader."""
    (w, h, deep), t = d["box_inside"], d["box_wall"]
    back = d["case_diameter"] / 2
    middle = back - deep / 2
    walls = [
        ("Cardboard box floor", (0, middle + t / 2, -t / 2), (w + 2 * t, deep + t, t)),
        ("Cardboard box ceiling", (0, middle + t / 2, h + t / 2), (w + 2 * t, deep + t, t)),
        ("Cardboard box back", (0, back + t / 2, h / 2), (w, t, h)),
        ("Cardboard box left", (-(w + t) / 2, middle + t / 2, h / 2), (t, deep + t, h)),
        ("Cardboard box right", ((w + t) / 2, middle + t / 2, h / 2), (t, deep + t, h)),
    ]
    return [box(name, centre, size, card, 0.04) for name, centre, size in walls]


def _tape_magnet(d, film):
    """Lead two strips side by side from the ceiling around the case and measure their length."""
    r, high, t, top = d["case_diameter"] / 2, d["case_height"], d["tape_thickness"], d["box_inside"][1]
    foot = (d["tape_length"] - 2 * r - 2 * high) / 2
    for side in (-1, 1):
        y = side * (d["tape_width"] / 2 + 0.03)
        box("Tape across the case", (0, y, top - high - t / 2), (2 * r + 2 * t, d["tape_width"], t), film, 0)
        for x in (-1, 1):
            box("Tape beside the case", (x * (r + t / 2), y, top - high / 2), (t, d["tape_width"], high), film, 0)
            box("Tape foot", (x * (r + t + foot / 2), y, top - t / 2), (foot, d["tape_width"], t), film, 0)
    print(f"Tape: two strips of {d['tape_length']} cm leave feet of {foot:.2f} cm on each side")
    if foot < 2:
        raise ValueError("Each end of the tape needs at least two centimetres of cardboard")


def _draw_lines(d, ink):
    """Draw a line on the back of the box for every gap below the case."""
    face = d["box_inside"][1] - d["case_height"]
    back = d["case_diameter"] / 2
    for gap in d["gaps"][1:]:
        box(f"Ink line {gap} cm", (0, back - 0.005, face - gap), (d["line_length"], 0.01, 0.1), ink, 0)


def _bounds(obj):
    """Measure finished mesh surfaces in world space, including the swept wire."""
    graph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    points = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
    evaluated.to_mesh_clear()
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, clips, case):
    """Confirm adjacent wires are tangent in height and the chain stays free at every line."""
    face = _bounds(case)[2][0]
    chain = [_bounds(clip) for clip in clips]
    for _, _, (lo, hi) in chain:
        if not isclose(hi - lo, d["clip_length"], abs_tol=0.0001):
            raise ValueError("The wire length must match the clip size")
    for lower, upper in pairwise(chain):
        if not isclose(lower[2][1], upper[2][0], abs_tol=0.0001):
            raise ValueError("Clip ends must be at the same height without crossing")
    if not isclose(chain[-1][2][1], face - d["tape_thickness"], abs_tol=0.0001):
        raise ValueError("The top clip must touch the taped magnet")
    room = d["case_diameter"] / 2 - max(y[1] for _, y, _ in chain)
    if room < 1.5:
        raise ValueError("Fingers need room between the clips and the back of the box")
    for gap in d["gaps"]:
        free = chain[0][2][0] - gap
        if free < 1:
            raise ValueError("The lowest clip must hang clear of the box floor")
        print(f"Chain: {len(chain)} clips, gap {gap} cm, lowest clip {free:.2f} cm above the floor")
    print(f"Clips hang {room:.2f} cm in front of the back wall")


def assemble() -> None:
    """Set up the standing box with the touching chain for the opening."""
    d = dimensions()
    steel = material("Bright steel", (0.88, 0.93, 0.97), (15, 15, 16), 0.002, 0.24)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.3
    card = material("Brown cardboard", (0.46, 0.26, 0.12), (14, 14, 14), 0.004, 0.8)
    red = material("Tomato red plastic", (0.74, 0.038, 0.022), (21, 21, 22), 0.004, 0.29)
    film = material("Pale yellow tape", (0.9, 0.76, 0.38), (12, 12, 12), 0.002, 0.42)
    ink = material("Dark ink", (0.02, 0.05, 0.1), (12, 12, 12), 0, 0.7)
    wood = material("Pale blue wood", (0.42, 0.58, 0.68), (0.26, 7, 5), 0.01)
    _open_box(d, card)
    _tape_magnet(d, film)
    _draw_lines(d, ink)
    clips = [_clip(d, i, steel) for i in range(d["clip_count"])]
    centre = d["box_inside"][1] - d["case_height"] / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=d["case_diameter"] / 2, depth=d["case_height"], location=(0, 0, centre)
    )
    case = bpy.context.object
    case.name = "Sealed magnet case"
    case.data.materials.append(red)
    bevel = case.modifiers.new("Rounded housing", "BEVEL")
    bevel.width = 0.18
    bevel.segments = 6
    bpy.context.view_layer.update()
    _check_fit(d, clips, case)
    box("Table", (0, 0, -d["box_wall"] - 0.5), (140, 230, 1), wood, 0.04)
    light((-12, -26, 24), (0, 0, 9), 3200, 13)
    light((12, -24, 12), (0, 0, 9), 1900, 11)
