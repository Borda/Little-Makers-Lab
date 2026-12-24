"""Fit the model balcony between the books for all three overhangs.

Purpose: Check the card grip, shared book edge, figure placement and reach for each test setting.
Scope: Dimensions are in centimetres. The card sits flat in the gap between the book covers.
    The saved scene shows the first setting at the moment the figure is placed on the balcony.
    The model only checks fit and lever arms. Card stiffness, book grip and vertical drop remain empirical.
Usage: Run make model cantilever-balcony or make render cantilever-balcony at the project root.
Outputs: Save a Blender scene with the stacked books, deck and figure and report grip and exposed lengths.
Failure: Raise ValueError before saving if the parts do not touch correctly or a load lies beyond the deck.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(part):
    """Measure assembled meshes in tabletop coordinates."""
    obj = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def _book(z, d, binding, paper):
    """Build the book around its inset page block and preserve the common front edge."""
    length, width, thickness = d["book_length"], d["book_width"], d["book_thickness"]
    cover = d["cover_thickness"]
    lower = box("Lower book cover", (-length / 2, 0, z + cover / 2), (length, width, cover), binding, 0.045)
    upper = box("Upper book cover", (-length / 2, 0, z + thickness - cover / 2), (length, width, cover), binding, 0.045)
    box(
        "Page block",
        (-length / 2, 0, z + thickness / 2),
        (length - 0.3, width - 0.24, thickness - 2 * cover),
        paper,
        0.035,
    )
    box("Rounded spine", (-length / 2, width / 2 - 0.1, z + thickness / 2), (length, 0.2, thickness), binding, 0.065)
    return lower, upper


def _oval(name, centre, scale, finish):
    """Shape a simple piece of the little clay figure."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=centre)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def assemble() -> None:
    """Check all three grip and figure positions before restoring the first trial."""
    d = dimensions()
    length, width, card = d["deck_length"], d["deck_width"], d["card_thickness"]
    book_length, book_width, book_height = d["book_length"], d["book_width"], d["book_thickness"]
    if not 0 < 2 * d["cover_thickness"] < book_height or not 1.4 < width < book_width:
        raise ValueError("The figure and deck must fit the book clamp")
    if len(d["overhangs"]) != 3 or sorted(set(d["overhangs"])) != d["overhangs"]:
        raise ValueError("Supply three increasing overhangs")
    teal = material("Teal book cloth", (0.023, 0.23, 0.29), (18, 18, 13), 0.006)
    blue = material("Indigo book cloth", (0.048, 0.085, 0.20), (18, 18, 13), 0.006)
    pages = material("Ivory page edges", (0.82, 0.76, 0.63), (2, 3, 37), 0.0045)
    kraft = material("Cereal box card", (0.68, 0.39, 0.15), (15, 15, 25), 0.009)
    clay = material("Mint modelling clay", (0.021, 0.48, 0.36), (9, 9, 9), 0.007)
    white = material("Light clay eyes", (0.85, 0.92, 0.82), (11, 11, 11), 0.003)
    ink = material("Dark clay eyes", (0.023, 0.064, 0.06), (11, 11, 11), 0.003)
    surface = material("Pale blue worktable", (0.32, 0.45, 0.55), (0.45, 14, 14), 0.004)
    _, bottom_cover = _book(0, d, teal, pages)
    top_cover, _ = _book(book_height + card, d, blue, pages)
    deck = box("Cardboard balcony", (0, 0, book_height + card / 2), (length, width, card), kraft, 0.009)

    # Pencil lines measured from the balcony end tell the child how far to slide the card.
    pencil = material("Pencil line", (0.05, 0.05, 0.06), (11, 11, 11), 0.003)
    marks = [
        box("Pencil mark", (length / 2 - over, 0, book_height + card), (0.12, width - 0.1, 0.004), pencil, 0)
        for over in d["overhangs"]
    ]

    figure_floor = book_height + card
    foot_length = d["figure_foot_length"]
    boots = [
        box("Flat clay foot", (0, y, figure_floor + 0.12), (foot_length, 0.46, 0.24), clay, 0.115)
        for y in (-0.29, 0.29)
    ]
    figure = [
        *boots,
        _oval("Clay body", (0, 0, figure_floor + 0.69), (0.43, 0.46, 0.59), clay),
        _oval("Clay head", (0, 0, figure_floor + d["figure_height"] - 0.45), (0.435, 0.46, 0.45), clay),
    ]
    for y in (-0.16, 0.16):
        figure.append(_oval("Eye", (0.38, y, figure_floor + 1.63), (0.075, 0.096, 0.105), white))
        figure.append(_oval("Pupil", (0.445, y, figure_floor + 1.64), (0.025, 0.039, 0.052), ink))

    # Check the free end of the card against the common edge and the same figure in every placement.
    for overhang in reversed(d["overhangs"]):
        slide = overhang - length / 2 - deck.location.x
        deck.location.x += slide
        for mark in marks:
            mark.location.x += slide
        shift = overhang - foot_length / 2 - boots[0].location.x
        for part in figure:
            part.location.x += shift
        bpy.context.view_layer.update()
        (deck_start, deck_end), _, (deck_lower, deck_upper) = _bounds(deck)
        (_, lower_edge), _, (_, lower_top) = _bounds(bottom_cover)
        (top_start, top_edge), _, (top_bottom, _) = _bounds(top_cover)
        grip = min(lower_edge, top_edge) - max(deck_start, top_start)
        if not (
            isclose(deck_end - lower_edge, overhang, abs_tol=0.00001)
            and isclose(lower_edge, top_edge, abs_tol=0.00001)
            and isclose(deck_lower, lower_top, abs_tol=0.00001)
            and isclose(deck_upper, top_bottom, abs_tol=0.00001)
            and grip > book_length / 2
        ):
            raise ValueError(f"Trial at {overhang:g} cm lacks aligned book edges or sufficient deck grip")
        for boot in boots:
            (_, foot_end), (left, right), (foot_bottom, _) = _bounds(boot)
            if not (
                isclose(foot_end, deck_end, abs_tol=0.00001)
                and isclose(foot_bottom, deck_upper, abs_tol=0.00001)
                and -width / 2 < left < right < width / 2
            ):
                raise ValueError(f"The figure's feet must rest flush with the tip at {overhang:g} cm")
        lever = boots[0].location.x - top_edge
        print(f"Overhang {overhang:g} cm; gripped {grip:g} cm; figure centre about {lever:g} cm from book edge.")
    if not isclose(_bounds(figure[3])[2][1] - figure_floor, d["figure_height"], abs_tol=0.00001):
        raise ValueError("The clay figure does not match the specified height")

    box("Indoor worktable", (0, 0, -1), (100, 100, 2), surface, 0)
    light((-12, -16, 22), (-3, 0, 3), 6500, 16)
    light((10, 4, 16), (-3, 0, 3), 2200, 12)
