"""Build the foil watershed and check both slopes against the supporting roll.

Purpose: Give the publication an editable opening view of a drainage divide with two contrasting catchments.
Scope: Read nominal centimetre dimensions from the lab geometry record. The sculpted foil, towel and two start
    marks show the setup before the first drop and are never used as a fluid simulation or a field map.
Usage: Use make model watershed-ridge or make render watershed-ridge from the repository root.
Outputs: Add the baking tray, foil, cloth roll, start marks and tabletop lighting to the shared studio.
Failure: Reject geometry with an uncovered roll, a slope that climbs toward its hollow, or a foil rim outside the tray.
Used by: The worksheet build and standalone model tools.
"""

from itertools import pairwise
from math import dist, pi, sqrt

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material


def _landscape(d: dict, base: float, surface: bpy.types.Material) -> None:
    """Form continuous foil with downhill paths from either side of the ridge."""
    edge = d["foil_half_width"]
    depth = d["foil_half_depth"]
    hollow = d["hollow_x"]
    ridge = d["ridge_height"]
    profile = [
        (-edge, 0.95),
        (-hollow - 2, 0.30),
        (-hollow, 0.15),
        (-hollow + 1.2, 0.24),
        (-4.2, 0.85),
        (-2.4, 3.27),
        (-1.2, 4.21),
        (0, ridge),
        (1.2, 4.21),
        (2.4, 3.27),
        (4.2, 0.85),
        (hollow - 1.2, 0.24),
        (hollow, 0.15),
        (hollow + 2, 0.30),
        (edge, 0.95),
    ]
    sections = len(profile)
    vertices = []
    for row in range(13):
        y = depth * (row - 6) / 6
        shift = [0, 0.4, 0.18, -0.3, -0.6, -0.35, 0, 0.38, 0.55, 0.22, -0.19, -0.35, 0][row]
        rim = 0.55 if row in (0, 12) else 0
        for col, (x, height) in enumerate(profile):
            inward = 1 - abs(x) / edge
            # Keep the basin centres at the measured level while breaking up the broad facets.
            crease = 0 if col in (2, 7, 12) else 0.042 * ((row * 7 + col * 3) % 5 - 2)
            # Close each valley floor toward its ends so that it reads as a hollow.
            bowl = 0.35 * ((row - 6) / 6) ** 2 if col in (1, 2, 3, 11, 12, 13) else 0
            z = base + height + crease + bowl + rim * (1 - height / ridge)
            vertices.append((x + 0.60 * shift * inward, y, z))
    faces: list[tuple[int, ...]] = []
    for row in range(12):
        for col in range(sections - 1):
            a = row * sections + col
            b = a + sections
            faces.extend(((a, a + 1, b), (a + 1, b + 1, b)))
    mesh = bpy.data.meshes.new("Crumpled foil mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    foil = bpy.data.objects.new("Aluminium ridge and twin hollows", mesh)
    bpy.context.collection.objects.link(foil)
    mesh.materials.append(surface)
    foil.modifiers.new("Folded foil thickness", "SOLIDIFY").thickness = 0.024

    # Measure cross-sections on the finished mesh before adding the illustrative water.
    for row in range(1, 12):
        start = row * sections
        heights = [vertex.co.z for vertex in mesh.vertices[start : start + sections]]
        crest = heights[7]
        for path in (heights[2:8], heights[7:13][::-1]):
            if crest != max(path) or any(lower >= upper for lower, upper in pairwise(path)):
                raise ValueError(f"Foil row {row} does not slope continuously to its hollows")
    width, length = d["tray_inside"]
    foil_width, foil_depth = d["foil_sheet"]
    extent = [max(abs(vertex.co[i]) for vertex in mesh.vertices) for i in range(2)]
    if not (extent[0] * 2 < min(width, foil_width) and extent[1] * 2 < min(length, foil_depth)):
        raise ValueError("The folded sheet must fit inside the tray and use less than the flat width and depth")
    longest_strip = max(
        sum(dist(a, b) for a, b in pairwise(vertices[row * sections : (row + 1) * sections])) for row in range(13)
    )
    if longest_strip > foil_width - 2 * d["foil_fold"]:
        raise ValueError(f"The developed foil needs {longest_strip:.2f} cm across the ridge")
    # Sample the cylinder's upper envelope against the triangulated foil, including between cross-sections.
    envelope = BVHTree.FromPolygons(vertices, faces, all_triangles=True)
    radius = d["towel_radius"]
    length = d["towel_length"]
    clearance = []
    for row in range(25):
        y = length * (row - 12) / 24
        for col in range(33):
            x = radius * (col - 16) / 16
            cloth_top = base + radius + sqrt(max(0, radius**2 - x**2))
            surface_point, _, _, _ = envelope.ray_cast((x, y, base + ridge + 1), (0, 0, -1))
            if surface_point is None or surface_point.z - cloth_top < 0.025:
                raise ValueError(f"Foil intersects the roll near {x:.2f}, {y:.2f} cm")
            clearance.append(surface_point.z - cloth_top)
    paths = [mesh.vertices[6 * sections + index].co for index in (2, 7, 12)]
    fall = paths[1].z - paths[0].z
    print(f"Foil fit verified: {extent[0] * 2:g} × {extent[1] * 2:g} cm; opposing hollows {fall:.2f} cm below ridge")
    print(f"Developed strip: {longest_strip:.2f} cm; closest sampled clearance above the roll: {min(clearance):.2f} cm")
    # Mark one start on each slope at the printed distance from the crest, measured along the foil.
    ink = material("Black marker dot", (0.002, 0.004, 0.008), (1, 1, 1), 0.0, 0.9)
    first = dist(profile[7], profile[8])
    share = (d["start_distance"] - first) / dist(profile[8], profile[9])
    if not 0 < share < 1:
        raise ValueError("The start must lie on the steep part of the slope")
    offset = profile[8][0] + share * (profile[9][0] - profile[8][0])
    for side in (-1, 1):
        point, normal, _, _ = envelope.ray_cast((side * offset, 0, base + ridge + 1), (0, 0, -1))
        if point is None:
            raise ValueError("A start mark misses the foil")
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.42, depth=0.09, location=point)
        dot = bpy.context.object
        dot.name = "Start mark"
        dot.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()
        dot.data.materials.append(ink)
    print(f"Start marks: {d['start_distance']} cm along the foil, {offset:.2f} cm beside the crest")


def assemble() -> None:
    """Place the terrain in a raised-rim tray above the towel."""
    d = dimensions()
    width, length = d["tray_inside"]
    rim = d["tray_wall"]
    base = d["tray_bottom"]
    enamel = material("Marine blue enamel", (0.06, 0.22, 0.35), (8, 8, 8), 0.012, 0.36)
    foil = material("Creased aluminium", (0.65, 0.73, 0.80), (4, 6, 6), 0.09, 0.31)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.86
    box("Tray floor", (0, 0, base / 2), (width + 2 * rim, length + 2 * rim, base), enamel, 0.12)
    for side in (-1, 1):
        box("Tray side", (side * (width + rim) / 2, 0, base + 0.8), (rim, length + 2 * rim, 1.6), enamel, 0.16)
        box("Tray end", (0, side * (length + rim) / 2, base + 0.8), (width, rim, 1.6), enamel, 0.16)

    radius = d["towel_radius"]
    length = d["towel_length"]
    cloth = material("Apricot cotton towel", (0.85, 0.47, 0.13), (11, 11, 10), 0.08)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=length, location=(0, 0, base + radius), rotation=(pi / 2, 0, 0)
    )
    towel = bpy.context.object
    towel.name = "Rolled towel under the ridge"
    towel.data.materials.append(cloth)
    bpy.context.view_layer.update()
    corners = [towel.matrix_world @ Vector(vertex) for vertex in towel.bound_box]
    roll_length, roll_height = [max(v[i] for v in corners) - min(v[i] for v in corners) for i in (1, 2)]
    if not (roll_length < 2 * d["foil_half_depth"] and 0 <= d["ridge_height"] - roll_height <= 0.4):
        raise ValueError("The roll must fit beneath the foil and reach the crest")
    print(f"Towel fit verified: {roll_length:.2f} cm long, {roll_height:.2f} cm diameter")
    _landscape(d, base, foil)
    table = material("Warm porcelain worktop", (0.79, 0.73, 0.62), (8, 8, 8), 0.01)
    box("Table", (0, 0, -0.65), (150, 150, 1.3), table, 0.12)
    light((-20, -14, 33), Vector((0, 0, 2)), 10000, 25)
    light((17, 19, 26), Vector((0, 0, 2)), 8200, 20)
