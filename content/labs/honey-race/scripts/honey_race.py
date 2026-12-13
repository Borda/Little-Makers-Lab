"""Build the two-lane honey race and measure its start and support contacts.

Purpose: Give the illustration a smooth, short plate with both drops placed
    side by side across a single tilted test surface.
Scope: Read centimetres from the isolated lab workspace. Model the plate's
    lower edge on a level tray and its high end resting on a closed book.
Usage: Run make model honey-race or make render honey-race from the project root.
Outputs: Add the ceramic plate, book, tray and two illustrative drops to the shared studio.
Failure: Raise an error before publishing a model if the support, spacing or lane clearance fails.
Used by: Standalone builds and cover renders through the shared Blender studio.
"""

from math import asin, cos, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the plate and equal starting drops meet their support surfaces."""
    d = dimensions()
    length, width, thickness = d["plate_length"], d["plate_width"], d["plate_thickness"]
    height, overlap = d["support_height"], d["support_overlap"]
    spacing, inset, radius = d["lane_spacing"], d["start_inset"], d["drop_radius"]
    if not 0 < height < length - overlap or not radius < inset < length - radius:
        raise ValueError("The support and common start line must fit under the plate")
    angle = asin(height / (length - overlap))
    ceramic = material("Sage ceramic glaze", (0.32, 0.70, 0.62), (10, 10, 10), 0.002, 0.26)
    honey = material("Amber honey", (0.64, 0.23, 0.013), (4, 4, 4), 0.001, 0.16)
    cloth = material("Indigo book cloth", (0.047, 0.066, 0.23), (20, 20, 20), 0.021)
    paper = material("Edged cream paper", (0.86, 0.80, 0.68), (0.2, 0.2, 21), 0.026)
    tray_finish = material("Oat tray", (0.64, 0.49, 0.34), (11, 3, 11), 0.011)
    table_finish = material("Slate table", (0.16, 0.21, 0.25), (12, 12, 12), 0.015)

    # Offset a rigid plate from the lower contact line before adding the smooth deck.
    plate = box("Glazed plate", (0, 0, 0), (width, length, thickness), ceramic, 0)
    plate.rotation_euler.x = angle
    bpy.context.view_layer.update()
    rotation = plate.matrix_world.to_quaternion()
    low = Vector((0, -length * cos(angle) / 2, 0))
    plate.location = low + rotation @ Vector((0, length / 2, thickness / 2))

    # A shallow ceramic lip keeps the flat measuring surface recognisable as a plate.
    lip = material("Sage rim glaze", (0.25, 0.60, 0.54), (10, 10, 10), 0.002, 0.24)
    adhesive = material("Start mark tape", (0.9, 0.69, 0.25), (7, 7, 7), 0.004)
    for side in (-1, 1):
        rail = low + rotation @ Vector((side * (width / 2 - 0.23), length / 2, thickness + 0.10))
        flank = box("Side rim", rail, (0.46, length, 0.36), lip, 0.14)
        flank.rotation_euler.x = angle
    for end in (0.23, length - 0.23):
        rim_site = low + rotation @ Vector((0, end, thickness + 0.10))
        rim = box("End rim", rim_site, (width - 0.5, 0.46, 0.36), lip, 0.14)
        rim.rotation_euler.x = angle
    mark_site = low + rotation @ Vector((width / 2 - 0.24, length - inset, thickness + 0.30))
    mark = box("Adhesive start mark", mark_site, (0.82, 0.32, 0.045), adhesive, 0.02)
    mark.rotation_euler.x = angle

    # The book's inner edge supports the plate. The 2 cm beyond it clears the book.
    book_edge = low.y + (length - overlap) * cos(angle)
    book_depth = 8.0
    book_y = book_edge + book_depth / 2
    cover = box("Upper book cover", (0, book_y, height - 0.1), (18, book_depth, 0.2), cloth, 0)
    box("Lower book cover", (0, book_y, 0.1), (18, book_depth, 0.2), cloth, 0.07)
    box("Book pages", (0.2, book_y, height / 2), (17.1, book_depth - 0.3, height - 0.4), paper, 0.07)
    box("Book spine", (-8.75, book_y, height / 2), (0.5, book_depth, height), cloth, 0.13)
    tray = box("Spill tray", (0, 3, -0.3), (28, 36, 0.6), tray_finish, 0.16)
    box("Table", (0, 0, -1.15), (150, 135, 1.1), table_finish, 0.16)

    # Form each dome above the same marked start with its base on the ceramic.
    drops = []
    for side in (-1, 1):
        site = Vector((side * spacing / 2, length - inset, thickness))
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32)
        drop = bpy.context.object
        drop.name = "Half-teaspoon honey drop"
        for vertex in drop.data.vertices:
            vertex.co.x *= radius
            vertex.co.y *= radius
            vertex.co.z *= 0.5
            vertex.co.z = max(0, vertex.co.z)
        drop.location = low + rotation @ site
        drop.rotation_euler.x = angle
        drop.data.materials.append(honey)
        for face in drop.data.polygons:
            face.use_smooth = True
        drops.append(drop)

    bpy.context.view_layer.update()
    plate_inverse = plate.matrix_world.inverted()
    tray_top = max((tray.matrix_world @ vertex.co).z for vertex in tray.data.vertices)
    support_top = max((cover.matrix_world @ vertex.co).z for vertex in cover.data.vertices)
    lower_contact = plate.matrix_world @ Vector((0, -length / 2, -thickness / 2))
    upper_contact = plate.matrix_world @ Vector((0, length / 2 - overlap, -thickness / 2))
    if not isclose(lower_contact.z, tray_top, abs_tol=0.001) or not (
        isclose(upper_contact.z, support_top, abs_tol=0.001) and isclose(upper_contact.y, book_edge, abs_tol=0.001)
    ):
        raise ValueError("Plate underside must meet the tray and the upper book cover")
    centres = []
    for drop in drops:
        points = [plate_inverse @ drop.matrix_world @ v.co for v in drop.data.vertices]
        low_z = min(p.z for p in points)
        if not isclose(low_z, thickness / 2, abs_tol=0.001) or any(
            abs(p.x) >= width / 2 or abs(p.y) >= length / 2 for p in points
        ):
            raise ValueError("Each honey drop must fit entirely on the ceramic")
        centres.append(plate_inverse @ drop.location)
    left, right = centres
    if not (
        isclose(right.x - left.x, spacing, abs_tol=0.001)
        and isclose(left.y, right.y, abs_tol=0.001)
        and isclose(length / 2 - left.y, inset, abs_tol=0.001)
    ):
        raise ValueError("The drops must start the same distance from the high edge")
    print(
        f"Plate rests at {tray_top:g} and {support_top:g} cm; start {inset:g} cm below high edge, {spacing:g} cm lane spacing"
    )

    target = Vector((0, 0, 2))
    light((-30, -20, 40), target, 15000, 25)
    light((25, 16, 32), target, 10500, 21)
