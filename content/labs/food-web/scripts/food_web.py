"""Arrange four drawn paper cards and directed lengths of yarn on a tabletop.

Purpose: Model how the food web fits on a kitchen table and show which end of each string takes an arrowhead.
Scope: Read the fixed demonstration layout in centimetres through the shared studio. Four cards use sketches
    rather than figures of live animals. The graph checks count paths through the displayed set of links.
Usage: Run make model food-web or make lab food-web from the repository root.
Outputs: Add the model, card marks, strings, arrowheads and table to the shared studio. Log lengths and path counts.
Failure: Raise ValueError on a misplaced connection, insufficient yarn or inconsistent directed paths.
Used by: Standalone model validation and the shared render process for lab and chapter art.
"""

from itertools import pairwise
from math import pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ink(name, origin, outline, surface):
    """Lay a flat painted silhouette or paper arrow at a measured height."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([origin + Vector((x, y, 0)) for x, y in outline], [], [tuple(range(len(outline)))])
    mesh.update()
    mesh.materials.append(surface)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _strand(name, points, radius, surface):
    """Make a continuous strand or pen stroke along the supplied positions."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(surface)


def _illustration(name, p, colours):
    """Draw the same four organisms as the vector opening using simple ink shapes."""
    green, brown, cream, dark = colours

    def shape(label, points, surface):
        """Paint one unmoving outline on its card."""
        return _ink(label, p, points, surface)

    def line(label, points, size, surface):
        """Draw a rounded stroke on the card's face."""
        _strand(label, [p + Vector((x, y, 0.008)) for x, y in points], size, surface)

    def circle(label, x, y, a, b, surface, level):
        """Print an oval mark without a visible edge."""
        origin = p + Vector((x, y, level * 0.003))
        ring = [(a * sin(i * pi / 16), b * sin(i * pi / 16 + pi / 2)) for i in range(32)]
        _ink(label, origin, ring, surface)

    if name == "grass":
        for tuft in (
            [(-1.6, 1.1), (-0.8, 0.74), (-0.27, -0.95), (-0.62, -1.11), (-0.99, 0.05)],
            [(-0.15, 1.65), (0.25, 0.77), (0.21, -1.11), (-0.18, -1.1), (-0.35, 0.62)],
            [(1.48, 1.16), (0.91, 0.83), (0.33, -0.94), (0.61, -1.08), (1.03, 0.17)],
            [(-1.57, 0.28), (-1.09, 0.07), (-0.68, -1.06), (-1.02, -1.08)],
            [(1.53, 0.25), (1.03, 0.11), (0.59, -1.05), (0.94, -1.08)],
        ):
            shape("Grass blade", tuft, green)
        line("Soil line", [(-1.5, -1.13), (-0.3, -1.05), (0.55, -1.07), (1.5, -1.15)], 0.049, brown)
    elif name == "grasshopper":
        shape("Wing", [(-1.57, -0.19), (-0.74, 0.39), (0.53, 0.3), (0.77, -0.15), (-0.72, -0.32)], green)
        circle("Grasshopper head", 0.8, 0.12, 0.42, 0.36, green, 1)
        circle("Grasshopper eye", 0.91, 0.19, 0.1, 0.11, dark, 2)
        line("Hind leg", [(0.04, -0.05), (-1.17, 0.48), (-0.59, -0.61), (-1.4, -0.88)], 0.058, dark)
        line("Front leg", [(0.58, -0.13), (0.65, -0.53), (0.48, -0.84)], 0.049, dark)
        line("Antenna", [(1.02, 0.42), (1.24, 0.72), (1.43, 0.87)], 0.045, dark)
        line("Antenna", [(1.17, 0.35), (1.48, 0.58)], 0.042, dark)
    elif name == "mouse":
        circle("Mouse body", -0.33, -0.02, 1.03, 0.71, brown, 0)
        shape("Nose outline", [(0.15, 0.58), (0.86, 0.39), (1.52, -0.22), (0.79, -0.52), (0.12, -0.56)], brown)
        circle("Mouse ear", 0.43, 0.6, 0.35, 0.42, brown, 1)
        circle("Mouse ear interior", 0.48, 0.61, 0.21, 0.24, cream, 2)
        circle("Mouse eye", 0.97, 0.06, 0.1, 0.12, dark, 3)
        circle("Mouse nose", 1.5, -0.22, 0.1, 0.11, dark, 2)
        line("Mouse tail", [(-1.25, -0.28), (-1.67, -0.51), (-1.67, -0.84), (-1.22, -1.03)], 0.055, brown)
    else:
        circle("Owl body", 0, -0.25, 1.1, 1.21, brown, 0)
        shape(
            "Owl tufts", [(-1.13, 1.51), (-0.56, 1.23), (0.55, 1.23), (1.13, 1.51), (0.89, 0.53), (-0.89, 0.53)], brown
        )
        for side in (-1, 1):
            circle("Facial disc", side * 0.43, 0.66, 0.51, 0.54, cream, 1)
            circle("Owl eye", side * 0.43, 0.65, 0.16, 0.18, dark, 2)
        _ink("Beak", p + Vector((0, 0, 0.011)), [(-0.17, 0.51), (0.17, 0.51), (0, 0.16)], dark)
        for x, y in ((-0.44, -0.39), (0.43, -0.39), (0, -0.74)):
            line("Breast fleck", [(x - 0.13, y), (x, y - 0.14), (x + 0.13, y)], 0.04, cream)


def _path_count(links, start, end):
    """Count complete routes for the model's acyclic feeding links."""
    if start == end:
        return 1
    return sum(_path_count(links, eater, end) for food, eater in links if food == start)


def assemble() -> None:
    """Check all four card positions, five strand lengths and the removal comparisons."""
    d = dimensions()
    size = d["card"]
    paper = material("Cream note card", (0.86, 0.75, 0.5), (11, 11, 11), 0.013)
    green = material("Green ink", (0.16, 0.38, 0.065), (9, 9, 9), 0.006)
    brown = material("Brown ink", (0.32, 0.155, 0.078), (9, 9, 9), 0.004)
    cream = material("Pale ink", (0.84, 0.71, 0.48), (9, 9, 9), 0.003)
    dark = material("Dark ink", (0.23, 0.16, 0.055), (9, 9, 9), 0.004)
    yarn = material("Red cotton yarn", (0.5, 0.045, 0.02), (16, 16, 16), 0.027)
    tips = material("Yellow paper arrows", (0.94, 0.53, 0.08), (8, 8, 8), 0.012)

    cards: dict[str, bpy.types.Object] = {}
    z = size[2]
    for name, (x, y) in d["positions"].items():
        card = box(f"{name.title()} card", (x, y, z / 2), size, paper, 0.012)
        for other in cards.values():
            if abs(card.location.x - other.location.x) < size[0] and abs(card.location.y - other.location.y) < size[1]:
                raise ValueError(f"{card.name} overlaps {other.name}")
        cards[name] = card
        _illustration(name, Vector((x, y, z + 0.006)), (green, brown, cream, dark))

    rank = {name: position for position, name in enumerate(cards)}
    links = d["links"]
    lengths = []
    for food, eater in links:
        if rank[food] >= rank[eater]:
            raise ValueError("Feeding direction must follow grass, grasshopper, mouse, owl")
        a, b = (cards[k].location.copy() for k in (food, eater))
        direction = (b - a).normalized()
        cross = Vector((-direction.y, direction.x, 0))
        inset = (
            min(
                size[0] / (2 * abs(direction.x)) if direction.x else 99,
                size[1] / (2 * abs(direction.y)) if direction.y else 99,
            )
            - 0.8
        )
        if inset <= 0 or (b - a).length <= 2 * inset:
            raise ValueError("String must have space to span between cards")
        a += direction * inset
        b -= direction * inset
        for position, key in ((a, food), (b, eater)):
            delta = position - cards[key].location
            if abs(delta.x) >= size[0] / 2 or abs(delta.y) >= size[1] / 2:
                raise ValueError("A string endpoint missed its card")
        path = [a.lerp(b, i / 32) + 0.22 * sin(pi * i / 32) * cross + Vector((0, 0, z / 2 + 0.105)) for i in range(33)]
        lengths.append(sum((p - q).length for p, q in pairwise(path)))
        _strand(f"{food} to {eater}", path, 0.084, yarn)
        # A visible triangular tip sits above the string and points at the eater.
        base = -d["arrow_side"] * 0.866 * direction
        wide = d["arrow_side"] / 2 * cross
        tip = path[-1] + Vector((0, 0, 0.09))
        _ink("Paper arrow", tip, [(0, 0), (base.x + wide.x, base.y + wide.y), (base.x - wide.x, base.y - wide.y)], tips)
    if max(lengths) > d["string_length"] or min(lengths) < d["string_length"] - 0.6:
        raise ValueError("The gaps between the cards do not suit the length of the strings")
    cases = (
        links,
        [edge for edge in links if "mouse" not in edge],
        [edge for edge in links if "grass" not in edge],
        *([edge for edge in links if edge != removed] for removed in links),
    )
    paths = [_path_count(case, "grass", "owl") for case in cases]
    if paths != [3, 1, 0, 1, 2, 2, 2, 1]:
        raise ValueError(f"Unexpected path counts for the illustrated comparisons: {paths}")
    print(
        f"Four {size[0]:g} x {size[1]:g} cm cards, strings {min(lengths):.2f} to {max(lengths):.2f} cm, route counts {paths}."
    )

    table = material("Pale blue worktable", (0.24, 0.48, 0.55), (7, 7, 7), 0.013)
    box("Table", (0, 0, -0.65), (150, 150, 1.3), table, 0)
    light((-12, -7, 17), (0, 0, 0), 3500, 15)
    light((10, 12, 15), (0, 0, 0), 1700, 16)
