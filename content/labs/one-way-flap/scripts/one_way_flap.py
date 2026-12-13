"""Build the paper flap and check its contact with the cardboard seat.

Purpose: Give the lab opening a dimensioned tabletop view of a top-hinged paper flap.
Scope: Read centimetres from the isolated lab's out/geometry.json and build a card frame with a square opening,
    flat paper, and a two-part tape hinge. Check seating and an illustrative lifted pose for both paper sizes.
Usage: Run make model one-way-flap or make render one-way-flap from the repository root.
Outputs: Populate the shared Blender scene with the standard flap lifted to show the aperture and hinge.
Failure: Raise an error on inconsistent dimensions, a blocked aperture or incorrect mesh contact.
Used by: The lab builder via tools/studio.py. Opening angle and airflow under breath require physical observation.
"""

from math import isclose, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _card(size, opening, thickness):
    """Make one solid mesh with four cut inner walls around the opening."""
    vertices = [
        (x * width / 2, y * width / 2, z)
        for z in (0, thickness)
        for width in (size, opening)
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    faces = []
    for side in range(4):
        next_side = (side + 1) % 4
        faces.extend(
            [
                (side, next_side, 8 + next_side, 8 + side),
                (4 + next_side, 4 + side, 12 + side, 12 + next_side),
                (next_side, side, 4 + side, 4 + next_side),
                (8 + side, 8 + next_side, 12 + next_side, 12 + side),
            ]
        )
    mesh = bpy.data.meshes.new("Cut edges of cereal box card")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    card = bpy.data.objects.new("Card with square aperture", mesh)
    bpy.context.collection.objects.link(card)
    card.data.materials.append(material("Kraft fibres", (0.46, 0.26, 0.10), (28, 28, 28), 0.008))
    return card


def _check(label, measured, expected):
    """Compare scene dimensions within Blender's single-precision tolerance."""
    if not isclose(measured, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {measured:.6f} cm, expected {expected:.6f} cm")


def _check_opening(card, size):
    """Measure all four cut walls by casting from inside the unobstructed aperture."""
    top = max(vertex.co.z for vertex in card.data.vertices)
    width = max(vertex.co.x for vertex in card.data.vertices) * 2
    for direction in (Vector((1, 0, 0)), Vector((-1, 0, 0)), Vector((0, 1, 0)), Vector((0, -1, 0))):
        hit, contact, _, _ = card.ray_cast(Vector((0, 0, top / 2)), direction)
        if not hit:
            raise ValueError("Missing card wall")
        _check("Opening wall", contact.dot(direction), size / 2)
    hit, _, _, _ = card.ray_cast(Vector((0, 0, top + 1)), Vector((0, 0, -1)))
    if hit:
        raise ValueError("Card mesh blocks the opening")
    return top, width


def _flap(d, size, angle, paper, tape):
    """Seat the paper on the card and fold the tape where the flap lifts."""
    top = d["card_thickness"]
    thickness = d["flap_thickness"]
    tape_depth = d["tape_depth"] / 2
    tape_thickness = d["tape_thickness"]
    tape_width = d["tape_width"] + size - d["flap_size"]
    hinge = Vector((0, size / 2, top))
    flap = box("Paper flap", (0, 0, top + thickness / 2), (size, size, thickness), paper, 0)
    fixed = box(
        "Masking tape on card",
        (0, hinge.y + tape_depth / 2, top + tape_thickness / 2),
        (tape_width, tape_depth, tape_thickness),
        tape,
        0,
    )
    moving = box(
        "Masking tape on paper",
        (0, hinge.y - tape_depth / 2, top + thickness + tape_thickness / 2),
        (tape_width, tape_depth, tape_thickness),
        tape,
        0,
    )
    # Rotate about the lower hinge edge so the moving paper can only lift away from its seat.
    rotation = Matrix.Translation(hinge) @ Matrix.Rotation(-angle, 4, "X") @ Matrix.Translation(-hinge)
    for part in (flap, moving):
        part.matrix_world = rotation @ part.matrix_world
    return flap, fixed, moving


def _check_fit(parts, size, top, card_width, opening, angle):
    """Check all four seat margins, fixed hinge placement, and lift of the free edge."""
    flap, fixed, _ = parts
    corners = [flap.matrix_world @ vertex.co for vertex in flap.data.vertices]
    xs, ys, zs = zip(*corners)
    bottom = [flap.matrix_world @ vertex.co for vertex in flap.data.vertices if vertex.co.z < 0]
    hinge = max(point.y for point in bottom)
    _check("Hinge position", hinge, size / 2)
    _check("Hinge attachment height", min(zs), top)
    _check("Lower edge lift", max(point.z for point in bottom) - top, size * sin(angle))
    if angle == 0:
        margins = (-min(xs) - opening / 2, max(xs) - opening / 2, -min(ys) - opening / 2, hinge - opening / 2)
        for margin in margins:
            _check("Overlap around aperture", margin, (size - opening) / 2)
        if min(margins) <= 0:
            raise ValueError("The paper fails to cover the hole")
    tape_corners = [fixed.matrix_world @ vertex.co for vertex in fixed.data.vertices]
    if (
        max(point.y for point in tape_corners) > card_width / 2
        or max(point.x for point in tape_corners) > card_width / 2
    ):
        raise ValueError("The hinge tape overhangs the cardboard")
    _check("Tape contact height", min(point.z for point in tape_corners), top)
    _check("Tape meets hinge", min(point.y for point in tape_corners), hinge)
    print(f"Flap {size:g} cm: seat overlap {(size - opening) / 2:g} cm, lower edge lift {size * sin(angle):.3f} cm")


def assemble() -> None:
    """Check the closed and raised states, then leave the main flap open for rendering."""
    d = dimensions()
    size = d["flap_size"]
    angle = radians(d["illustrated_angle"])
    card = _card(d["card_size"], d["hole_size"], d["card_thickness"])
    top, width = _check_opening(card, d["hole_size"])
    paper = material("Blue copy paper", (0.04, 0.40, 0.66), (37, 37, 37), 0.004)
    tape = material("Masking tape", (0.92, 0.70, 0.28), (17, 26, 30), 0.005)
    for flap_size, lift in ((size, 0), (8, 0), (8, angle), (size, angle)):
        parts = _flap(d, flap_size, lift, paper, tape)
        bpy.context.view_layer.update()
        _check_fit(parts, flap_size, top, width, d["hole_size"], lift)
        if (flap_size, lift) != (size, angle):
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)
    table = material("Pale blue tabletop", (0.35, 0.53, 0.57), (6, 6, 7), 0.009)
    box("Table", (0, 0, -0.5), (110, 110, 1), table, 0.1)
    target = (0, 0, 1)
    light((-12, 9, 20), target, 3900, 12)
    light((10, -14, 14), target, 1250, 14)
