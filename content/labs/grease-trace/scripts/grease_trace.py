"""Arrange the three grease-spot samples on a folded piece of plain paper.

Purpose: Give the activity an editable opening model with clear sample positions and a paper crease.
Scope: Work in centimetres from the shared studio inputs. The open view illustrates where to put all
    three samples, even though the water comparison is added after the two solids have been removed.
Usage: Run make model grease-trace or make lab grease-trace from the repository root.
Outputs: Add the paper halves, sample objects, position labels and lighting to the current Blender scene.
Failure: Raise ValueError if the halves do not meet at the fold, or if a sample overhangs its area.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _oval(name, x, y, base, size, finish):
    """Place a smooth ellipsoid with its lowest point on the paper."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=(x, y, base + size[2] / 2))
    obj = bpy.context.object
    obj.name = name
    obj.scale = tuple(length / 2 for length in size)
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def _bounds(obj):
    """Measure world-space limits from an object's modelled bounding corners."""
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def assemble() -> None:
    """Check all three sample positions and align equal paper halves at the fold."""
    d = dimensions()
    width, length, paper_depth = d["width"], d["depth"] / 2, d["paper_thickness"]
    spacing = d["sample_spacing"]
    page = material("Plain paper", (0.89, 0.84, 0.7), (22, 30, 8), 0.002)
    graphite = material("Graphite labels", (0.12, 0.11, 0.1), (12, 12, 12), 0.002)
    kernel = material("Sunflower kernel", (0.64, 0.54, 0.34), (11, 28, 12), 0.006, 0.39)
    flesh = material("Apple flesh", (0.88, 0.81, 0.49), (11, 12, 10), 0.005, 0.35)
    peel = material("Red apple peel", (0.58, 0.041, 0.012), (5, 6, 8), 0.006, 0.31)
    water = material("Water droplet", (0.22, 0.69, 0.90), (1, 1, 1), 0, 0.1)
    water.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.78

    base = box("Lower paper half", (0, -length / 2, paper_depth / 2), (width, length, paper_depth), page, 0)
    # Tilt the upper half around the common crease without translating its inner edge.
    angle = 0.2
    flap = box(
        "Turned-back paper half",
        (0, length * cos(angle) / 2, paper_depth / 2 + length * sin(angle) / 2),
        (width, length, paper_depth),
        page,
        0,
    )
    flap.rotation_euler.x = angle

    y = -length * 0.56
    seed = _oval("Sunflower kernel", -spacing, y, paper_depth, d["seed"], kernel)
    seed.rotation_euler.z = -0.5
    apple_width, apple_depth, apple_height = d["apple"]
    apple = box("Cut apple", (0, y, paper_depth + apple_height / 2), d["apple"], flesh, 0.13)
    box("Red peel edge", (0, y + apple_depth / 2 - 0.06, paper_depth + 0.29), (0.78, 0.13, 0.50), peel, 0.06)
    diameter = d["drop_radius"] * 2
    drop = _oval("Water control", spacing, y, paper_depth, (diameter, diameter, 0.18), water)

    for x, name in zip((-spacing, 0, spacing), "ABC", strict=True):
        label = bpy.data.curves.new(f"Position {name}", "FONT")
        label.body = name
        label.size = 0.82
        label.align_x = "CENTER"
        label.materials.append(graphite)
        mark = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(mark)
        mark.location = (x, y - 1.65, paper_depth + 0.003)

    bpy.context.view_layer.update()
    paper_x, paper_y, paper_z = _bounds(base)
    crease = flap.matrix_world @ Vector((0, -length / 2, 0))
    if not (
        isclose(crease.y, paper_y[1], abs_tol=0.00001)
        and isclose(crease.z, paper_depth / 2, abs_tol=0.00001)
        and isclose(flap.dimensions.x, width, abs_tol=0.00001)
        and isclose(flap.dimensions.y, length, abs_tol=0.00001)
    ):
        raise ValueError("Both measured halves must meet at the crease")
    if min(apple_width, apple_depth) > 1:
        raise ValueError("The paper model expects a small piece of apple about one centimetre across")
    previous = paper_x[0]
    for sample in (seed, apple, drop):
        (left, right), (near, far), (bottom, _) = _bounds(sample)
        if not (
            previous < left < right < paper_x[1]
            and paper_y[0] < near < far < paper_y[1]
            and isclose(bottom, paper_z[1], abs_tol=0.00001)
        ):
            raise ValueError("Each sample must rest in a separate space on the lower half")
        previous = right
    print(
        f"Paper measured {paper_x[1] - paper_x[0]:g} × {2 * (paper_y[1] - paper_y[0]):g} cm; sample centres {spacing:g} cm apart"
    )

    table = material("Slate blue table", (0.15, 0.26, 0.37), (6, 6, 7), 0.008)
    box("Tabletop", (0, 0, -0.5), (125, 125, 1), table, 0.08)
    light((-12, -9, 20), (0, 0, 0), 4300, 11)
    light((10, 7, 17), (0, 0, 0), 3000, 10)
