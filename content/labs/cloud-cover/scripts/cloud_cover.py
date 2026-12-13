"""Build the three gridded skies and their paper row guide.

Purpose: Check the scale and alignment of a paper tool for counting cloud-covered grid points.
Scope: Model an illustrative sheet with three different cloud outlines, equal square grids, and a movable folded
    paper guide. Geometry uses the local centimetre measurements and the outline coordinates expressed in grid squares.
Usage: Run make model cloud-cover or make render cloud-cover from the repository root.
Outputs: Add the sky worksheet, paper guide, table surface and lighting to the shared studio scene. Log the measured
    guide fit and safe clearance at the four row positions used by the child.
Failure: Raise an error before publishing the scene when the guide covers sampling points or misses the paper.
Used by: The lab's standalone model and illustration pipeline.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _cloud_face(x, side, z, outline, paper):
    """Lay the cloud polygon on the blue printed square."""
    vertices = [(x + side * (i / 4 - 0.5), side * (0.5 - j / 4), z) for i, j in outline]
    mesh = bpy.data.meshes.new("Cloud ink")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(len(vertices))))])
    mesh.update()
    cloud = bpy.data.objects.new("Cloud silhouette", mesh)
    bpy.context.collection.objects.link(cloud)
    cloud.data.materials.append(paper)


def assemble() -> None:
    """Place the guide alongside each row and leave it at the third on sky B."""
    d = dimensions()
    side, pitch = d["picture_side"], d["picture_pitch"]
    page_z = d["sheet_thickness"]
    margin = d["sheet_margin"]
    depth = side + 2 * margin + d["guide_depth"]
    width = 2 * pitch + side + 2 * margin
    sheet_y = -d["guide_depth"] / 2
    ivory = material("Ivory paper", (0.92, 0.84, 0.68), (15, 18, 18), 0.005)
    sky = material("Blue printing ink", (0.13, 0.50, 0.78), (15, 15, 20), 0.003)
    white = material("White cloud ink", (0.94, 0.94, 0.92), (15, 15, 20), 0.002)
    ink = material("Dark blue ink", (0.025, 0.09, 0.17), (8, 8, 22), 0.002)
    gold = material("Ochre folded paper", (0.89, 0.50, 0.11), (20, 7, 25), 0.004)
    sheet = box("Worksheet", (0, sheet_y, page_z / 2), (width, depth, page_z), ivory, 0.01)
    step = side / 4
    for x, outline in zip((-pitch, 0, pitch), d["cloud_outlines"], strict=True):
        box("Printed blue sky", (x, 0, page_z + 0.003), (side, side, 0.006), sky, 0)
        _cloud_face(x, side, page_z + 0.007, outline, white)
        for index in range(5):
            offset = step * (index - 2)
            line = 0.025 if index in (0, 4) else 0.012
            box("Grid row line", (x, offset, page_z + 0.01), (side, line, 0.004), ink, 0)
            box("Grid column line", (x + offset, 0, page_z + 0.01), (line, side, 0.004), ink, 0)
        for i in range(4):
            for j in range(4):
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=16,
                    radius=0.075,
                    depth=0.008,
                    location=(x + (i - 1.5) * step, (j - 1.5) * step, page_z + 0.018),
                )
                dot = bpy.context.object
                dot.name = "Sampling point"
                dot.data.materials.append(ink)

    guide_width, guide_depth, guide_thickness = d["guide_width"], d["guide_depth"], d["guide_thickness"]
    guide = box(
        "Folded guide",
        (0, 0, page_z + guide_thickness / 2),
        (guide_width, guide_depth, guide_thickness),
        gold,
        0.024,
    )
    if not side <= guide.dimensions.x < pitch or not isclose(
        guide.location.z - guide.dimensions.z / 2, sheet.dimensions.z, abs_tol=0.00001
    ):
        raise ValueError("The strip must span one picture and rest on the sheet")
    for row in range(4):
        dot_y = side / 2 - (row + 0.5) * step
        guide.location.y = dot_y - d["guide_clearance"] - guide_depth / 2
        upper_edge = guide.location.y + guide.dimensions.y / 2
        lower_edge = guide.location.y - guide.dimensions.y / 2
        if not (
            dot_y - step + 0.075 < lower_edge
            and upper_edge < dot_y - 0.075
            and lower_edge > sheet_y - sheet.dimensions.y / 2
        ):
            raise ValueError(f"Guide at row {row + 1} covers a point or overruns the sheet")
        print(f"Cloud grid row {row + 1}: {dot_y - upper_edge:.2f} cm clearance from guide edge")
    guide.location.y = -0.5 * step - d["guide_clearance"] - guide_depth / 2
    desk = material("Blue-grey tabletop", (0.25, 0.43, 0.52), (5, 6, 8), 0.009)
    box("Table", (0, 0, -1), (80, 60, 2), desk, 0.2)
    light((-12, -6, 30), (0, 0, 0), 6800, 20)
    light((14, 12, 24), (0, 0, 0), 2400, 16)
