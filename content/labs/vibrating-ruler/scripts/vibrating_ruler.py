"""Place a graduated ruler across a tabletop and measure how far the free end extends.

Purpose: Check the scale marks used by the child and show the middle setting on the card.
Scope: Read centimetres from out/geometry.json. The ruler has a small margin past zero, so a mark at
    the table edge defines the setting but does not measure the full overhang. The ruler is at rest.
Usage: Run make model vibrating-ruler or make render vibrating-ruler from the repository root.
Outputs: Add the table, ruler with scale, backdrop and lighting to the current Blender scene.
Failure: Raise ValueError before saving if a mark misses the edge or the supported part does not fit.
Used by: The shared Blender studio for the vibrating ruler lab and chapter opening.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ruler(d):
    """Print a millimetre scale and numbers on the upper face of the ruler."""
    scale, width, thickness = d["scale_length"], d["width"], d["thickness"]
    plastic = material("Marigold plastic", (1, 0.51, 0.012), (14, 14, 14), 0.003, 0.33)
    ruler = box("Ruler", (0, 0, thickness / 2), (scale + 2 * d["margin"], width, thickness), plastic, 0.06)
    ink = material("Dark blue ink", (0.008, 0.018, 0.055), (14, 14, 14), 0)
    y = width / 2 - 0.08
    z = thickness / 2 + 0.002
    # A single mesh keeps the ticks attached to the ruler as it slides between trials.
    vertices = []
    for mm in range(scale * 10 + 1):
        x = mm / 10 - scale / 2
        length = 0.68 if mm % 10 == 0 else 0.49 if mm % 5 == 0 else 0.27
        vertices.extend(
            [(x + dx, y + dy, z) for dx, dy in [(-0.016, 0), (-0.016, -length), (0.016, -length), (0.016, 0)]]
        )
    mesh = bpy.data.meshes.new("Graduations")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 2, i + 3) for i in range(0, len(vertices), 4)])
    mesh.update()
    ticks = bpy.data.objects.new("Millimetre scale", mesh)
    bpy.context.collection.objects.link(ticks)
    mesh.materials.append(ink)
    ticks.parent = ruler
    for cm in range(scale + 1):
        label = bpy.data.curves.new(f"{cm} cm", "FONT")
        label.body = str(cm)
        label.align_x = "CENTER"
        label.size = 0.70
        label.materials.append(ink)
        number = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(number)
        number.parent = ruler
        number.location = (cm - scale / 2, y - 1.41, z)
    return ruler, ticks


def _check_fit(d, table, ruler, ticks, mark):
    """Measure the printed mark, free end and support in the assembled scene."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Get the finished world-space limits, including rounded edges."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    (edge, far), (front, back), (_, surface) = bounds(table)
    (tip, end), (near, rear), (base, top) = bounds(ruler)
    if not tip < edge < end <= far or near < front or rear > back:
        raise ValueError("Only the end by zero may project off the table")
    check("Ruler contact", base, surface)
    check("Ruler thickness", top - base, d["thickness"])
    check("Ruler width", rear - near, d["width"])
    check("Overhang", edge - tip, mark + d["margin"])
    check("Support", end - edge, d["scale_length"] - mark + d["margin"])
    scale = ticks.evaluated_get(graph)
    centre = scale.matrix_world @ scale.data.polygons[mark * 10].center
    check("Mark at edge", centre.x, edge)
    print(f"Ruler fit verified: {mark} cm mark, {edge - tip:g} cm free, {end - edge:g} cm supported")


def assemble() -> None:
    """Test all four positions and keep the middle trial for both opening views."""
    d = dimensions()
    length, width, depth = d["table_length"], d["table_width"], d["table_thickness"]
    teal = material("Teal stained birch", (0.014, 0.24, 0.28), (0.22, 7, 11), 0.018)
    table = box("Tabletop", (length / 2, 0, -depth / 2), (length, width, depth), teal, 0)
    ruler, ticks = _ruler(d)
    long, middle, short = d["marks"]
    if not 0 < short < d["extra_mark"] < middle < long < d["scale_length"]:
        raise ValueError("Choose descending marks and an extra mark between the two shortest settings")
    for mark in (long, short, d["extra_mark"], middle):
        ruler.location.x = d["scale_length"] / 2 - mark
        _check_fit(d, table, ruler, ticks, mark)

    background = material("Pale blue floor", (0.49, 0.65, 0.79), (2, 2, 2), 0.01)
    box("Floor", (0, 0, -71), (360, 360, 2), background, 0)
    for position, power, span in [((-16, -12, 31), 12800, 20), ((22, 18, 30), 9300, 24)]:
        light(position, (4, 0, 0), power, span)
