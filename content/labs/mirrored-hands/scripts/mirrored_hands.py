"""Build the fingertip matching scene and check its measurement clearances.

Purpose: Show a supported and a freely hovering fingertip at one height beside an upright scale.
Scope: Illustrate one seated setup with household books. The hands
    are posed meshes and the support heights are examples. Centimetres come from out/geometry.json.
Usage: Run make model mirrored-hands or make lab mirrored-hands from the repository root.
Outputs: Populate the shared Blender studio with both hands, a stack of books and a ruler in clay.
    Measure contact, the air gaps beside the ruler and the available measuring range before saving.
Failure: Raise an error if a fingertip misses its support or the scale cannot show a trial.
Used by: Standalone prints and chapter artwork through the shared studio.
"""

from math import isclose, radians

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _oval(name, center, radii, surface):
    """Create one smooth volume for skin, fabric or modelling clay."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = radii
    obj.data.materials.append(surface)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    return obj


def _hand(side, tip, height, slope, skin, fabric, nail):
    """Pose a hand pointing down at the given slope and join its overlapping skin volumes."""
    palm_x = tip + 4.7
    parts = [
        _oval("Index pad", (side * tip, 0, height + 0.63), (0.78, 0.67, 0.63), skin),
        _oval("Index finger", (side * (tip + 1.65), 0.03, height + 0.78), (1.95, 0.71, 0.7), skin),
        _oval("Palm", (side * palm_x, 1.65, height + 1.25), (2.76, 2.15, 1.13), skin),
        _oval("Thumb", (side * (tip + 4.2), -0.75, height + 0.9), (1.55, 0.62, 0.66), skin),
        _oval("Wrist", (side * (palm_x + 2.6), 1.85, height + 1.5), (2.28, 1.64, 1.16), skin),
    ]
    for digit, y, x, length in [
        ("Middle", 1.43, 3.75, 1.4),
        ("Ring", 2.61, 4.0, 1.3),
        ("Little", 3.6, 4.35, 1.2),
    ]:
        parts.append(_oval(digit, (side * (tip + x), y, height + 1), (length, 0.66, 0.76), skin))

    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    hand = parts[0]
    bpy.context.view_layer.objects.active = hand
    # Apply the scale of the joined object so the voxel size is in centimetres.
    bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    hand.name = "Pointing hand"
    remesh = hand.modifiers.new("Join skin volumes", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.075
    remesh.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=remesh.name)
    bpy.ops.object.shade_smooth()
    # Extend the forearm past the crop, with the cuff as the visible edge.
    sleeve = _oval("Knit sleeve", (side * (palm_x + 13.2), 2.5, height + 1.95), (12, 2.22, 1.72), fabric)
    cuff = box("Knit cuff", (side * (palm_x + 4.05), 1.95, height + 1.7), (1.65, 3.78, 2.83), fabric, 0.7)
    fingernail = _oval("Index nail", (side * (tip + 0.32), 0, height + 1.22), (0.64, 0.48, 0.15), nail)
    # Raise the wrist about the fingertip, then set the lowest point of the pad at the wanted height.
    pivot = Vector((side * tip, 0, height + 0.63))
    turn = Matrix.Translation(pivot) @ Matrix.Rotation(radians(-side * slope), 4, "Y") @ Matrix.Translation(-pivot)
    group = (hand, sleeve, cuff, fingernail)
    bpy.context.view_layer.update()
    for obj in group:
        obj.matrix_world = turn @ obj.matrix_world
    bpy.context.view_layer.update()
    pad = min(_points(hand), key=lambda v: v.z)
    for obj in group:
        obj.location += Vector((side * tip - pad.x, 0, height - pad.z))
    return group


def _book(d, z, cloth, pages):
    """Make a low hardback with recessed page edges and two flat covers."""
    width, depth = d["book_width"], d["book_depth"]
    x = -d["book_inner_edge"] - width / 2
    height = d["book_height"]
    cover = box("Upper book cover", (x, 0.6, z + height - 0.11), (width, depth, 0.22), cloth, 0.08)
    bottom = box("Lower book cover", (x, 0.6, z + 0.11), (width, depth, 0.22), cloth, 0.08)
    spine = box("Book spine", (x - width / 2 + 0.22, 0.6, z + height / 2), (0.44, depth, height), cloth, 0.16)
    block = box("Book pages", (x + 0.04, 0.6, z + height / 2), (width - 0.56, depth - 0.44, height - 0.44), pages, 0.07)
    return cover, (cover, bottom, spine, block)


def _points(obj):
    """Get finished mesh coordinates for dimensions and fit checks."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [evaluated.matrix_world @ vertex.co for vertex in evaluated.data.vertices]


def _check_fit(d, cover, ruler, stand, reference, matching, target, difference):
    """Verify support contact and readable scale with clearance on both sides."""
    scale, clay, book = map(_points, (ruler, stand, cover))
    left, right = map(_points, (reference, matching))
    left_pad = min((v for v in left if v.x > -d["tip_center"] - 0.65), key=lambda v: v.z)
    right_pad = min((v for v in right if v.x < d["tip_center"] + 0.65), key=lambda v: v.z)
    book_top = max(v.z for v in book)
    if not isclose(book_top, target, abs_tol=0.005):
        raise ValueError(f"Book height {book_top:.3f} cm differs from target {target:.3f} cm")
    # Smooth triangulated fingertips approximate the continuous pad to within a voxel.
    if not isclose(left_pad.z, book_top, abs_tol=0.09) or left_pad.x > max(v.x for v in book):
        raise ValueError("Reference fingertip must rest over the upper cover")
    if min(v.z for v in left) < book_top - 0.09:
        raise ValueError("The reference hand penetrates the book")
    measured = left_pad.z - right_pad.z
    if not isclose(measured, difference, abs_tol=0.09):
        raise ValueError(f"Fingertip difference {measured:.3f} cm differs from scene value {difference:.3f} cm")
    gap = min(min(v.x for v in scale) - max(v.x for v in left), min(v.x for v in right) - max(v.x for v in scale))
    if gap < 0.5 or not max(v.z for v in clay) < min(left_pad.z, right_pad.z) <= max(left_pad.z, right_pad.z) < max(
        v.z for v in scale
    ):
        raise ValueError("Both fingers need clear space by the readable ruler")
    if min(v.z for v in scale) >= max(v.z for v in clay) or max(v.x for v in clay) >= d["book_inner_edge"]:
        raise ValueError("The ruler must enter the stand with the books clear of the clay")
    print(
        f"Hand match verified: support {book_top:.2f} cm, height difference {measured:.2f} cm, clearance {gap:.2f} cm"
    )


def assemble() -> None:
    """Check all three stack heights and keep the two-book setup in the opening."""
    d = dimensions()
    book_height = d["book_height"]
    first, middle, last = d["book_counts"]
    colors = [(0.06, 0.26, 0.28), (0.64, 0.18, 0.105), (0.16, 0.25, 0.53)]
    covers = [material(f"Bookcloth {i}", color, (31, 31, 31), 0.017) for i, color in enumerate(colors, 1)]
    pages = material("Paper pages", (0.89, 0.83, 0.75), (0.8, 0.8, 47), 0.017)
    books = [_book(d, i * book_height, cloth, pages) for i, cloth in enumerate(covers)]
    skin = material("Warm skin", (0.73, 0.38, 0.22), (11, 11, 11), 0.004, 0.60)
    nail = material("Index nails", (0.78, 0.44, 0.35), (9, 9, 9), 0.007, 0.44)
    sleeve = material("Blue cotton knit", (0.049, 0.19, 0.36), (10, 25, 20), 0.038)
    ruler_color = material("Blue acrylic", (0.11, 0.42, 0.78), (12, 12, 12), 0.005, 0.37)
    ink = material("Scale markings", (0.04, 0.029, 0.021), (1, 1, 1), 0, 0.73)
    clay_color = material("Rose modelling clay", (0.53, 0.13, 0.19), (9, 13, 15), 0.035)
    clay_width, clay_depth, clay_height = d["clay_base"]
    stand = box("Clay stand", (0, 0, clay_height / 2), (clay_width, clay_depth, clay_height), clay_color, 0.25)
    ruler_height, ruler_width, thickness = d["ruler_height"], d["ruler_width"], d["ruler_thickness"]
    ruler = box(
        "Upright centimetre ruler", (0, 0, ruler_height / 2), (ruler_width, thickness, ruler_height), ruler_color, 0.07
    )
    for mark in range(1, int(ruler_height * 2)):
        width = 0.95 if mark % 2 == 0 else 0.45
        box("Graduation", (-ruler_width / 2 + 0.17 + width / 2, -thickness / 2, mark / 2), (width, 0.024, 0.04), ink, 0)

    tip = d["tip_center"]
    setup_height = middle * book_height
    difference = d["example_difference"]
    slope = d["hand_slope"]
    supported = _hand(-1, tip, setup_height, slope, skin, sleeve, nail)
    free = _hand(1, tip, setup_height, slope, skin, sleeve, nail)
    for count in (first, last, middle):
        target = count * book_height
        # The same two meshes also check an exact match and an offset at each height.
        for obj in supported:
            obj.location.z += target - setup_height
        for offset in (0, difference):
            for obj in free:
                obj.location.z += target - setup_height - offset
            bpy.context.view_layer.update()
            _check_fit(d, books[count - 1][0], ruler, stand, supported[0], free[0], target, offset)
            for obj in free:
                obj.location.z -= target - setup_height - offset
        for obj in supported:
            obj.location.z -= target - setup_height
    for obj in books[last - 1][1]:
        bpy.data.objects.remove(obj, do_unlink=True)

    tabletop = material("Pale limestone", (0.66, 0.64, 0.53), (2, 2, 2), 0.022)
    box("Table", (0, 0, -1), (125, 125, 2), tabletop, 0.2)
    light((-20, -23, 36), (0, 0, 4), 17000, 25)
    light((22, 12, 25), (0, 0, 6), 7000, 20)
