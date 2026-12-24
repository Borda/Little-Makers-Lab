"""Build the garden table and check all three pairs of observation sites.

Purpose: Give the illustrator the same covered and exposed grass layout used on the dew map.
Scope: Read centimetres from out/geometry.json and place a solid garden table on a short lawn.
    Wire squares in the editable model mark equal areas for comparison. These guides do not appear
    in the render because the child only looks at the lawn from the path and marks the paper map.
Usage: Run make model garden-dew or make render garden-dew from the repository root.
Outputs: Add the table, grass, path, paper map, six observation guides and daylight to the shared Blender scene.
Failure: Raise a fit error before publication if the table misses the ground or the patches do
    not straddle the front edge equally in clear sections of lawn.
Used by: The shared studio for the dew activity. The static scene does not predict condensation.
"""

from math import isclose
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _lawn(d):
    """Scatter a repeatable field of tapered grass blades around the table and leave the path clear."""
    height = d["grass_height"]
    green = material("Short lawn", (0.18, 0.39, 0.048), (0.6, 0.6, 1), 0.09)
    ground = box("Turf", (0, 0, -2), (1200, 1200, 4), green, 0)
    clear = -d["table_depth"] / 2 - d["path_distance"]
    rng = Random(31)
    vertices = []
    faces = []
    # One mesh keeps the tens of thousands of individual blades cheap to edit and render.
    for _ in range(105000):
        x, y = rng.uniform(-200, 200), rng.uniform(clear, 230)
        dx, dy = rng.uniform(-1, 1), rng.uniform(-1, 1)
        tip = rng.uniform(0.65, 1) * height
        n = len(vertices)
        vertices.extend([(x - 0.25, y, 0), (x + 0.25, y, 0), (x + dx, y + dy, tip)])
        faces.append((n, n + 1, n + 2))
    mesh = bpy.data.meshes.new("Grass")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    grass = bpy.data.objects.new("Grass", mesh)
    bpy.context.collection.objects.link(grass)
    mesh.materials.append(material("Blades", (0.29, 0.55, 0.09), (0.4, 0.4, 0.4), 0))
    return ground


def _path_and_map(d):
    """Lay dry slabs beside the lawn and put the finished paper map with its pencil on them."""
    stone = material("Light paving stone", (0.55, 0.56, 0.55), (1, 1, 1), 0.05)
    paper = material("White paper", (0.9, 0.9, 0.87), (1, 1, 1), 0)
    ink = material("Dark pencil line", (0.02, 0.07, 0.16), (1, 1, 1), 0)
    yellow = material("Painted pencil", (0.85, 0.45, 0.03), (1, 1, 1), 0)
    back = -d["table_depth"] / 2 - d["path_distance"]
    middle = back - d["path_width"] / 2
    for x in range(-240, 241, 60):
        box("Path slab", (x, middle, 0.5), (59, d["path_width"], 1), stone, 0.3)
    width, depth = d["paper_width"], d["paper_depth"]
    y = back - 6 - depth / 2
    box("Paper map", (0, y, 1.05), (width, depth, 0.1), paper, 0)
    box("Map table edge", (0, y, 1.13), (width - 4, 0.9, 0.06), ink, 0)
    for x in (-9, 0, 9):
        for side in (-5.2, 5.2):
            bpy.ops.mesh.primitive_torus_add(location=(x, y + side, 1.13), major_radius=2.8, minor_radius=0.4)
            ring = bpy.context.object
            ring.name = "Map circle"
            ring.data.materials.append(ink)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.45, depth=15, location=(24, y, 1.45), rotation=(1.5708, 0, -0.5))
    pencil = bpy.context.object
    pencil.name = "Pencil"
    pencil.data.materials.append(yellow)
    tip = pencil.matrix_basis @ Vector((0, 0, 8.2))
    bpy.ops.mesh.primitive_cone_add(radius1=0.45, depth=1.4, location=tip, rotation=(1.5708, 0, -0.5))
    point = bpy.context.object
    point.name = "Pencil point"
    point.data.materials.append(ink)


def _check_fit(d, ground, top, legs, pairs):
    """Check level footing and equidistant unobstructed patches on the finished meshes."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure the world limits after the studio bevels have been applied."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(label, actual, expected):
        """Allow for Blender's single precision in centimetres."""
        if not isclose(actual, expected, abs_tol=0.0001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    floor = bounds(ground)[2][1]
    (left, right), (front, back), (base, surface) = bounds(top)
    check("Height", surface - floor, d["table_height"])
    check("Width", right - left, d["table_width"])
    check("Depth", back - front, d["table_depth"])
    feet = [bounds(leg) for leg in legs]
    for (x0, x1), (y0, y1), (bottom, end) in feet:
        check("Footing", bottom, floor)
        check("Support", end, base)
        if not (left <= x0 < x1 <= right and front <= y0 < y1 <= back):
            raise ValueError("A leg extends outside the solid top")

    width = d["patch_width"]
    previous = left
    for i, pair in enumerate(pairs, 1):
        inside, outside = map(bounds, pair)
        (x0, x1), (y0, y1), _ = inside
        if not (previous < x0 < x1 < right and front < y0 < y1 < back and outside[1][1] < front):
            raise ValueError(f"Pair {i} needs two separate sites, one under the table and one in the open")
        for (start, end), (near, far), (bottom, _) in (inside, outside):
            check("Patch alignment", start, x0)
            check("Patch width", end - start, width)
            check("Patch depth", far - near, width)
            check("Ground contact", bottom, floor)
            check("Centre to front edge", abs((near + far) / 2 - front), d["edge_distance"])
            if any(start < b and end > a and near < e and far > c for (a, b), (c, e), _ in feet):
                raise ValueError(f"A table leg covers part of pair {i}")
        previous = x1
        print(f"Pair {i}: two clear {width} cm squares, centres {d['edge_distance']} cm either side of the edge")


def assemble() -> None:
    """Place the table and mark three aligned pairs of grass patches across its front edge."""
    d = dimensions()
    ground = _lawn(d)
    _path_and_map(d)
    width, depth = d["table_width"], d["table_depth"]
    thickness = d["top_thickness"]
    height = d["table_height"] - thickness
    oak = material("Honey oak", (0.72, 0.32, 0.084), (0.04, 1.8, 1.8), 0.026)
    teal = material("Painted frame", (0.009, 0.19, 0.26), (3, 3, 1), 0.012)
    top = box("Solid top", (0, 0, height + thickness / 2), (width, depth, thickness), oak, 1.2)
    inset = d["leg_inset"]
    leg = d["leg_width"]
    legs = []
    for side in (-1, 1):
        y = side * (depth / 2 - inset)
        for end in (-1, 1):
            x = end * (width / 2 - inset)
            legs.append(box("Leg", (x, y, height / 2), (leg, leg, height), teal, 0.55))
        box("Apron", (0, y, height - 4), (width - 2 * inset - leg, 3, 8), teal, 0.35)

    patches = []
    size = d["patch_width"]
    for x in (-d["pair_spacing"], 0, d["pair_spacing"]):
        pair = []
        for side in (1, -1):
            y = -depth / 2 + side * d["edge_distance"]
            patch = box("Observation area", (x, y, 0.5), (size, size, 1), teal, 0)
            patch.hide_render = True
            patch.display_type = "WIRE"
            pair.append(patch)
        patches.append(pair)
    _check_fit(d, ground, top, legs, patches)
    target = Vector((0, -15, 20))
    light((-150, -90, 200), target, 390000, 120)
    light((100, 120, 130), target, 200000, 145)
