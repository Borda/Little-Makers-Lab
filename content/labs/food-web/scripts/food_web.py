"""Assemble four buttoned cards, four posts and five arrow loops on a box lid.

Purpose: Check that the cards, posts and loops of the food web fit a box lid and can be taken off and returned.
Scope: Read the fixed layout in centimetres through the shared studio. Each post is a slice of straw held under the
    head of a split pin. Four cards use sketches rather than figures of live animals. The graph checks count paths
    through the displayed set of links. The model does not test tape, knots or the strength of the lid.
Usage: Run make model food-web or make lab food-web from the repository root.
Outputs: Add the lid, posts, cards, loops, arrows and table to the shared studio. Log clearances and path counts.
Failure: Raise ValueError on overlapping cards, a loop that is too short, a post that is too low or a wrong path count.
Used by: Standalone model validation and the shared render process for lab and chapter art.
"""

from itertools import combinations
from math import cos, pi, sin

import bpy
from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# The outward side of each card. The pictures surround the strings, so no string crosses a drawing.
OUTWARD = {"grass": (-1, 0), "grasshopper": (0, 1), "mouse": (0, -1), "owl": (1, 0)}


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


def _check_cards(d):
    """Check the card spacing, the slits and the margin of the lid.

    Return the card centres.
    """
    side = d["card"][0]
    reach = side / 2 - d["slit_inset"]
    centres = {
        name: (x + OUTWARD[name][0] * reach, y + OUTWARD[name][1] * reach) for name, (x, y) in d["positions"].items()
    }
    for (one, a), (two, b) in combinations(centres.items(), 2):
        if abs(a[0] - b[0]) < side and abs(a[1] - b[1]) < side:
            raise ValueError(f"The {one} card overlaps the {two} card")
    margin = min(d["lid"][k] / 2 - abs(c[k]) - side / 2 for c in centres.values() for k in (0, 1))
    if margin < 0.5:
        raise ValueError("A card reaches past the lid")
    if not 2 * d["head_radius"] < d["slit"] < side / 2:
        raise ValueError("The slit must let the head of the pin through and stay inside the card")
    return centres, margin


def _check_posts(d):
    """Check that a post holds three loops under its head and that the pin is long enough to open below the lid."""
    links, turns = d["links"], 2 * d["string_radius"]
    most = max(sum(name in edge for edge in links) for name in d["positions"])
    if most * turns > d["straw_length"] - 0.2:
        raise ValueError("The loops do not fit under the head of the pin")
    if d["head_radius"] < d["post_radius"] + 0.1:
        raise ValueError("The head of the pin must be wider than the straw")
    legs = d["pin_length"] - d["straw_length"] - d["lid_board"]
    if legs < 1:
        raise ValueError("The pin legs are too short to open below the lid")
    if legs * 0.3 > d["lid"][2]:
        raise ValueError("The opened legs touch the table")
    return legs


def _check_loops(d):
    """Measure the shortest folded length that fits each pair of posts and the slack left in the tied loop."""
    around = d["post_radius"] + d["string_radius"]
    spans = []
    for food, eater in d["links"]:
        a, b = (Vector(d["positions"][name]) for name in (food, eater))
        spans.append((b - a).length)
    # Half the way round a stadium: one straight side and one half circle.
    needed = max(spans) + pi * around
    # To unhook it, the far half circle must widen to the head of the pin.
    over = max(spans) + pi / 2 * (around + d["head_radius"])
    slack = d["knot_from_fold"] - needed
    if d["knot_from_fold"] < over:
        raise ValueError("The loop is too short to pass over the head of the pin")
    if slack > 2:
        raise ValueError("The loop is so long that it can slide off its post")
    if d["string_length"] / 2 - d["knot_from_fold"] < 2.5:
        raise ValueError("Leave at least 2.5 cm of each end for the knot")
    if d["arrow_gap"] - around < d["head_radius"]:
        raise ValueError("The arrow touches the head of the pin")
    return spans, slack


def _loop(d, food, eater, z, yarn, tips):
    """Lay one closed loop round two posts, with its knot at the food and its arrow at the eater."""
    a, b = (Vector((*d["positions"][name], z)) for name in (food, eater))
    along = (b - a).normalized()
    cross = Vector((-along.y, along.x, 0))
    r = d["post_radius"] + d["string_radius"]
    turn = [i * pi / 12 for i in range(13)]
    path = [b + r * (cross * cos(t) + along * sin(t)) for t in turn]
    path += [a - r * (cross * cos(t) + along * sin(t)) for t in turn]
    _strand(f"{food} to {eater}", [*path, path[0]], d["string_radius"], yarn)
    knot = a + 1.3 * along - r * cross
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.19, location=knot)
    bpy.context.object.name = "Knot"
    bpy.context.object.data.materials.append(yarn)
    for side in (0.35, 0.75):
        _strand("Loose end", [knot, knot + 0.45 * along - side * cross], d["string_radius"], yarn)
    tip = b - (d["arrow_gap"] - r) * along + Vector((0, 0, d["string_radius"] + 0.03))
    base = -d["arrow_side"] * 0.866 * along
    wide = d["arrow_side"] / 2 * cross
    _ink("Paper arrow", tip, [(0, 0), (base.x + wide.x, base.y + wide.y), (base.x - wide.x, base.y - wide.y)], tips)


def _post(d, name, top, brass, straw):
    """Stand a slice of straw on the lid, inside the slit of the card, and cover it with the head of the split pin."""
    x, y = d["positions"][name]
    height = d["straw_length"]
    smooth_cylinder(f"{name.title()} post", (x, y, top + height / 2), d["post_radius"], height, straw, sides=32)
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=d["head_radius"], location=(x, y, top + height)
    )
    head = bpy.context.object
    head.name = f"{name.title()} pin head"
    head.scale.z = 0.4
    head.data.materials.append(brass)
    bpy.ops.object.shade_smooth()


def assemble() -> None:
    """Check the fit of all parts, count the paths of every comparison and build the finished web."""
    d = dimensions()
    size = d["card"]
    paper = material("Cream note card", (0.86, 0.75, 0.5), (11, 11, 11), 0.013)
    green = material("Green ink", (0.16, 0.38, 0.065), (9, 9, 9), 0.006)
    brown = material("Brown ink", (0.32, 0.155, 0.078), (9, 9, 9), 0.004)
    cream = material("Pale ink", (0.84, 0.71, 0.48), (9, 9, 9), 0.003)
    dark = material("Dark ink", (0.23, 0.16, 0.055), (9, 9, 9), 0.004)
    yarn = material("Red cotton yarn", (0.5, 0.045, 0.02), (16, 16, 16), 0.027)
    tips = material("Yellow paper arrows", (0.94, 0.53, 0.08), (8, 8, 8), 0.012)
    board = material("Kraft box lid", (0.50, 0.29, 0.15), (4, 4, 17), 0.012)
    brass = material("Brass split pin", (0.85, 0.52, 0.12), (5, 5, 5), 0.002)
    straw = material("Teal drinking straw", (0.03, 0.42, 0.38), (5, 5, 5), 0.002)

    centres, margin = _check_cards(d)
    legs = _check_posts(d)
    spans, slack = _check_loops(d)

    wide, deep, height = d["lid"]
    wall = d["lid_board"]
    box("Lid", (0, 0, height - wall / 2), (wide, deep, wall), board, 0.05)
    for sign in (-1, 1):
        box("Long rim", (0, sign * (deep - wall) / 2, height / 2), (wide, wall, height), board, 0.05)
        box("Short rim", (sign * (wide - wall) / 2, 0, height / 2), (wall, deep, height), board, 0.05)

    top = height + size[2]
    for name, (x, y) in centres.items():
        box(f"{name.title()} card", (x, y, height + size[2] / 2), size, paper, 0.012)
        # The drawing sits outside the slit, so the post never covers it.
        shift = Vector((*OUTWARD[name], 0)) * 0.55
        _illustration(name, Vector((x, y, top + 0.006)) + shift, (green, brown, cream, dark))
        _post(d, name, height, brass, straw)
    for level, (food, eater) in enumerate(d["links"]):
        _loop(d, food, eater, top + 0.1 + 0.13 * level, yarn, tips)

    links = d["links"]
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
        f"Pins {min(spans):.2f} to {max(spans):.2f} cm apart, loop slack {slack:.2f} cm, card margin {margin:.2f} cm, "
        f"pin legs {legs:.2f} cm below the lid, route counts {paths}."
    )

    table = material("Pale blue worktable", (0.24, 0.48, 0.55), (7, 7, 7), 0.013)
    box("Table", (0, 0, -0.65), (150, 150, 1.3), table, 0)
    light((-12, -7, 20), (0, 0, 0), 3500, 15)
    light((10, 12, 18), (0, 0, 0), 1700, 16)
