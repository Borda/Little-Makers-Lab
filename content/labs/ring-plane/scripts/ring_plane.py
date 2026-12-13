"""Assemble the hoop glider and measure both ring joints.

Purpose: Give the artist a dimensioned reference for the two loop wings and the bare paper straw.
Scope: Read centimetres from out/geometry.json and model the circumference, overlap, width and straw contact.
    The scene is a static tabletop build. The same model is turned end for end during the experiment.
Usage: Run make model ring-plane or make lab ring-plane from the repository root.
Outputs: Populate Blender's current collection with a paper straw, two paper hoops, tape and a tabletop.
Failure: Reject impossible dimensions or loss of contact before Blender saves the scene.
Used by: The studio loader for the ring-plane model and the illustrated Czech lab opening.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _hoop(x, d, length, paper):
    """Wrap one strip with its overlap centred along the straw contact line."""
    width = d["strip_width"]
    overlap = d["seam_overlap"]
    radius = (length - overlap) / tau
    thickness = d["paper_thickness"]
    center = d["straw_diameter"] + radius + thickness / 2
    # Include the bottom tangent exactly, then curl the seam's second layer inward.
    steps = 96
    half_overlap = overlap / (2 * radius)
    angles = sorted({0.0, *(tau * i / steps - half_overlap for i in range(steps + 1))})
    profile = [(angle, radius) for angle in angles]
    profile += [(tau - half_overlap + 2 * half_overlap * i / 6, radius - thickness) for i in range(1, 7)]
    vertices = [
        (edge, roll * sin(angle), center - roll * cos(angle)) for angle, roll in profile for edge in (x, x + width)
    ]
    mesh = bpy.data.meshes.new("Rolled paper")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
    mesh.update()
    hoop = bpy.data.objects.new("Paper hoop", mesh)
    bpy.context.collection.objects.link(hoop)
    hoop.data.materials.append(paper)
    for face in mesh.polygons:
        face.use_smooth = True
    solidify = hoop.modifiers.new("Paper thickness", "SOLIDIFY")
    solidify.thickness = thickness
    solidify.offset = 0
    return hoop, radius


def assemble() -> None:
    """Check equal axial widths and the support of both hoop seams on the straw."""
    d = dimensions()
    small, large = d["strip_lengths"]
    span = d["straw_length"]
    width = d["strip_width"]
    overlap = d["seam_overlap"]
    straw_radius = d["straw_diameter"] / 2
    if not (0 < overlap < small < large and 0 < 2 * width < span and straw_radius > 0):
        raise ValueError("Both unequal hoops must close and fit on separate straw ends")
    straw_color = material("Blue paper straw", (0.12, 0.32, 0.54), (12, 5, 5), 0.006)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=straw_radius, depth=span, location=(0, 0, straw_radius), rotation=(0, pi / 2, 0)
    )
    straw = bpy.context.object
    straw.name = "Paper straw"
    straw.data.materials.append(straw_color)
    for face in straw.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    straw_vertices = [straw.matrix_world @ v.co for v in straw.data.vertices]
    straw_ends = (min(v.x for v in straw_vertices), max(v.x for v in straw_vertices))
    straw_top = max(v.z for v in straw_vertices)
    for length, x, color, end, outer in [
        (small, -span / 2, (0.02, 0.46, 0.39), straw_ends[0], min),
        (large, span / 2 - width, (0.96, 0.40, 0.035), straw_ends[1], max),
    ]:
        paper = material("Dyed craft paper", color, (15, 15, 15), 0.009)
        hoop, radius = _hoop(x, d, length, paper)
        coords = [v.co for v in hoop.data.vertices]
        x_values = [v.x for v in coords]
        if not isclose(max(x_values) - min(x_values), width, abs_tol=0.0001):
            raise ValueError("Hoop width does not match the strip")
        if not isclose(outer(x_values), end, abs_tol=0.0001):
            raise ValueError("Hoop must be flush with its straw end")
        # A layer of paper can separate the seam overlap from the ideal tangent.
        seam = min(coords, key=lambda v: v.z)
        if abs(seam.z - straw_top) > 2 * d["paper_thickness"] or abs(seam.y) > straw_radius:
            raise ValueError("Hoop seam does not land on the straw")
        print(
            f"Hoop fit verified: {length:g} cm strip, {width:g} cm wide, "
            f"{2 * radius:.2f} cm diameter with {overlap:g} cm overlap"
        )
    table = material("Cool matte table", (0.32, 0.38, 0.49), (7, 7, 7), 0.006, 0.83)
    box("Table", (0, 0, -0.5), (120, 110, 1), table, 0.1)
    light((-19, -20, 32), (0, 0, 3), 6500, 22)
    light((22, 9, 21), (0, 0, 2), 5000, 26)
