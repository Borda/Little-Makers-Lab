"""Build the bowl and three teaching poses of a shallow water vortex.

Purpose: Let the illustrator show the water surface from the side and verify assembly clearances at the stated fill.
Scope: Read centimetres from out/geometry.json and model water surfaces around the same mean depth.
    Shapes are static illustrations for observations of a stirred bowl, with no speed or timing assigned to a pose.
Usage: Run make model water-vortex or make render water-vortex from the project root.
Outputs: Add the bowl, spoon, tray, paper and still water to the shared studio. Log each pose's
    mesh volume, dip and rim clearance.
Failure: Raise ValueError when water crosses the bowl edges, its volume changes or accessories do not fit.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from math import cos, isclose, pi, sin, tau

import bmesh
import bpy
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

_SEGMENTS = 96
_BOWL_X = -3
_BOWL_Y = 0.9


def _lathe(name, profile, finish, wave_height=0):
    """Join circular sections with optional surface ripples and seal both ends."""
    n = _SEGMENTS
    radius = profile[0][0]
    vertices = [
        (
            _BOWL_X + r * cos(i * tau / n),
            _BOWL_Y + r * sin(i * tau / n),
            # A whole number of waves in each ring preserves its mean height.
            z + wave_height * sin(pi * r / radius) ** 2 * cos(20 * r / radius - 3 * i * tau / n),
        )
        for r, z in profile
        for i in range(n)
    ]
    faces = [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _water_pose(radius, wall, depth, dip, bowl_top, finish):
    """Verify the mesh volume, dip and closure below the rim for one pose."""
    profile = [(radius, wall)]
    # Shift the wall crest so the mean depth and the edge-to-centre dip are unchanged.
    for i in range(64, 0, -1):
        fraction = i / 64
        dish = fraction**2 - 0.5
        crest = fraction**24 - fraction**2 + 0.5 - 1 / 13
        profile.append((radius * fraction, wall + depth + dip * (dish + 0.07 * crest)))
    surface = _lathe("Water surface", profile, finish, wave_height=0.075 * dip)
    vertices = surface.data.vertices
    edge = vertices[_SEGMENTS].co.z
    centre = vertices[-1].co.z
    headroom = bowl_top - max(vertex.co.z for vertex in vertices)
    mesh = bmesh.new()
    try:
        mesh.from_mesh(surface.data)
        volume = mesh.calc_volume()
    finally:
        mesh.free()
    if not isclose(pi * radius**2 * depth, volume, abs_tol=0.6):
        raise ValueError(f"Expected a consistent fill, measured {volume:.2f} ml")
    if not isclose(dip, edge - centre, abs_tol=0.002) or headroom < 2:
        raise ValueError("The surface must preserve the intended dip and leave at least 2 cm below the rim")
    print(f"Dip {edge - centre:.3f} cm. Water {volume:.2f} ml. Rim headroom {headroom:.2f} cm.")
    return surface


def _spoon(length, width, finish):
    """Lay the metal spoon clear of the bowl, with a visibly recessed scoop."""
    scoop_len = 4.5
    x = 0.0
    y = -8.25
    profile = [(1.0, 0.66), (0.65, 0.39), (0.30, 0.27)]
    vertices = [
        (x + scoop_len / 2 * r * cos(i * tau / 48), y + width / 2 * r * sin(i * tau / 48), z)
        for r, z in profile
        for i in range(48)
    ]
    faces = [
        (a, (a + 1) % 48 + start, (a + 1) % 48 + start + 48, a + 48)
        for start in (0, 48)
        for a in range(start, start + 48)
    ]
    faces.append(tuple(range(96, 144)))
    mesh = bpy.data.meshes.new("Spoon scoop")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    scoop = bpy.data.objects.new("Spoon scoop", mesh)
    bpy.context.collection.objects.link(scoop)
    solidify = scoop.modifiers.new("Metal thickness", "SOLIDIFY")
    solidify.thickness = 0.08
    handle_len = length - scoop_len + 0.2
    handle = box(
        "Spoon handle", (x + scoop_len / 2 - 0.2 + handle_len / 2, y, 0.65), (handle_len, 0.95, 0.18), finish, 0.09
    )
    spoon_points = [v.co for v in mesh.vertices] + [handle.matrix_world @ v.co for v in handle.data.vertices]
    return spoon_points


def assemble() -> None:
    """Check all teaching poses and keep still water in the opening view, so the picture does not answer the
    question."""
    d = dimensions()
    r, h, wall = d["bowl_radius"], d["bowl_height"], d["wall"]
    tray_x, tray_y = d["tray"]
    outer = r + wall
    rim = outer + wall * 0.65
    if rim + abs(_BOWL_X) >= tray_x / 2 - 0.4 or rim + abs(_BOWL_Y) >= tray_y / 2 - 0.4:
        raise ValueError("The bowl must fit inside the tray")
    plastic = material("Clear bowl", (0.57, 0.86, 0.99), (1, 1, 1), 0, 0.12)
    clear_wall(plastic)
    # The short rolled lip catches a highlight and leaves the working wall straight.
    bowl_profile = [
        (outer - 0.05, 0),
        (outer, 0.05),
        (outer, h - 0.24),
        (outer + wall * 0.42, h - 0.18),
        (rim, h - 0.10),
        (outer + wall * 0.48, h - 0.03),
        (outer, h),
        (r + 0.05, h),
        (r, h - 0.06),
        (r, wall),
    ]
    _lathe("Clear bowl", bowl_profile, plastic)
    blue = material("Blue water", (0.055, 0.42, 0.64), (1, 1, 1), 0, 0.18)
    # A stronger tint than real water keeps the still level legible through two clear walls.
    liquid(blue, (0.36, 0.72, 0.9), ripple=0.012, transmission=0.9)
    for index, dip in enumerate(d["dip_depths"]):
        surface = _water_pose(r - 0.012, wall, d["water_depth"], dip, h, blue)
        if index:
            bpy.data.objects.remove(surface, do_unlink=True)

    steel = material("Spoon steel", (0.67, 0.72, 0.76), (1, 1, 1), 0, 0.32)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.74
    points = _spoon(d["spoon_length"], d["spoon_width"], steel)
    spoon_right = max(v.x for v in points)
    spoon_bowl = _BOWL_Y - outer - max(v.y for v in points)
    if (
        max(abs(v.x) for v in points) >= tray_x / 2 - 0.4
        or min(v.y for v in points) <= -tray_y / 2 + 0.4
        or spoon_bowl <= 0.4
    ):
        raise ValueError("The spoon must fit between the bowl and the front tray lip")
    print(f"Spoon length {spoon_right - min(v.x for v in points):.2f} cm. Bowl clearance {spoon_bowl:.2f} cm.")

    tray = material("Teal tray", (0.018, 0.25, 0.24), (4, 4, 4), 0.003, 0.4)
    box("Tray", (0, 0, -0.23), (tray_x, tray_y, 0.46), tray, 0.14)
    for sign in (-1, 1):
        box("Tray lip", (sign * (tray_x / 2 - 0.18), 0, 0.25), (0.36, tray_y, 0.5), tray, 0.12)
        box("Tray lip", (0, sign * (tray_y / 2 - 0.18), 0.25), (tray_x - 0.72, 0.36, 0.5), tray, 0.12)
    paper = material("Paper backdrop", (0.97, 0.93, 0.83), (15, 15, 15), 0.001)
    paper_x, paper_z = d["paper"]
    paper_y = _BOWL_Y + outer + 0.6
    front = paper_y - d["paper_foot"]
    if paper_y >= tray_y / 2 - 0.4 or front >= _BOWL_Y + outer - 1 or abs(_BOWL_X) + paper_x / 2 >= tray_x / 2 - 0.4:
        raise ValueError("The paper must stand on the tray with its foot at least 1 cm under the bowl")
    print(f"Paper foot reaches {_BOWL_Y + outer - front:.2f} cm under the bowl.")
    box("Paper", (_BOWL_X, paper_y, paper_z / 2), (paper_x, 0.09, paper_z), paper, 0.02)
    # The two layers of the foot are too thin to lift the bowl visibly.
    box("Paper foot", (_BOWL_X, (paper_y + front) / 2, 0.01), (paper_x, d["paper_foot"], 0.04), paper, 0)
    table = material("Warm tabletop", (0.65, 0.47, 0.32), (3, 10, 4), 0.009)
    box("Table", (0, 0, -0.97), (300, 300, 1), table, 0)
    light((-20, -27, 38), (0, 0, 3), 9000, 27)
    light((24, 19, 28), (0, 0, 3), 6800, 23)
    # A narrow reflection above the paper shows changing slopes across the dip.
    light((-8, 18, 22), (_BOWL_X, _BOWL_Y, 3), 1400, 15)
    strip = bpy.context.object.data
    strip.shape = "RECTANGLE"
    strip.size_y = 2.5
