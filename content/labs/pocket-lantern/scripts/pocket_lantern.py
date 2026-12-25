"""Build the box tent and two fitted lighting variants for the lantern card.

Purpose: Model a battery flashlight on the floor of a box with a framed paper shade around its beam.
Scope: Dimensions are nominal centimetres. The opening shows the finished shade with both handles. The bare-beam
    comparison uses the same flashlight and box. This scene does not calculate brightness or temperature.
Usage: Run make model pocket-lantern or make render pocket-lantern from the repository root.
Outputs: Add the box, nine test crosses, flashlight, tape and open shade on its card frame to the studio.
Failure: The script stops when the shade contacts the flashlight, exceeds its card or paper, cannot slide out past the
    flashlight or does not fit the box.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, sin

import bpy
from geometry import mesh_bounds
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


def _ribbon(name, profile, near, far, thickness, finish):
    """Fold one strip along a profile of x and height, between two depths."""
    mesh = bpy.data.meshes.new(name)
    verts = [(x, y, z) for x, z in profile for y in (near, far)]
    mesh.from_pydata(verts, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(verts) - 2, 2)])
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    solid = obj.modifiers.new("Skin", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    return obj


def _length(profile):
    """Measure a folded strip laid flat."""
    return sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in pairwise(profile))


def _check_parts(d):
    """Compare every strip with the sheet it is cut from and the paper with its frame."""
    long, wide = d["card_sheet"]
    cuts = 2 * d["strip_width"] + d["cross_strip"][1] + 2 * d["handle_strip"][1]
    if d["strip_length"] > long or cuts > wide:
        raise ValueError("Cut all card strips from one sheet")
    if not isclose(d["frame_width"], d["strip_width"] / 2) or not isclose(d["cross_strip"][1], d["strip_width"]):
        raise ValueError("Fold every wide strip in half lengthwise")
    if not isclose(d["glue_width"] + d["paper_grip"], d["frame_width"]):
        raise ValueError("Let the paper reach the glue inside the folded strip")
    if not isclose(d["paper_width"] + 2 * d["glue_width"], d["paper_depth"]):
        raise ValueError("Match the depth of the shade to the paper and its two glued edges")
    if not isclose(d["cross_strip"][0], 2 * (d["arch_half_span"] + d["arch_foot"])):
        raise ValueError("Match the cross strip to the outer ends of both feet")


def _handle_profile(d, base):
    """Follow one handle strip over the crown, with a tab on each leg."""
    half, rise, tab = d["handle_half"], d["handle_rise"], d["handle_foot"]
    slope = d["arch_height"] / (d["arch_half_span"] - d["arch_flat_half"])
    start = base + slope * (d["arch_half_span"] - half)
    across = tab / hypot(1, slope)
    arch = [(half * cos(pi * i / 32), start + rise * sin(pi * i / 32)) for i in range(33)]
    lift = 0.12
    return [
        (half + across + lift, start - across * slope),
        *((x + (lift if x > 0 else -lift), z) for x, z in arch),
        (-half - across - lift, start - across * slope),
    ]


def _shade(d, floor, card, paper, tape):
    """Hold one baking paper sheet in two folded card frames, tie the front feet and add both handles."""
    height, foot, span, crown = d["arch_height"], d["arch_foot"], d["arch_half_span"], d["arch_flat_half"]
    layer = 2 * d["card_thickness"]
    base = floor + 1.5 * layer
    flat = [(-span - foot, 0), (-span, 0), (-crown, height), (crown, height), (span, 0), (span + foot, 0)]
    profile = [(x, base + z) for x, z in flat]
    developed = _length(profile)
    if developed > d["strip_length"]:
        raise ValueError(f"{developed:g} cm profile exceeds the card and paper strips")
    near, far, frame = d["shade_y"] - d["paper_depth"] / 2, d["shade_y"] + d["paper_depth"] / 2, d["frame_width"]
    fronts = [(near, near + frame), (far - frame, far)]
    frames = [_ribbon("Folded card frame", profile, y0, y1, layer, card) for y0, y1 in fronts]
    glue = d["glue_width"]
    sheet = _ribbon("Baking paper shade", profile, near + glue, far - glue, d["paper_thickness"], paper)
    tie = box("Card cross strip", (0, near + frame / 2, floor + layer / 2), (2 * (span + foot), frame, layer), card, 0)
    for side in (-1, 1):
        x = side * (span + foot / 2)
        box("Foot tape", (x, near + frame / 2, base + layer / 2 + 0.02), (foot, 1.4, 0.03), tape, 0)
        for y in (near + frame + 0.2, far - frame - 0.2):
            box("Paper tape", (x, y, base + layer / 2 + 0.02), (foot, 1.4, 0.03), tape, 0)
    handle = _handle_profile(d, base)
    if _length(handle) > d["handle_strip"][0]:
        raise ValueError(f"{_length(handle):g} cm handle exceeds its card strip")
    middle = d["handle_strip"][1] / 2
    grips = [
        _ribbon("Card handle", handle, (a + b) / 2 - middle, (a + b) / 2 + middle, layer / 2, card) for a, b in fronts
    ]
    return sheet, frames, tie, grips, developed, _length(handle)


def _check_fit(d, floor, ceiling, lens, parts):
    """Check the lens gap, the clear way out past the flashlight and the room under the box roof."""
    sheet, frames, tie, grips, developed, strip = parts
    bpy.context.view_layer.update()
    radius, lamp = d["flashlight_radius"], d["torch_y"]
    lens_z = mesh_bounds(lens)[2][1]
    crown_z = min(mesh_bounds(sheet)[2][1], *(mesh_bounds(frame)[2][1] - 2 * d["card_thickness"] for frame in frames))
    gap = crown_z - d["paper_thickness"] - lens_z
    if gap < d["minimum_gap"]:
        raise ValueError(f"{gap:g} cm is too little room above the lens")
    window = d["paper_depth"] / 2 - d["frame_width"]
    if abs(d["shade_y"] - lamp) + radius >= window:
        raise ValueError("Keep the whole lens under the paper, clear of the card frame")
    slope = (d["arch_half_span"] - d["arch_flat_half"]) / d["arch_height"]
    beside = d["arch_half_span"] - slope * d["flashlight_height"] - radius
    ahead = lamp - radius - mesh_bounds(tie)[1][1]
    if beside <= 1 or ahead <= 0.5:
        raise ValueError("Leave the flashlight free while the shade slides out")
    depth, wall = d["box_depth"], d["wall"]
    y_near, y_far = mesh_bounds(frames[0])[1][0], mesh_bounds(frames[1])[1][1]
    inside = d["box_width"] / 2 - wall
    if y_near < -depth / 2 or y_far > depth / 2 - wall or mesh_bounds(tie)[0][1] >= inside:
        raise ValueError("The shade must stand inside the box")
    roof = mesh_bounds(ceiling)[2][0] - max(mesh_bounds(grip)[2][1] for grip in grips)
    if roof <= 0:
        raise ValueError("The handles must pass under the box roof")
    if not isclose(mesh_bounds(tie)[2][0], mesh_bounds(floor)[2][1], abs_tol=0.001):
        raise ValueError("Rest the cross strip on the box floor")
    print(
        f"Lantern fit: {developed:.2f} cm of each 40 cm strip, {gap:.2f} cm open lens gap, {beside:.2f} cm beside and "
        f"{ahead:.2f} cm in front of the flashlight, handle strip {strip:.2f} cm, {roof:.2f} cm above the handles"
    )


def assemble() -> None:
    """Check that the shade, box and bare flashlight share a stable floor and clear lens."""
    d = dimensions()
    _check_parts(d)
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
    coral = material("Coral drawing card", (0.86, 0.20, 0.10), (16, 16, 16), 0.008)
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

    lamp_y = d["torch_y"]
    _cylinder("Flashlight base", 1.35, wall, wall + 0.45, lamp_y, dark)
    _cylinder("Rubber hand grip", 1.28, wall + 0.45, head - 2.25, lamp_y, grip)
    for cm in range(1, 10):
        z = wall + 0.65 + cm * 0.48
        _cylinder("Raised grip band", 1.34, z, z + 0.10, lamp_y, grip)
    _cylinder("Moulded head", radius, head - 2.25, head - 0.38, lamp_y, dark)
    _cylinder("Lens rim", radius, head - 0.38, head, lamp_y, metal)
    lens = _cylinder("Sealed lens", radius - 0.20, head - 0.14, head + 0.012, lamp_y, lens_finish)

    _check_fit(d, floor, ceiling, lens, _shade(d, wall, coral, paper, tape))
    box("Worktop", (0, 0, -1), (112, 90, 2), surface, 0.2)
    light((-20, -25, 30), (0, 0, 7), 16500, 25)
    light((25, -13, 14), (0, 0, 7), 10000, 24)
    # A broad front light reaches the pencil crosses on the ceiling and side walls.
    light((0, -58, 6), (0, 0, 11), 26000, 30)
