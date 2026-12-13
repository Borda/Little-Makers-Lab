"""Model the leaf directions a child can trace on two potted herbs.

Purpose: Illustrate how leaf pairs at three heights relate when seen from above.
Scope: Build a serrated mint and a broader basil from illustrative centimetres in the lab's dimensions.yaml.
    Only the three selected levels appear. This ideal arrangement cannot predict an individual plant's growth.
Usage: Run make model leaf-arrangement or make render leaf-arrangement from the project root.
Outputs: Add two pots, stems, leaf meshes, a table and lights to the shared studio. Report measured axes in Blender.
Failure: Raise ValueError if the leaves miss the stem, the directions disagree or the plants overlap.
Used by: tools/studio.py in Blender to prepare the static lab opening and preview.
"""

from math import isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _leaf(origin, angle, reach, mint, green, vein):
    """Shape a ribbed leaf with a short stalk and a gently dipping tip."""
    vertices = []
    faces = []
    for i in range(41):
        t = i / 40
        blade = max(0, (t - 0.13) / 0.87)
        width = sin(pi * blade) ** 0.72 * (0.32 - 0.1 * blade if mint else 0.34)
        if mint and i % 2:
            width *= 0.86
        height = 0.17 * sin(pi * t) - 0.095 * t
        for j in range(9):
            side = (j - 4) / 4
            arch = width * (0.16 * sin(2 * pi * t) - 0.36 * side**2)
            ridge = 0.012 * sin(pi * t) if j == 4 else 0
            vertices.append((reach * t, side * max(0.048, reach * width), reach * (height + arch) + ridge))
            if i and j:
                k = len(vertices) - 1
                faces.append((k - 10, k - 1, k, k - 9))
    mesh = bpy.data.meshes.new("Leaf blade and stalk")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    leaf = bpy.data.objects.new("Mint" if mint else "Basil", mesh)
    bpy.context.collection.objects.link(leaf)
    leaf.location = origin
    leaf.rotation_euler.z = angle
    mesh.materials.append(green)
    for face in mesh.polygons:
        face.use_smooth = True

    rib = bpy.data.curves.new("Midrib", "CURVE")
    rib.dimensions = "3D"
    rib.bevel_depth = 0.032
    path = rib.splines.new("POLY")
    path.points.add(40)
    for i, point in enumerate(path.points):
        point.co = (*vertices[9 * i + 4], 1)
        point.radius = 1 - i / 41
    midrib = bpy.data.objects.new("Midrib", rib)
    bpy.context.collection.objects.link(midrib)
    midrib.parent = leaf
    rib.materials.append(vein)
    return leaf


def _check_stem(stem, pairs, d):
    """Measure opposing leaf axes at all three heights in world coordinates."""
    bpy.context.view_layer.update()
    ends = [stem.matrix_world @ v.co for v in stem.data.vertices]
    bottom, top = min(v.z for v in ends), max(v.z for v in ends)
    if not isclose(bottom, d["stem_base"], abs_tol=1e-5):
        raise ValueError("Stem must meet the soil")
    previous = None
    for level, reach, pair in zip(d["levels"], d["radii"], pairs, strict=True):
        if not bottom < level < top or (previous is not None and level >= previous):
            raise ValueError("Read consecutive levels down the stem")
        centre = Vector((stem.location.x, stem.location.y, level))
        axes = []
        for obj in pair:
            points = [obj.matrix_world @ v.co for v in obj.data.vertices]
            # Central vertices mark the attachment and tip despite the bent blade.
            if (points[4] - centre).length > 1e-5:
                raise ValueError("Leaf does not start on the stem axis")
            axis = (points[-5] - centre).xy
            if not isclose(axis.length, reach, abs_tol=1e-5):
                raise ValueError("Unexpected leaf reach")
            if max(abs(v.x - centre.x) for v in points) >= d["pot_spacing"] / 2:
                raise ValueError("Leaf crosses into the other plant")
            axes.append(axis.normalized())
        if (axes[0] + axes[1]).length > 1e-5 or abs(axes[0].y if level != d["levels"][1] else axes[0].x) > 1e-5:
            raise ValueError("Expected opposing leaves aligned across, along, then across the table")
        print(f"{pair[0].name} at {centre.z:g} cm: axis {axes[0]}, span {sum(obj.dimensions.x for obj in pair):g} cm")
        previous = level


def assemble() -> None:
    """Place two herbs side by side with their upper pairs aligned."""
    d = dimensions()
    radius, height, spacing = d["pot_radius"], d["pot_height"], d["pot_spacing"]
    if spacing <= 2 * radius or len(d["levels"]) != 3:
        raise ValueError("Two separate pots with three visible levels each are required")
    soil = material("Compost", (0.066, 0.031, 0.015), (4, 4, 4), 0.24)
    vein = material("Leaf veins", (0.38, 0.62, 0.095), (15, 15, 15), 0.01)
    for mint, x, glaze, foliage in [
        (True, -spacing / 2, (0.66, 0.18, 0.068), (0.033, 0.23, 0.071)),
        (False, spacing / 2, (0.023, 0.27, 0.45), (0.145, 0.42, 0.024)),
    ]:
        pot = material("Ceramic", glaze, (9, 9, 9), 0.017)
        green = material("Blade", foliage, (7, 7, 7), 0.08 if mint else 0.025, 0.48)
        base = d["stem_base"]
        bpy.ops.mesh.primitive_cone_add(
            vertices=96,
            radius1=radius * 0.72,
            radius2=radius - (height - base),
            depth=base,
            location=(x, 0, base / 2),
            end_fill_type="NOTHING",
        )
        bpy.context.object.data.materials.append(pot)
        bpy.ops.mesh.primitive_torus_add(
            major_radius=radius - (height - base), minor_radius=height - base, location=(x, 0, base)
        )
        bpy.context.object.data.materials.append(pot)
        bpy.ops.mesh.primitive_cylinder_add(radius=radius - (height - base), depth=0.1, location=(x, 0, base - 0.05))
        bpy.context.object.data.materials.append(soil)
        top = d["levels"][0] + d["stem_radius"]
        bpy.ops.mesh.primitive_cylinder_add(
            radius=d["stem_radius"], depth=top - base, location=(x, 0, (top + base) / 2)
        )
        stem = bpy.context.object
        stem.data.materials.append(vein)
        pairs = []
        for i, (z, reach) in enumerate(zip(d["levels"], d["radii"], strict=True)):
            pairs.append([_leaf((x, 0, z), i * pi / 2 + offset, reach, mint, green, vein) for offset in (0, pi)])
        _check_stem(stem, pairs, d)
    stone = material("Warm limestone", (0.85, 0.78, 0.63), (4, 4, 4), 0.017)
    box("Table", (0, 0, -1), (80, 80, 2), stone, 0)
    light((-19, -10, 34), (0, 0, 6), 8800, 17)
    light((10, 18, 19), (0, 0, 6), 3100, 16)
