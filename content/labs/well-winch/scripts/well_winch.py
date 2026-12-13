"""Model a dry tabletop well with a pencil axle and a small suspended cup.

Purpose: Check the frame holes, crank sweep and travel for all three start depths.
Scope: Read centimetres from the well geometry and assemble the card walls, captured axle, crank,
    line and cup. Treat the first layer of string as adjacent turns and let the cup hang vertically.
    Geometry does not establish available torque, attachment strength, cord friction or run counts.
Usage: Run make model well-winch or make lab well-winch from the repository root.
Outputs: Add the rigid parts, winding line, tabletop and lighting to the studio.
Failure: Raise ValueError if any of the three positions interferes with the frame or consumes the line.
Used by: The shared Blender studio for model checks and the lab and chapter opening views.
"""

from math import ceil, cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _side(name, x, d, axle_y, finish):
    """Build a cardboard side panel around a circular axle hole."""
    vertices = []
    count = 64
    radius = d["hole"] / 2
    z = d["axle_height"]
    # Project each ray to the rectangle and the hole so one strip can connect them.
    for ring_x in (x - d["card"] / 2, x + d["card"] / 2):
        rim, wall = [], []
        for i in range(count):
            angle = 2 * pi * i / count
            dy, dz = cos(angle), sin(angle)
            y_limit = (d["frame_depth"] / 2 - axle_y if dy > 0 else d["frame_depth"] / 2 + axle_y) / max(abs(dy), 1e-8)
            z_limit = (d["frame_height"] - z if dz > 0 else z - d["card"]) / max(abs(dz), 1e-8)
            limit = min(y_limit, z_limit)
            rim.append((ring_x, axle_y + dy * radius, z + dz * radius))
            wall.append((ring_x, axle_y + dy * limit, z + dz * limit))
        vertices.extend(rim + wall)
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, j + count, i + count),
                (i + 2 * count, i + 3 * count, j + 3 * count, j + 2 * count),
                (i, i + 2 * count, j + 2 * count, j),
                (i + count, j + count, j + 3 * count, i + 3 * count),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _tube(name, center, radius, length, finish):
    """Make a round axle or disc square to the open side walls."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=length, location=center, rotation=(0, pi / 2, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _cord(name, points, radius, finish):
    """Follow the barrel, the hanging line or the bucket handle with visible cotton cord."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)


def _bucket(d, y, top):
    """Shape a tapered paper cup with a visible interior and an open top."""
    rim, height = d["cup_diameter"] / 2, d["cup_height"]
    profile = [(rim - 0.45, top - height), (rim, top), (rim - 0.08, top), (rim - 0.53, top - height + 0.13)]
    count = 64
    verts = [
        (r * cos(2 * pi * i / count), y + r * sin(2 * pi * i / count), z) for r, z in profile for i in range(count)
    ]
    faces = [list(reversed(range(count))), list(range(3 * count, 4 * count))]
    for ring in range(0, 3 * count, count):
        for i in range(count):
            a, b = ring + i, ring + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new("Paper bucket")
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new("Paper bucket", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(material("Blue paper cup", (0.03, 0.40, 0.62), (15, 15, 15), 0.012))
    return obj


def _check_fit(d, sides, axle, crank, bucket, barrel_y):
    """Check built mesh bounds and use the measured cup height for every start depth."""
    graph = bpy.context.evaluated_depsgraph_get()

    def extent(obj, axis):
        """Measure world extents of the evaluated geometry on one axis."""
        obj = obj.evaluated_get(graph)
        values = [(obj.matrix_world @ Vector(vertex))[axis] for vertex in obj.bound_box]
        return min(values), max(values)

    limits = [extent(obj, 0) for obj in sides]
    left, right = extent(axle, 0)
    if left >= limits[0][0] or right <= limits[1][1] or extent(crank, 0)[0] <= limits[1][1]:
        raise ValueError("Both walls must support the axle without stopping crank rotation")
    low, high = extent(axle, 2)
    for side in sides:
        # The first ring of each panel stores the hole vertices.
        hole_radius = min(
            sqrt((v.co.y - barrel_y) ** 2 + (v.co.z - d["axle_height"]) ** 2) for v in side.data.vertices[:64]
        )
        if (high - low) / 2 >= hole_radius:
            raise ValueError("Axle needs clearance in its holes")
    cy, top = extent(bucket, 1), extent(bucket, 2)
    if max(abs(i) for i in cy) >= d["frame_depth"] / 2 - d["card"]:
        raise ValueError("Bucket must clear the box at front and rear")
    height = top[1] - top[0]
    if not isclose(height, d["cup_height"], abs_tol=0.001):
        raise ValueError("Cup height differs from the measured plan")
    lift_radius = (d["axle_diameter"] + d["line_diameter"]) / 2
    for depth in d["depths"]:
        lowest = d["rim_height"] - depth - height - d["card"]
        space = low - d["rim_height"] - d["bail_height"]
        turns = depth / (2 * pi * lift_radius)
        available_line = d["line_length"] - depth - space - 4
        if lowest <= 0 or space <= 0 or available_line <= 0 or ceil(turns) * d["line_diameter"] > d["frame_width"] / 4:
            raise ValueError(f"Depth {depth:g} cm exceeds bucket or line travel")
        print(f"Start {depth:g} cm below rim: floor clearance {lowest:.2f} cm, top cord clearance {space:.2f} cm")


def assemble() -> None:
    """Check a shoebox frame and leave the bucket at the middle start mark."""
    d = dimensions()
    w, h, depth, card = d["frame_width"], d["frame_height"], d["frame_depth"], d["card"]
    z, y = d["axle_height"], -1.5
    stock = material("Tan corrugated card", (0.57, 0.31, 0.13), (14, 14, 30), 0.043)
    sides = [_side("Left wall", -w / 2 + card / 2, d, y, stock), _side("Right wall", w / 2 - card / 2, d, y, stock)]
    box("Back panel", (0, (depth - card) / 2, h / 2), (w, card, h), stock, 0.08)
    for height in (card / 2, h - card / 2):
        box("End panel", (0, 0, height), (w, depth, card), stock, 0.08)
    blue = material("Blue line", (0.015, 0.19, 0.63), (15, 15, 15), 0.002)
    box("Well rim mark", (0, depth / 2 - card - 0.02, d["rim_height"]), (w - 2 * card, 0.045, 0.23), blue, 0.008)
    for start in d["depths"]:
        box(
            "Start mark",
            (-w / 2 + 1.65, depth / 2 - card - 0.02, d["rim_height"] - start),
            (1.45, 0.045, 0.16),
            blue,
            0.008,
        )

    yellow = material("Yellow pencil", (0.88, 0.46, 0.04), (12, 12, 3), 0.01)
    axle = _tube("Round pencil", (0, y, z), d["axle_diameter"] / 2, d["axle_length"], yellow)
    x = d["axle_length"] / 2
    crank = _tube("Card circle", (x + card / 2, y, z), d["wheel_diameter"] / 2, card, stock)
    offset = d["handle_offset"]
    handle = material("Teal handle", (0.025, 0.34, 0.31), (13, 13, 14), 0.018)
    box("Crank tab foot", (x + card * 1.5, y, z + offset), (card, 2, 1), handle, 0.06)
    box("Crank tab", (x + card * 2 + 1, y, z + offset + 0.34), (2, 2, card), handle, 0.06)

    cord_radius = d["line_diameter"] / 2
    barrel = d["axle_diameter"] / 2 + cord_radius
    string = material("Indigo cotton", (0.07, 0.04, 0.44), (20, 20, 15), 0.035)
    top = d["rim_height"] - d["depths"][1]
    line_y = y - barrel
    bucket = _bucket(d, line_y, top)
    bail = d["bail_height"]
    rim = d["cup_diameter"] / 2
    _cord("Cup handle", [(-rim, line_y, top), (0, line_y, top + bail), (rim, line_y, top)], cord_radius, string)
    # Display a single visible turn before the free line drops tangentially to the cup.
    helix = [((i - 64) / 640, y - barrel * cos(2 * pi * i / 64), z - barrel * sin(2 * pi * i / 64)) for i in range(65)]
    _cord("Lifting line", [*helix, (0, line_y, top + bail)], cord_radius, string)
    bpy.context.view_layer.update()
    _check_fit(d, sides, axle, crank, bucket, y)
    table = material("Cool grey table", (0.52, 0.68, 0.73), (11, 11, 11), 0.011)
    box("Table", (0, 0, -0.75), (150, 150, 1.5), table, 0.14)
    light((-20, -23, 35), (0, 0, 12), 16000, 14)
    light((25, -16, 29), (0, 0, 12), 9000, 17)
