"""Build the sliding card and check three rows against the reader mesh.

Purpose: Give the lab opening a dimensioned view of the folded reader and perforated card.
Scope: Read centimetres from the isolated lab's out/geometry.json. Construct the apertures, card and folded end rails,
    then trace each window to confirm which holes overlap in the three marked positions.
Usage: Run make model punched-card or make render punched-card from the repository root.
Outputs: Populate the shared Blender scene and log the unobstructed columns for every row, then show row two.
Failure: Raise an error on inconsistent dimensions, a blocked window or an unexpected alignment.
Used by: Standalone lab proof and chapter cover preparation in the shared build workflow.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _openings(card: bpy.types.Object, centres: list[tuple[float, float]], side: float) -> None:
    """Cut square windows through the full thickness using Blender's mesh Boolean."""
    bpy.context.view_layer.objects.active = card
    for x, y in centres:
        cutter = box("Aperture cutter", (x, y, card.location.z), (side, side, 1), card.data.materials[0], 0)
        bpy.context.view_layer.objects.active = card
        opening = card.modifiers.new("Square opening", "BOOLEAN")
        opening.operation = "DIFFERENCE"
        opening.object = cutter
        bpy.ops.object.modifier_apply(modifier=opening.name)
        bpy.data.objects.remove(cutter, do_unlink=True)


def _clear(part: bpy.types.Object, x: float, y: float) -> bool:
    """Cast through the centre of one proposed window in the finished mesh."""
    origin = part.matrix_world.inverted() @ Vector((x, y, 1))
    hit, _, _, _ = part.ray_cast(origin, Vector((0, 0, -1)))
    return not hit


def assemble() -> None:
    """Assemble the guide with positive sliding clearance and confirm the encoded readings."""
    d = dimensions()
    width, length, thickness = d["card"]
    flat_width, reader_depth, reader_thickness = d["reader"]
    face_width, guide_height = d["reader_face"], d["guide_height"]
    return_width = (flat_width - face_width) / 2 - guide_height
    if not (0 < face_width - width < d["hole_side"] and thickness < guide_height and 0 < return_width):
        raise ValueError("Folded guides must clear the card and still hold its edges")
    if face_width / 2 - return_width < d["pitch"] + d["hole_side"] / 2:
        raise ValueError("Folded ends must not cover the outer holes")
    z = guide_height + reader_thickness / 2
    card_stock = material("Terracotta cereal box", (0.63, 0.27, 0.07), (28, 28, 28), 0.008)
    reader_stock = material("Dark teal cereal box", (0.016, 0.20, 0.24), (28, 28, 28), 0.008)
    card_z = guide_height / 2
    card = box("Sliding punched card", (0, 0, card_z), (width, length, thickness), card_stock, 0)
    reader = box("Three-window reader", (0, 0, z), (face_width, reader_depth, reader_thickness), reader_stock, 0)
    pitch = d["pitch"]
    columns = [-pitch, 0.0, pitch]
    rows = [pitch, 0.0, -pitch]
    pattern = d["pattern"]
    _openings(reader, [(x, 0) for x in columns], d["hole_side"])
    _openings(card, [(x, y) for y, row in zip(rows, pattern) for x, bit in zip(columns, row) if bit], d["hole_side"])

    # Each U-fold holds only the strip's outside edges and leaves all three windows free.
    for sign in (-1, 1):
        outside = sign * (face_width + reader_thickness) / 2
        inner = sign * (face_width - return_width) / 2
        box("Reader edge fold", (outside, 0, z / 2), (reader_thickness, reader_depth, z), reader_stock, 0.01)
        box(
            "Folded guide lip",
            (inner, 0, -reader_thickness / 2),
            (return_width, reader_depth, reader_thickness),
            reader_stock,
            0.01,
        )

    for x in columns:
        if not _clear(reader, x, 0) or _clear(reader, x + d["hole_side"] * 0.6, 0):
            raise ValueError("Reader window missing or too wide")
    for slot, (y, expected) in enumerate(zip(rows, pattern), start=1):
        card.location.y = -y
        bpy.context.view_layer.update()
        actual = [int(_clear(card, x, 0)) for x in columns]
        if actual != expected or not isclose(card.location.y, -y, abs_tol=0.0001):
            raise ValueError(f"Row {slot} reads {actual}, expected {expected}")
        print(f"Row {slot}: {''.join(map(str, actual))} at {card.location.y:g} cm offset")
    card.location.y = 0

    # Pencil lines mark the cells on the side that faces the child.
    pencil = material("Pencil line", (0.10, 0.05, 0.03), (28, 28, 28), 0)
    grid = 1.5 * pitch
    for offset in (-grid, -pitch / 2, pitch / 2, grid):
        box("Row line", (0, offset, card_z + thickness / 2), (width, 0.05, 0.01), pencil, 0)
    for offset in (-pitch / 2, pitch / 2):
        box("Card cell line", (offset, 0, card_z + thickness / 2), (0.05, 2 * grid, 0.01), pencil, 0)
        box("Reader cell line", (offset, 0, z + reader_thickness / 2), (0.05, reader_depth, 0.01), pencil, 0)

    surface = material("Pale limestone", (0.82, 0.78, 0.60), (8, 8, 8), 0.009)
    box("Table", (0, 0, -1.05), (90, 90, 2), surface, 0.05)
    light((-12, -9, 28), (0, 0, 0), 12000, 20)
    light((10, 12, 19), (0, 0, 0), 5000, 14)
    print(f"Guide clearance: {face_width - width:.2f} cm across, {guide_height - thickness:.2f} cm through")
