"""Model the open paper bag and the four cards before the first draw.

Purpose: Let the family see the two pairs of marks and the size of the cards beside the open bag.
Scope: Centimetres from out/geometry.json set the dimensions. A pleated shell represents the inner
    surface of the bag. Flat ink marks distinguish the cards without changing their thickness.
Usage: Run make model colour-draw or make render colour-draw from the project root.
Outputs: Add the paper bag, four marked squares, table and lighting to the studio scene. Report
    the clear opening and stack heights for the main rounds and the three-card challenge.
Failure: Raise ValueError if the cards differ in size or cannot fit flat through the opening.
Used by: The shared Blender studio when building the colour draw lab and chapter illustrations.
"""

from math import hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bag(d):
    """Fold both ends inward, leaving a flat base and a clear rectangular passage."""
    x, y = d["bag_width"] / 2, d["bag_depth"] / 2
    height, fold = d["bag_height"], d["pleat"]
    if not 0 < fold < x or min(y, height) <= 0:
        raise ValueError("The pleats must leave an open bag")
    vertices = []
    for z, inset in [(0, 0), (height, fold)]:
        for u, v in [(-x, -y), (x, -y), (x - inset, 0), (x, y), (-x, y), (-x + inset, 0)]:
            vertices.append((u, v, z))
    faces = [(5, 4, 3, 2, 1, 0)]
    for i in range(6):
        j = (i + 1) % 6
        # The diagonals at the base of each gusset run from a lower corner to the pleat.
        if i in (1, 4):
            faces.extend([(i, j, j + 6), (i, j + 6, i + 6)])
        elif i in (2, 5):
            faces.extend([(i, j, i + 6), (j, j + 6, i + 6)])
        else:
            faces.append((i, j, j + 6, i + 6))
    mesh = bpy.data.meshes.new("Folded kraft paper")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bag = bpy.data.objects.new("Open bag", mesh)
    bpy.context.collection.objects.link(bag)
    bag.location.x = -x - 1
    mesh.materials.append(material("Kraft", (0.62, 0.32, 0.11), (8, 8, 14), 0.018))
    wall = bag.modifiers.new("Paper outside the opening", "SOLIDIFY")
    wall.thickness = 0.025
    wall.offset = 1
    bag.location.z = wall.thickness
    return bag


def _check_fit(d, bag, cards):
    """Measure the inner rim and check that even a rotated stack fits into the bag."""
    graph = bpy.context.evaluated_depsgraph_get()
    rim = [v.co for v in bag.data.vertices if v.co.z > 0]
    width = 2 * min(abs(v.x) for v in rim)
    depth = max(v.y for v in rim) - min(v.y for v in rim)
    height = min(v.z for v in rim)
    for card in cards:
        part = card.evaluated_get(graph)
        corners = [part.matrix_world @ Vector(v) for v in part.bound_box]
        a, b, t = [max(axis) - min(axis) for axis in zip(*corners)]
        expected = (d["card_side"], d["card_side"], d["card_thickness"])
        if any(not isclose(actual, target, abs_tol=1e-5) for actual, target in zip((a, b, t), expected)):
            raise ValueError("All four squares must match the cutting dimensions")
        if not isclose(min(v.z for v in corners), 0, abs_tol=1e-5):
            raise ValueError("Each card must rest on the table")
        if hypot(a, b) >= min(width, depth):
            raise ValueError("The opening must clear a card's diagonal")
    for count in (4, 3):
        stack = sum(card.dimensions.z for card in cards[:count])
        if stack >= height:
            raise ValueError("The cards must fit below the rim")
        print(f"{count} cards: stack {stack:.2f} cm, opening {width:g} × {depth:g} cm, diagonal {hypot(a, b):.2f} cm")


def assemble() -> None:
    """Lay out two blue circles and two red triangles beside the open bag."""
    d = dimensions()
    bag = _bag(d)
    paper = material("White card", (0.95, 0.95, 0.91), (15, 15, 15), 0.008)
    blue = material("Blue ink", (0.005, 0.11, 0.68), (7, 7, 7), 0.002)
    red = material("Red ink", (0.82, 0.019, 0.013), (7, 7, 7), 0.002)
    size, thickness = d["card_side"], d["card_thickness"]
    cards = []
    for row in (1, -1):
        for column in (0, 1):
            x = 1 + size / 2 + column * (size + 1)
            y = row * (size + 1) / 2
            cards.append(box("Card", (x, y, thickness / 2), (size, size, thickness), paper, 0.01))
            circle = (row == 1) == (column == 0)
            bpy.ops.mesh.primitive_circle_add(
                vertices=64 if circle else 3,
                radius=size * (0.31 if circle else 0.41),
                fill_type="NGON",
                location=(x, y if circle else y - 0.5, thickness + 0.001),
            )
            mark = bpy.context.object
            mark.name = "Blue circle" if circle else "Red triangle"
            mark.data.materials.append(blue if circle else red)
    _check_fit(d, bag, cards)
    surface = material("Teal tabletop", (0.035, 0.24, 0.25), (1, 16, 16), 0.012)
    box("Table", (0, 0, -1), (160, 160, 2), surface, 0.1)
    light((-20, -14, 36), (0, 0, 4), 12500, 21)
    light((24, 6, 32), (0, 0, 4), 6600, 27)
