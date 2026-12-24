"""Show a paper clip on tissue in one bowl beside a matching clip that waits for its turn.

Purpose: Illustrate the two placements compared in the surface tension activity.
Scope: Build the bowls, water volumes, clips and tissue from centimetre dimensions. Show the
    start of the test, with one clip dry on the tray, so the opening view keeps the result open.
    The water is a static volume, so it cannot demonstrate surface tension or sinking.
Usage: Run make model floating-clip or make render floating-clip from the repository root.
Outputs: Add the bowl-and-tray setup and lights to the Blender scene and log dimensional checks.
Failure: Raise ValueError if the depth, clip fit or tissue fit differs from the intended assembly.
Used by: The shared Blender studio for this lab's geometry run and illustrated opening views.
"""

from math import cos, isclose, pi, sin

import bpy
from basin import molded_basin
from liquids import liquid
from studio import box, dimensions, light, material


def _bowl(x, radius, height, wall, base, finish):
    """Join profile rings to form the rounded foot, molded lip and open bowl."""
    segments = 64
    rings = [
        (radius - 0.16, 0),
        (radius - 0.06, 0.09),
        (radius - 0.04, base),
        (radius - 0.04, height - 0.14),
        (radius - 0.01, height - 0.11),
        (radius, height - 0.07),
        (radius - 0.01, height - 0.03),
        (radius - 0.04, height),
        (radius - wall, height),
        (radius - wall, base),
    ]
    vertices = [
        (x + r * cos(i * 2 * pi / segments), r * sin(i * 2 * pi / segments), z)
        for r, z in rings
        for i in range(segments)
    ]
    faces = [tuple(reversed(range(segments)))]
    for ring in range(len(rings) - 1):
        start = ring * segments
        for i in range(segments):
            here = start + i
            following = start + (i + 1) % segments
            faces.append((here, following, following + segments, here + segments))
    faces.append(tuple(range(len(vertices) - segments, len(vertices))))
    mesh = bpy.data.meshes.new("Molded plastic bowl")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new("Molded plastic bowl", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _clip(x, y, height, length, width, wire, steel):
    """Bend one continuous wire into a nested U shape matching a common steel paper clip."""
    curve = bpy.data.curves.new("Bent steel wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    outer = width / 2 - wire
    inner = outer / 2
    end = length / 2 - outer - wire
    points = [(-end * 0.8, -outer), (end, -outer)]
    points.extend((end + outer * sin(i * pi / 16), -outer * cos(i * pi / 16)) for i in range(1, 17))
    points.append((-end, outer))
    # The return bend sits on the other end, leaving the two free ends inside the outer loop.
    for i in range(1, 17):
        angle = i * pi / 16
        points.append((-end - outer * sin(angle), inner / 2 + (outer - inner / 2) * cos(angle)))
    points.append((end * 0.88, -outer + inner))
    for i in range(1, 17):
        angle = i * pi / 16
        points.append((end * 0.88 + inner * sin(angle), -inner * cos(angle)))
    points.append((-end * 0.72, inner))
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, (u, v) in zip(spline.points, points, strict=True):
        vertex.co = (u, v, 0, 1)
    obj = bpy.data.objects.new("Paper clip", curve)
    bpy.context.collection.objects.link(obj)
    obj.location = (x, y, height)
    obj.data.materials.append(steel)
    return obj


def assemble() -> None:
    """Set up both clean bowls and verify the assembled clearances before lighting."""
    d = dimensions()
    diameter, wall, base = d["bowl_diameter"], d["rim_width"], d["base_height"]
    radius, height, depth = diameter / 2, d["bowl_height"], d["water_depth"]
    offset = radius + d["bowl_gap"] / 2
    plastic = material("Cream plastic", (0.95, 0.88, 0.72), (1, 1, 1), 0, 0.19)
    paper = material("Tissue", (0.95, 0.94, 0.81), (20, 20, 20), 0.024, 0.65)
    steel = material("Bright steel", (0.62, 0.67, 0.71), (9, 9, 9), 0.001, 0.19)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.86
    water = material("Clear water", (0.68, 0.92, 0.96), (1, 1, 1), 0, 0.055)
    liquid(water, tint=(0.30, 0.68, 0.92), ripple=0.02)
    level = base + depth
    tissue = box("Tissue scrap", (offset, 0, level + 0.01), (d["tissue_length"], d["tissue_width"], 0.02), paper, 0.008)
    length, width, wire = d["clip_length"], d["clip_width"], d["wire_radius"]

    # The first clip waits on the tray, in the space that two round bowls leave between them.
    waiting = offset - (radius**2 - (3.3 - width / 2) ** 2) ** 0.5
    if length / 2 >= waiting:
        raise ValueError("The waiting clip must fit between the bowls")
    for x, clip_x, clip_y, support in ((-offset, 0, -3.3, 0), (offset, offset, 0, level + 0.02)):
        bowl = _bowl(x, radius, height, wall, base, plastic)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=radius - wall - 0.002, depth=depth, location=(x, 0, base + depth / 2)
        )
        water_volume = bpy.context.object
        water_volume.name = "Water"
        water_volume.data.materials.append(water)
        clip = _clip(clip_x, clip_y, support + wire, length, width, wire, steel)
        bpy.context.view_layer.update()
        if not isclose(bowl.dimensions.x, diameter, abs_tol=0.0001) or not isclose(
            water_volume.dimensions.z, depth, abs_tol=0.0001
        ):
            raise ValueError("Check bowl diameter and water depth")
        if not isclose(clip.dimensions.x, length, abs_tol=0.01) or not isclose(clip.dimensions.y, width, abs_tol=0.01):
            raise ValueError("Check the measured steel clip envelope")
        print(
            f"{bowl.name}: diameter {diameter:g} cm, water depth {water_volume.dimensions.z:g} cm, clip {clip.dimensions.x:g} × {clip.dimensions.y:g} cm"
        )
    if level >= height or (tissue.dimensions.x**2 + tissue.dimensions.y**2) ** 0.5 >= 2 * (radius - wall):
        raise ValueError("Water needs headroom and the tissue must clear the bowl")
    if clip.dimensions.x >= tissue.dimensions.x or clip.dimensions.y >= tissue.dimensions.y:
        raise ValueError("Tissue must support the full clip")
    print(f"Tissue: {tissue.dimensions.x:g} × {tissue.dimensions.y:g} cm; headroom {height - level:g} cm")
    tray = material("Petrol blue molded plastic", (0.055, 0.23, 0.31), (1, 1, 1), 0, 0.18)
    basin = molded_basin(2 * diameter + 2, diameter + 1.8, 0.5, 0.25, 0.55, 1.35, tray)
    basin.location.z = -0.5
    counter = material("Muted coral", (0.41, 0.19, 0.13), (11, 11, 11), 0.006)
    box("Counter", (0, 0, -1), (100, 100, 1), counter, 0)
    light((-8, -8, 14), (0, 0, 1), 2600, 13)
    light((8, 10, 12), (0, 0, 1), 3200, 10)
