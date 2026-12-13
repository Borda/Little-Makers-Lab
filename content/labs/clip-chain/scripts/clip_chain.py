"""Build the unhooked paper clip chain above the bowl and measure the magnet gaps.

Purpose: Let the studio illustrate the touching arrangement and confirm room for all three case positions.
Scope: Read centimetres from the isolated lab settings, build the steel wires and measure their finished
    geometry. The fixed poses represent the experiment's starting arrangement and do not simulate magnetism.
Usage: Run make model clip-chain or make render clip-chain from the repository root.
Outputs: Add the bowl, suspended geometric clip arrangement and sealed case to the studio and log their fit.
Failure: Reject unintended clip overlap, incorrect clearances or a displaced bowl before saving the scene.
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
    low = d["bowl_height"] + d["drop_above_rim"]
    clip.location = (level * pitch / 2, 0, low + (level + 0.5) * d["clip_length"])
    return clip


def _bowl(d, ceramic):
    """Revolve a shallow solid-walled dish to catch the falling clips."""
    r, z = d["bowl_diameter"] / 2, d["bowl_height"]
    profile = [(0.01, 0), (r * 0.72, 0), (r * 0.82, z * 0.15), (r, z), (r - 0.22, z), (r * 0.73, 0.27), (0.01, 0.27)]
    rings = 96
    points = [(r * cos(2 * pi * i / rings), r * sin(2 * pi * i / rings), z) for r, z in profile for i in range(rings)]
    faces = [
        (row * rings + i, row * rings + (i + 1) % rings, (row + 1) * rings + (i + 1) % rings, (row + 1) * rings + i)
        for row in range(len(profile) - 1)
        for i in range(rings)
    ]
    faces += [tuple(reversed(range(rings))), tuple(range((len(profile) - 1) * rings, len(profile) * rings))]
    mesh = bpy.data.meshes.new("Ceramic dish")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    bowl = bpy.data.objects.new("Catch bowl", mesh)
    bpy.context.collection.objects.link(bowl)
    mesh.materials.append(ceramic)
    for face in mesh.polygons[:-2]:
        face.use_smooth = True
    bevel = bowl.modifiers.new("Rounded rim", "BEVEL")
    bevel.width = 0.07
    bevel.segments = 4
    return bowl


def _bounds(obj):
    """Measure finished mesh surfaces in world space, including the swept wire."""
    graph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    points = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
    evaluated.to_mesh_clear()
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, clips, bowl, case):
    """Confirm adjacent wires are tangent in height and measure every gap setting."""
    lip = _bounds(bowl)
    chain = [_bounds(clip) for clip in clips]
    bottom = chain[0][2][0]
    if not isclose(bottom - lip[2][1], d["drop_above_rim"], abs_tol=0.0001):
        raise ValueError("The hanging chain must clear the dish rim")
    for x, y, (lo, hi) in chain:
        if not isclose(hi - lo, d["clip_length"], abs_tol=0.0001):
            raise ValueError("The wire length must match the clip size")
        if not (lip[0][0] < x[0] < x[1] < lip[0][1] and lip[1][0] < y[0] < y[1] < lip[1][1]):
            raise ValueError("Every clip must fall inside the dish")
    for lower, upper in pairwise(chain):
        if not isclose(lower[2][1], upper[2][0], abs_tol=0.0001):
            raise ValueError("Clip ends must be at the same height without crossing")
    top = chain[-1][2][1]
    for gap in reversed(d["gaps"]):
        case.location.z = top + gap + d["case_height"] / 2
        bpy.context.view_layer.update()
        (left, right), _, (case_base, _) = _bounds(case)
        if not left < chain[-1][0][0] < chain[-1][0][1] < right:
            raise ValueError("The case must stay over the top clip")
        if not isclose(case_base - top, gap, abs_tol=0.0001):
            raise ValueError("Magnet case must move straight away from the held clip")
        print(f"Chain: {len(chain)} clips, case gap {abs(case_base - top):.2f} cm")
    print(f"Bottom clip clears bowl rim by {bottom - lip[2][1]:.2f} cm")


def assemble() -> None:
    """Set up the assembled chain and retain the touching pose for the opening."""
    d = dimensions()
    steel = material("Bright steel", (0.68, 0.74, 0.79), (15, 15, 16), 0.002, 0.24)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.56
    ceramic = material("Turquoise glazed earthenware", (0.08, 0.46, 0.49), (11, 11, 11), 0.004, 0.28)
    red = material("Tomato red plastic", (0.74, 0.038, 0.022), (21, 21, 22), 0.004, 0.29)
    wood = material("Deep blue wood", (0.075, 0.16, 0.23), (0.26, 7, 5), 0.01)
    bowl = _bowl(d, ceramic)
    clips = [_clip(d, i, steel) for i in range(d["clip_count"])]
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=d["case_diameter"] / 2, depth=d["case_height"])
    case = bpy.context.object
    case.name = "Sealed magnet case"
    case.data.materials.append(red)
    bevel = case.modifiers.new("Rounded housing", "BEVEL")
    bevel.width = 0.18
    bevel.segments = 6
    _check_fit(d, clips, bowl, case)
    box("Table", (0, 0, -0.5), (140, 230, 1), wood, 0.04)
    light((-12, -16, 20), (0, 0, 7), 2700, 13)
    light((10, 4, 17), (0, 0, 7), 1900, 11)
