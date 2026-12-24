"""Build the box tent and two fitted lighting variants for the lantern card.

Purpose: Model a battery flashlight on the floor of a box with a separate paper arch around its beam.
Scope: Dimensions are nominal centimetres. The opening shows the arch installed. The bare-beam comparison
    uses the same flashlight and box. This scene does not calculate brightness or temperature.
Usage: Run make model pocket-lantern or make render pocket-lantern from the repository root.
Outputs: Add the box, nine test crosses, flashlight, tape and open paper arch to the studio.
Failure: The script stops when the arch contacts the flashlight, exceeds the paper blank or does not fit the box.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from itertools import pairwise
from math import hypot, isclose

import bpy
from studio import box, dimensions, light, material


def _cylinder(name, radius, lower, upper, y, finish):
    """Make one ring or casing section along the shared flashlight axis."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=72, radius=radius, depth=upper - lower, location=(0, y, (lower + upper) / 2)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    bevel = obj.modifiers.new("Rounded machined edge", "BEVEL")
    bevel.width = 0.05
    bevel.segments = 4
    return obj


def _arch(d, finish):
    """Fold a single sheet into a broad roof with two tape-down feet."""
    height, foot, span = d["arch_height"], d["arch_foot"], d["arch_half_span"]
    crown = d["arch_flat_half"]
    profile = [(-span - foot, 0), (-span, 0), (-crown, height), (crown, height), (span, 0), (span + foot, 0)]
    developed = sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in pairwise(profile))
    if developed > d["paper_width"]:
        raise ValueError(f"{developed:g} cm arch profile exceeds the paper blank")
    near, far = -d["paper_depth"] / 2 - 1.15, d["paper_depth"] / 2 - 1.15
    mesh = bpy.data.meshes.new("Five creased paper panels")
    verts = [(x, y, z + d["wall"] + d["paper_thickness"]) for x, z in profile for y in (near, far)]
    mesh.from_pydata(verts, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(verts) - 2, 2)])
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new("Open paper arch", mesh)
    bpy.context.collection.objects.link(obj)
    solid = obj.modifiers.new("Paper skin", "SOLIDIFY")
    solid.thickness = d["paper_thickness"]
    return obj, developed


def assemble() -> None:
    """Check that the arch, box and bare flashlight share a stable floor and clear lens."""
    d = dimensions()
    wall, width, depth, height = d["wall"], d["box_width"], d["box_depth"], d["box_height"]
    radius, head = d["flashlight_radius"], d["flashlight_height"] + wall
    surface = material("Dusty plum worktop", (0.32, 0.29, 0.42), (10, 10, 10), 0.009)
    cardboard = material("Warm kraft shoe carton", (0.63, 0.43, 0.25), (9, 14, 18), 0.018)
    dark = material("Painted deep-teal casing", (0.025, 0.16, 0.17), (16, 16, 16), 0.009)
    grip = material("Black rubber flashlight grip", (0.025, 0.042, 0.047), (28, 28, 20), 0.016)
    metal = material("Light silver head ring", (0.64, 0.67, 0.65), (2, 17, 18), 0.008, 0.30)
    lens_finish = material("Pale blue lens", (0.58, 0.76, 0.87), (0.5, 1, 1), 0.004, 0.23)
    paper = material("Ivory translucent baking paper", (0.88, 0.81, 0.64), (22, 14, 19), 0.012)
    tape = material("Golden masking tape", (0.96, 0.61, 0.15), (10, 12, 12), 0.008)
    # The three pencil strengths run from dark to barely visible.
    inks = [
        material("Dark pencil cross", (0.06, 0.04, 0.035), (18, 18, 18), 0.005),
        material("Lighter pencil cross", (0.26, 0.15, 0.08), (18, 18, 18), 0.005),
        material("Faint pencil cross", (0.43, 0.27, 0.14), (18, 18, 18), 0.005),
    ]
    strokes = (0.42, 0.28, 0.18)

    # A shoebox turned on its side is visible through its broad opening.
    floor = box("Box floor", (0, 0, wall / 2), (width, depth, wall), cardboard, 0.07)
    ceiling = box("Box roof", (0, 0, height - wall / 2), (width, depth, wall), cardboard, 0.07)
    box("Rear wall", (0, (depth - wall) / 2, height / 2), (width, wall, height - wall * 2), cardboard, 0.06)
    for side in (-1, 1):
        centre = side * (width - wall) / 2
        box("Side wall", (centre, 0, height / 2), (wall, depth, height - wall * 2), cardboard, 0.06)
        inside = side * (width / 2 - wall - 0.014)
        for z, ink, stroke in zip((15, 10.5, 6), inks, strokes, strict=True):
            box("Side cross stroke", (inside, 1, z), (0.035, 3, stroke), ink, 0.02)
            box("Side cross stroke", (inside, 1, z), (0.035, stroke, 3), ink, 0.02)
    for x, ink, stroke in zip((-6, 0, 6), inks, strokes, strict=True):
        box("Roof cross stroke", (x, 1, height - wall - 0.014), (3, stroke, 0.035), ink, 0.02)
        box("Roof cross stroke", (x, 1, height - wall - 0.014), (stroke, 3, 0.035), ink, 0.02)

    lamp_y = -3.4
    base = _cylinder("Flashlight base", 1.35, wall, wall + 0.45, lamp_y, dark)
    _cylinder("Rubber hand grip", 1.28, wall + 0.45, head - 2.25, lamp_y, grip)
    for cm in range(1, 10):
        z = wall + 0.65 + cm * 0.48
        _cylinder("Raised grip band", 1.34, z, z + 0.10, lamp_y, grip)
    _cylinder("Moulded head", radius, head - 2.25, head - 0.38, lamp_y, dark)
    _cylinder("Lens rim", radius, head - 0.38, head, lamp_y, metal)
    lens = _cylinder("Sealed lens", radius - 0.20, head - 0.14, head + 0.012, lamp_y, lens_finish)

    sheet, developed = _arch(d, paper)
    for side in (-1, 1):
        x = side * (d["arch_half_span"] + d["arch_foot"])
        box("Arch foot tape", (x, -1.15, wall + d["paper_thickness"] + 0.022), (2, 5, 0.044), tape, 0.02)

    bpy.context.view_layer.update()
    floor_z = max((floor.matrix_world @ v.co).z for v in floor.data.vertices)
    torch_z = min((base.matrix_world @ v.co).z for v in base.data.vertices)
    lens_z = max((lens.matrix_world @ v.co).z for v in lens.data.vertices)
    roof_z = max(v.co.z for v in sheet.data.vertices) - d["paper_thickness"]
    gap = roof_z - lens_z
    near, far = min(v.co.y for v in sheet.data.vertices), max(v.co.y for v in sheet.data.vertices)
    sheet_width = 2 * max(v.co.x for v in sheet.data.vertices)
    ceiling_z = min((ceiling.matrix_world @ v.co).z for v in ceiling.data.vertices)
    if not isclose(floor_z, torch_z, abs_tol=0.001) or not (
        -depth / 2 < near < lamp_y - radius < lamp_y + radius < far < depth / 2 - wall
        and radius < d["arch_flat_half"]
        and sheet_width < width - wall * 2
        and d["minimum_gap"] <= gap
        and roof_z < ceiling_z
    ):
        raise ValueError("The lamp and arch must clear each other and fit inside the box")
    print(f"Lantern fit: {developed:.2f} cm of paper, {gap:.2f} cm open lens gap, bare lamp rests on the same floor")
    box("Worktop", (0, 0, -1), (112, 90, 2), surface, 0.2)
    light((-20, -25, 30), (0, 0, 7), 16500, 25)
    light((25, -13, 14), (0, 0, 7), 10000, 24)
    # A broad front light reaches the pencil crosses on the ceiling and side walls.
    light((0, -58, 6), (0, 0, 11), 26000, 30)
