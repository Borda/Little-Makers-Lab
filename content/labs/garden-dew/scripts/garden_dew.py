"""Build the garden table and check all three pairs of observation sites.

Purpose: Give the illustrator the same covered and exposed grass layout used on the dew map.
Scope: Read centimetres from out/geometry.json and place a solid garden table on a short lawn.
    Wire squares in the editable model mark equal areas for comparison. These guides do not appear
    in the render because the child only looks at the lawn and marks a separate paper map.
Usage: Run make model garden-dew or make render garden-dew from the repository root.
Outputs: Add the table, grass, six observation guides and daylight to the shared Blender scene.
Failure: Raise a fit error before publication if the table misses the ground or the patches do
    not straddle the front edge equally in clear sections of lawn.
Used by: The shared studio for the dew activity. The static scene does not predict condensation.
"""

from math import isclose
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _lawn(height):
    """Scatter a repeatable field of tapered grass blades around the table."""
    green = material("Short lawn", (0.18, 0.39, 0.048), (0.6, 0.6, 1), 0.09)
    ground = box("Turf", (0, 0, -2), (1200, 1200, 4), green, 0)
    rng = Random(31)
    vertices = []
    faces = []
    # One mesh keeps the tens of thousands of individual blades cheap to edit and render.
    for _ in range(75000):
        x, y = rng.uniform(-150, 150), rng.uniform(-130, 170)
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
    ground = _lawn(d["grass_height"])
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
