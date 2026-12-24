"""Model a paper spinner with its unbent clip and the pencil that will hold it.

Purpose: Show how a paper clip turns over two unequal sectors of the same circle.
Scope: Dimensions in centimetres define a flat sheet, dial, round wire and a blunt pencil.
    The clip rests on the page with one round end over the centre. The pencil lies beside the sheet.
Usage: Run make model fortune-wheel for dimensional checks or make render fortune-wheel for artwork.
Outputs: Populate the Blender scene for the shared studio and print the sector sizes and fit measurements.
Failure: Raise ValueError if the dial spills off the paper or the clip cannot clear the axis and rim.
Used by: Standalone lab, chapter and book artwork generation through the shared studio.
"""

from math import cos, degrees, hypot, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ink(name, outline, height, ink):
    """Place a closed patch of ink directly over the paper."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x, y, height) for x, y in outline], [], [tuple(range(len(outline)))])
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(ink)
    return shape


def _arc(radius, first, last, count, center=(0, 0)):
    """Sample a planar circular arc including its defining endpoints."""
    return [
        (
            center[0] + radius * cos(first + i * (last - first) / count),
            center[1] + radius * sin(first + i * (last - first) / count),
        )
        for i in range(count + 1)
    ]


def _clip(d, steel):
    """Keep the original rolled ends and open inner passage of a paper clip."""
    wire = d["wire_diameter"]
    length = d["clip_length"] - wire
    reach = (d["clip_width"] - wire) / 2
    near = reach * 0.72
    far_x = length - near - reach
    path = [
        (far_x - 0.25, -near),
        *_arc(near, -pi / 2, -3 * pi / 2, 24),
        *_arc(reach, pi / 2, -pi / 2, 24, (far_x, near - reach)),
        (0.4, near - 2 * reach),
    ]
    curve = bpy.data.curves.new("Round paper clip wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire / 2
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, (x, y) in zip(spline.points, path):
        point.co = (x, y, d["paper_thickness"] + wire / 2, 1)
    clip = bpy.data.objects.new("Unbent paper clip", curve)
    bpy.context.collection.objects.link(clip)
    clip.data.materials.append(steel)
    clip.rotation_euler.z = radians(-25)
    return clip, path


def _pencil(d):
    """Lay the pencil on the table beside the sheet, resting on one flat side."""
    tip_height = 0.72
    radius = d["pencil_diameter"] / 2
    shaft = d["pencil_length"] - tip_height
    x, height = d["paper_width"] / 2 + 2, radius * cos(pi / 6)
    paint = material("Yellow pencil paint", (0.95, 0.5, 0.05), (6, 6, 6), 0.002)
    wood = material("Pencil cedar", (0.63, 0.35, 0.13), (15, 15, 5), 0.008)
    # A quarter turn about X lays the axis along Y and keeps a flat side of the hexagon below.
    lying = (-pi / 2, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=radius, depth=shaft, location=(x, -tip_height / 2, height), rotation=lying
    )
    bpy.context.object.data.materials.append(paint)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6,
        radius1=radius,
        radius2=d["pencil_tip_diameter"] / 2,
        depth=tip_height,
        location=(x, shaft / 2, height),
        rotation=lying,
    )
    bpy.context.object.data.materials.append(wood)


def _check_fit(d, paper, sectors, clip, path):
    """Check dial and wire fit against the paper, pencil tip and sweep radius."""
    radius = d["dial_diameter"] / 2
    graph = bpy.context.evaluated_depsgraph_get()
    if min(paper.dimensions.x, paper.dimensions.y) < radius * 2:
        raise ValueError("The paper must contain the full dial")
    separating_angle = degrees(sectors[0].data.vertices[1].co.angle(sectors[0].data.vertices[-1].co))
    if not isclose(separating_angle, d["narrow_angle"], abs_tol=0.01):
        raise ValueError("Sector edges must form the marked angle")
    evaluated = clip.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    clip_base = min((evaluated.matrix_world @ vertex.co).z for vertex in mesh.vertices)
    evaluated.to_mesh_clear()
    if not isclose(clip_base, d["paper_thickness"], abs_tol=0.001):
        raise ValueError(f"The clip base is {clip_base:.4f} cm and must meet the paper")
    wire_radius = d["wire_diameter"] / 2
    sweep = max(hypot(x, y) for x, y in path) + wire_radius
    # The closest point on a wire segment can lie between the sampled vertices.
    closest = sweep
    for start, end in zip(map(Vector, path), map(Vector, path[1:])):
        segment = end - start
        fraction = max(0, min(1, -start.dot(segment) / segment.length_squared))
        closest = min(closest, (start + fraction * segment).length)
    axis_clearance = closest - wire_radius - d["pencil_tip_diameter"] / 2
    if sweep >= radius or axis_clearance <= 0:
        raise ValueError("The clip must clear the pencil tip and stay inside the dial")
    print(f"Dial {2 * radius:g} cm; sectors {separating_angle:.0f}° and {360 - separating_angle:.0f}°.")
    print(f"Clip sweeps {sweep:.2f} cm from the axis; axis clearance {axis_clearance:.2f} cm at the tip.")


def assemble() -> None:
    """Draw the dial, lay the clip loop over its centre and put the pencil beside the sheet."""
    d = dimensions()
    paper_ink = material("Off-white paper", (0.88, 0.86, 0.83), (19, 19, 19), 0.003)
    top = d["paper_thickness"]
    paper = box("Paper offcut", (0, 0, top / 2), (d["paper_width"], d["paper_length"], top), paper_ink, 0)
    colors = [
        material("Gold ink", (0.98, 0.48, 0.07), (12, 12, 12), 0.002),
        material("Blue ink", (0.07, 0.39, 0.61), (12, 12, 12), 0.002),
    ]
    mark = material("Deep blue ink", (0.018, 0.048, 0.09), (13, 13, 13), 0.001)
    radius = d["dial_diameter"] / 2
    narrow = radians(d["narrow_angle"])
    if not 0 < narrow < pi:
        raise ValueError("The narrow sector must be smaller than half a turn")
    sectors = [
        _ink(name, [(0, 0), *_arc(radius, first, last, count)], top + 0.001, color)
        for name, first, last, count, color in zip(
            ("Narrow sector", "Wide sector"), (0, narrow), (narrow, 2 * pi), (32, 96), colors
        )
    ]
    _ink("Triangle symbol", [(2.6, 3.12), (2, 2.08), (3.2, 2.08)], top + 0.002, mark)
    _ink("Circle symbol", _arc(0.52, 0, 2 * pi, 40, (-2.4, -2.4))[:-1], top + 0.002, mark)
    steel = material("Steel wire", (0.62, 0.68, 0.73), (8, 8, 8), 0.001, 0.27)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    clip, path = _clip(d, steel)
    _pencil(d)
    _check_fit(d, paper, sectors, clip, path)
    tabletop = material("Sage worktop", (0.14, 0.28, 0.23), (4, 17, 18), 0.014)
    box("Table", (0, 0, -0.6), (160, 160, 1.2), tabletop, 0.08)
    light((-12, -9, 24), (0, 0, 0), 7200, 14)
    light((10, 11, 18), (0, 0, 0), 2600, 12)
