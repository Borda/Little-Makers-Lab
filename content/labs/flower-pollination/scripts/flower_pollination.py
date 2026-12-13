"""Show a brush beside a row of paper flowers used to model pollen transfer.

Purpose: Illustrate one yellow paint source and three equal receiving centres in the same visit order.
Scope: Build the paper, drawn flowers, paint drop and brush using illustrative sizes in centimetres.
    The scene shows the setup before a trial and leaves receiving centres blank.
Usage: Run make model flower-pollination or make lab flower-pollination from the repository root.
Outputs: Add the parts and tabletop to the shared studio and report the flower and brush clearances.
Failure: Raise ValueError if the flowers touch, a petal falls outside the sheet, or a brush misses the paint target in width.
Used by: tools/studio.py when it saves the Blender scene and renders the opening.
"""

from math import cos, pi, sin

import bpy
from studio import box, dimensions, light, material


def _disc(name, x, y, z, radius, depth, pigment):
    """Place ink, a pale centre or a drop as a shallow round mesh."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(pigment)
    return obj


def _width(mesh, axis):
    """Read the extent of the generated mesh along a local axis."""
    coords = [vertex.co[axis] for vertex in mesh.data.vertices]
    return max(coords) - min(coords)


def assemble() -> None:
    """Stage a row of equal flowers and verify the four printed footprints."""
    d = dimensions()
    width, length, paper_depth = d["paper"]
    centres = d["flower_centres"]
    cy = d["flower_y"]
    offset, petal_radius, centre_radius = d["petal_offset"], d["petal_radius"], d["centre_radius"]
    if len(centres) != 4:
        raise ValueError("A strip needs one donor and three receivers")
    cx = max(abs(x) for x in centres)
    if cx + offset + petal_radius >= width / 2 or abs(cy) + offset + petal_radius >= length / 2:
        raise ValueError("A flower lies outside the paper")

    table = material("Dark teal worktop", (0.055, 0.27, 0.26), (3, 4, 5), 0.013)
    paper = material("White drawing paper", (0.85, 0.83, 0.73), (16, 16, 16), 0.007)
    violet = material("Violet pencil", (0.36, 0.16, 0.53), (28, 28, 28), 0.008)
    centre_colour = material("Uncoloured centre", (0.89, 0.88, 0.78), (14, 14, 14), 0.005)
    yellow = material("Golden yellow paint", (0.88, 0.49, 0.014), (12, 12, 12), 0.007, 0.31)
    box("Table", (0, 0, -1), (76, 64, 2), table, 0)
    box("Drawing paper", (0, 0, paper_depth / 2), tuple(d["paper"]), paper, 0)

    last_edge = -width / 2
    for index, cx in enumerate(centres, start=1):
        # Use a single ink surface so overlapping petals cannot share the same render plane.
        outline = []
        for point in range(120):
            angle = 2 * pi * point / 120
            radius = offset + petal_radius * (0.50 + 0.50 * cos(6 * angle))
            outline.append((cx + radius * cos(angle), cy + radius * sin(angle), paper_depth + 0.014))
        bloom = bpy.data.meshes.new(f"Flower {index} outline")
        bloom.from_pydata(outline, [], [tuple(range(len(outline)))])
        bloom.update()
        flower = bpy.data.objects.new(f"Flower {index}", bloom)
        bpy.context.collection.objects.link(flower)
        bloom.materials.append(violet)
        left, right = min(v.co.x for v in bloom.vertices), max(v.co.x for v in bloom.vertices)
        if left <= last_edge or right >= width / 2:
            raise ValueError("Flowers must stay separate inside the strip")
        centre = _disc(f"Centre {index}", cx, cy, paper_depth + 0.029, centre_radius, 0.023, centre_colour)
        print(
            f"Flower {index}: span {right - left:.2f} cm, gap at left {left - last_edge:.2f} cm, "
            f"centre {_width(centre, 0):.2f} cm"
        )
        last_edge = right

    paint = _disc("Paint on donor centre", centres[0], cy, paper_depth + 0.08, centre_radius * 0.66, 0.12, yellow)
    handle_colour = material("Ochre wood", (0.73, 0.33, 0.064), (8, 3, 8), 0.009)
    ferrule_colour = material("Brushed aluminium", (0.53, 0.6, 0.65), (16, 7, 9), 0.004)
    bristle_colour = material("Dry brown bristles", (0.15, 0.065, 0.026), (8, 18, 19), 0.015)
    box("Paintbrush handle", (1.45, -1.72, 0.37), (8.5, 0.61, 0.61), handle_colour, 0.27)
    box("Ferrule", (-3.54, -1.72, 0.37), (1.5, 0.76, 0.61), ferrule_colour, 0.17)
    tip = box("Brush tip", (-4.65, -1.72, 0.29), (0.73, 0.56, 0.45), bristle_colour, 0.17)
    tip_width = _width(tip, 1)
    if tip_width >= _width(paint, 1):
        raise ValueError("The brush tip must fit on the yellow paint spot")
    print(f"Brush tip {tip_width:.2f} cm, source spot {_width(paint, 1):.2f} cm")
    light((-20, -14, 29), (0, 0, 0), 6600, 15)
    light((10, 9, 24), (0, 0, 0), 3500, 15)
