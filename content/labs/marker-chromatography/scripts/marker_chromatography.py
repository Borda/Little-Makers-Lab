"""Hang the chromatography sheet and check its starting marks.

Purpose: Show the three ink dots above a shallow water bath in the illustrated opening.
Scope: Read centimetres from out/geometry.json in the isolated lab directory. Model the bath, folded
    paper and pencil as solids. The drawing represents the water at the start of the run and its dry marks.
Usage: Run make model marker-chromatography or make render marker-chromatography from the project root.
Outputs: Add the bath, paper, markers and worktop to the shared studio and report the checked geometry.
Failure: Raise ValueError if the sheet does not fit, the pencil misses the rim or the water covers the dots.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from math import cos, isclose, pi

import bpy
from liquids import liquid
from studio import box, dimensions, light, material


def _vessel(data, x, plastic):
    """Join four rectangular rings to leave an open rectangular bath."""
    width, depth = data["inside_width"], data["inside_depth"]
    wall = data["wall"]
    outside = (width + 2 * wall, depth + 2 * wall)
    rings = [(*outside, 0), (*outside, data["rim"]), (width, depth, data["rim"]), (width, depth, data["base"])]
    vertices = [
        (x + side * w / 2, end * d / 2, z) for w, d, z in rings for side, end in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    faces = [(3, 2, 1, 0), (12, 13, 14, 15)]
    for start in range(0, 12, 4):
        for index in range(4):
            a = start + index
            b = start + (index + 1) % 4
            faces.append((a, b, b + 4, a + 4))
    mesh = bpy.data.meshes.new("Open bath")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bath = bpy.data.objects.new("Clear bath", mesh)
    bpy.context.collection.objects.link(bath)
    mesh.materials.append(plastic)
    return bath


def _tube(name, center, radius, length, finish, *, sides=32):
    """Turn a slender solid along the horizontal pencil axis."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=sides, radius=radius, depth=length, location=center, rotation=(0, pi / 2, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    if sides > 6:
        for face in obj.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01
    return obj


def _paper(data, x, pencil_radius, top, inks):
    """Hang a folded filter and mark the start and stop lines above its lower edge."""
    bottom = data["base"] + data["paper_clearance"]
    paper_y = -pencil_radius - 0.028
    thickness = data["paper_thickness"]
    width = data["paper_width"]
    paper = material("White filter paper", (0.95, 0.93, 0.83), (18, 18, 18), 0.004)
    graphite = material("Pencil guides", (0.36, 0.40, 0.40), (1, 1, 1), 0)
    tape = material("Pale masking tape", (1.0, 0.72, 0.20), (12, 12, 12), 0.004)
    face = box("Filter sheet", (x, paper_y, (bottom + top) / 2), (width, thickness, top - bottom), paper, 0)
    folded = data["paper_length"] - face.dimensions.z
    over = -2 * paper_y
    if not over < folded < data["inside_depth"] / 2:
        raise ValueError("The folded end must wrap over the pencil and stay within the bath")
    box("Fold over pencil", (x, 0, top), (width, over + thickness, thickness), paper, 0)
    box("Folded end", (x, -paper_y, top - (folded - over) / 2), (width, thickness, folded - over), paper, 0)
    # Each strip lies half on the paper and half on the bare pencil, so it joins the two.
    strip, high = data["tape"]
    for side in (-1, 1):
        box("Tape strip", (x + side * width / 2, paper_y - 0.022, top - 0.31), (strip, 0.03, high), tape, 0.012)
    if (width + strip) / 2 >= data["pencil_length"] / 2:
        raise ValueError("The tape strips must end on the pencil")

    marks_y = paper_y - thickness / 2 - 0.005
    guides = [
        box("Graphite guide", (x, marks_y, bottom + h), (width - 0.15, 0.009, 0.045), graphite, 0)
        for h in (data["dot_height"], data["stop_height"])
    ]
    dots = []
    for side, ink in zip((-1, 0, 1), inks, strict=True):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=28,
            radius=data["dot_diameter"] / 2,
            depth=0.01,
            rotation=(pi / 2, 0, 0),
            location=(x + side * data["dot_spacing"], marks_y - 0.01, guides[0].location.z),
        )
        dot = bpy.context.object
        dot.name = f"{ink.name} ink dot"
        dot.data.materials.append(ink)
        dots.append(dot)
    return face, dots, guides[1]


def _verify(data, bath, water, pencil, paper, dots, stop):
    """Check that the pencil rests across the rim, the paper dips and the three dots stay dry."""
    floor = max(
        face.center.z
        for face in bath.data.polygons
        if face.normal.z > 0.99 and len(face.vertices) == 4 and face.center.z < data["rim"] / 2
    )
    water_top = water.location.z + water.dimensions.z / 2
    bottom = paper.location.z - paper.dimensions.z / 2
    submersion = water_top - bottom
    # Dots and pencil are rotated cylinders. Their local bounding boxes do not give world heights.
    air_gap = min((dot.matrix_world @ vertex.co).z for dot in dots for vertex in dot.data.vertices) - water_top
    clearance = (water.dimensions.x - paper.dimensions.x) / 2
    if not (floor < bottom < water_top < stop.location.z < paper.location.z + paper.dimensions.z / 2):
        raise ValueError("Only the lower edge may dip and the stop line must fit on the paper")
    if min(submersion, air_gap, clearance) <= 0:
        raise ValueError("The paper or dots do not fit the wet and dry spans")
    if not (
        isclose(water.location.z - water.dimensions.z / 2, floor, abs_tol=0.00001)
        and isclose(water.dimensions.z, data["water_depth"], abs_tol=0.00001)
    ):
        raise ValueError("The water bath does not have the specified depth")
    rim = max(vertex.co.z for vertex in bath.data.vertices)
    pencil_vertices = [pencil.matrix_world @ vertex.co for vertex in pencil.data.vertices]
    pencil_width = max(vertex.x for vertex in pencil_vertices) - min(vertex.x for vertex in pencil_vertices)
    pencil_overhang = (pencil_width - bath.dimensions.x) / 2
    if pencil_overhang <= 0 or not isclose(min(vertex.z for vertex in pencil_vertices), rim, abs_tol=0.00001):
        raise ValueError("The pencil must sit on both rims")
    gaps = [dots[index + 1].location.x - dots[index].location.x for index in (0, 1)]
    if not all(isclose(gap, data["dot_spacing"], abs_tol=0.00001) for gap in gaps):
        raise ValueError("Use equal dot spacing along the start line")
    print(f"Paper clearance {clearance:.3f} cm per side, immersion {submersion:.3f} cm, dry dot gap {air_gap:.3f} cm")
    print(f"Pencil overhang {pencil_overhang:.3f} cm per side, dots {gaps[0]:.3f} cm apart")


def assemble() -> None:
    """Place the supported paper in the bath and set the three pens nearby."""
    data = dimensions()
    x = -5.8
    plastic = material("Clear bath plastic", (0.87, 0.97, 0.95), (1, 1, 1), 0, 0.10)
    water_finish = material("Clear water", (0.76, 0.90, 0.98), (1, 1, 1), 0, 0.06)
    # A nearly straight light path through the thin wall keeps the dots behind it single and sharp.
    liquid(plastic, tint=(0.90, 0.97, 1.0), ripple=0, index=1.07, transmission=1)
    liquid(water_finish)
    bath = _vessel(data, x, plastic)
    water_depth = data["water_depth"]
    water = box(
        "Shallow water",
        (x, 0, data["base"] + water_depth / 2),
        (data["inside_width"], data["inside_depth"], water_depth),
        water_finish,
        0,
    )
    graphite = material("Graphite tip", (0.05, 0.07, 0.085), (1, 1, 1), 0)
    timber = material("Pencil wood", (0.76, 0.48, 0.25), (1, 17, 17), 0.013)
    yellow = material("Honey-yellow lacquer", (0.85, 0.43, 0.068), (2, 2, 2), 0.004)
    radius = data["pencil_radius"]
    # The hexagonal barrel rests on a flat face, one apothem below its axis.
    half_height = radius * cos(pi / 6)
    pencil_z = data["rim"] + half_height
    length = data["pencil_length"]
    pencil = _tube("Pencil", (x, 0, pencil_z), radius, length, yellow, sides=6)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6,
        radius1=radius,
        radius2=0.045,
        depth=0.85,
        location=(x - length / 2 - 0.425, 0, pencil_z),
        rotation=(0, -pi / 2, 0),
    )
    bpy.context.object.name = "Sharpened pencil wood"
    bpy.context.object.data.materials.append(timber)
    _tube("Pencil lead", (x - length / 2 - 0.90, 0, pencil_z), 0.045, 0.14, graphite, sides=6)

    inks = [
        material(name, colour, (5, 5, 5), 0.004)
        for name, colour in (
            ("Black", (0.03, 0.035, 0.049)),
            ("Green", (0.038, 0.34, 0.15)),
            ("Purple", (0.32, 0.12, 0.48)),
        )
    ]
    white = material("Marker barrels", (0.86, 0.85, 0.77), (5, 5, 5), 0.005)
    for y, ink in zip((1.1, -0.5, -2.1), inks, strict=True):
        _tube("Washable marker", (5.7, y, 0.48), 0.45, 6.7, white)
        _tube(f"{ink.name} cap", (10.4, y, 0.50), 0.50, 2.75, ink)
        _tube(f"{ink.name} end plug", (2.34, y, 0.50), 0.46, 0.34, ink)
    paper, dots, stop = _paper(data, x, radius, pencil_z + half_height, inks)
    bpy.context.view_layer.update()
    _verify(data, bath, water, pencil, paper, dots, stop)

    stand = material("Sage worktop", (0.22, 0.32, 0.27), (4, 4, 4), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), stand, 0)
    for position, power, size in [((-12, 8, 24), 8300, 14), ((13, -16, 20), 4600, 20), ((0, 12, 9), 2100, 13)]:
        light(position, (0, 0, 2), power, size)
