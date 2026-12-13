"""Assemble the spread wings of the weighted glider and check the removable load.

Purpose: Give the illustrator the folded A4 silhouette and the three positions for one sticky tack ball.
Scope: Read centimetres from out/geometry.json. Represent the mid-surfaces and the material folded beneath the
    leading edges. Check each mass location along the finite spine without simulating flight.
Usage: Run make model weighted-glider or make lab weighted-glider from the repository root.
Outputs: Add the glider, tack and table to the shared Blender scene.
Failure: Raise an error before saving the model if the outlines or attachment points are inconsistent.
Used by: The weighted-glider fitting check and illustrated opening image.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _paper(name, vertices, faces, thickness, color):
    """Build folded paper surfaces with a thin edge visible in the opening."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(color)
    modifier = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 0
    return paper


def assemble() -> None:
    """Fold two matching wings and move one ball along the real centre fold."""
    d = dimensions()
    length, half_width = d["length"], d["width"] / 2
    spine = d["spine"]
    thickness = d["paper_thickness"]
    diameter = d["tack_diameter"]
    if not 0 < diameter < spine < half_width < length:
        raise ValueError("Both wing folds must fit the A4 sheet and leave room for the weight")
    start = -length / 2
    end = length / 2
    keel = diameter / 2
    top = keel + spine
    blue = material("Blue copy paper", (0.044, 0.27, 0.53), (20, 20, 20), 0.005)
    darker = material("Fold shadow", (0.025, 0.17, 0.36), (20, 20, 20), 0.005)

    # Each wing shares the straight crease of its vertical spine panel.
    wings = []
    for side in (-1, 1):
        gap = side * thickness / 2
        span = side * (half_width - spine) + gap
        tip = (start + spine, gap, top)
        tail = (end, gap, top)
        outer = (start + half_width, span, top)
        wing = _paper(
            "Wing",
            [tip, tail, (end, span, top), outer, (start + half_width, gap, top)],
            [(0, 1, 2, 3, 4)],
            thickness,
            blue,
        )
        wings.append(wing)
        _paper(
            "Spine side",
            [(start, 0, keel), (end, 0, keel), tail, tip],
            [(0, 1, 2, 3)],
            thickness,
            blue,
        )
        # The corner tucked under the first fold reaches the spine at half the sheet width.
        lower = [(x, y, z - thickness) for x, y, z in (tip, outer, (start + half_width, gap, top))]
        _paper("Tucked corner", lower, [(0, 1, 2)], thickness, darker)

    wing_edges = [max(abs(v.co.y) for v in wing.data.vertices) for wing in wings]
    if not isclose(sum(wing_edges) - thickness, d["width"] - 2 * spine, abs_tol=0.00001):
        raise ValueError("Spread wing width does not match the two crease positions")
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=diameter / 2, location=(0, 0, keel))
    tack = bpy.context.object
    tack.name = "Sticky tack"
    tack.data.materials.append(material("Orange tack", (0.9, 0.25, 0.035), (18, 18, 18), 0.004))
    for polygon in tack.data.polygons:
        polygon.use_smooth = True

    # Measure the ball against the bottom edge in each trial without resizing it.
    for position in d["positions"]:
        tack.location.x = start + position
        bpy.context.view_layer.update()
        corners = [tack.matrix_world @ v.co for v in tack.data.vertices]
        left, right = min(v.x for v in corners), max(v.x for v in corners)
        if not start < left < right < end or not isclose((left + right) / 2 - start, position, abs_tol=0.00001):
            raise ValueError("The sticky tack does not fit on the spine at the specified mark")
        if not isclose(max(v.y for v in corners), diameter / 2, abs_tol=0.00001) or not (
            min(v.z for v in corners) < keel < max(v.z for v in corners)
        ):
            raise ValueError("The sticky tack must straddle the lower fold")
        print(f"Weight fit verified: {position:g} cm from nose, ball {right - left:.2f} cm")
    tack.location.x = start + d["positions"][0]

    print(f"Glider fit verified: spine {spine:g} cm, spread wings {sum(wing_edges) - thickness:.2f} cm")
    surface = material("Apricot desk", (0.78, 0.55, 0.34), (11, 11, 11), 0.009)
    box("Table", (0, 0, -0.5), (140, 120, 1), surface, 0.15)
    light((-30, -15, 36), (0, 0, 2), 9000, 22)
    light((25, 17, 23), (0, 0, 2), 5000, 29)
