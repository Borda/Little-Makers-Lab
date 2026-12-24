"""Build the material detective table and check the three tests on equal strips.

Purpose: Check that six equal strips fit each test: the table edge, the torch lens, the saucer under the dropper and the shoeboxes.
Scope: Work in centimetres from the prepared geometry. Every strip has the same width and length and differs only in
    its material. A trial strip checks each test and is then taken away, so the opening shows no result.
    The model fixes positions and clearances. It does not simulate stiffness, light or water.
Usage: Run make model material-detective or make render material-detective from the project root.
Outputs: Print measurements and leave the strips, tools and three boxes ready in the shared Blender studio.
Failure: Reject a strip that cannot cover the lens, hang over the edge, lie on the saucer or fit a box, and a dropper too far away.
Used by: The studio for the material detective card and the chapter preview.
"""

from math import cos, radians, sin

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material

LOOKS = {
    "foil": ((0.78, 0.8, 0.82), 0.62),
    "bag": ((0.9, 0.97, 1.0), 0.18),
    "cloth": ((0.12, 0.35, 0.62), 0.85),
    "tissue": ((0.95, 0.93, 0.86), 0.9),
    "card": ((0.4, 0.22, 0.1), 0.8),
    "bottle": ((0.8, 0.94, 1.0), 0.1),
}


def _strip_material(name):
    """Give each strip its own finish; foil shines and the plastics let the light through."""
    colour, roughness = LOOKS[name]
    finish = material(f"Strip {name}", colour, (12, 12, 12), 0.002, roughness)
    shader = finish.node_tree.nodes.get("Principled BSDF")
    if name == "foil":
        shader.inputs["Metallic"].default_value = 0.9
    if name in ("bag", "bottle"):
        shader.inputs["Transmission Weight"].default_value = 0.35
    return finish


def _strip(name, d, centre, finishes):
    """Place one flat strip at the given centre."""
    size = (d["strip_width"], d["strip_length"], d["thickness"][name])
    return box(f"Strip {name}", centre, size, finishes[name], 0)


def _table(d):
    """Lay a bordered kitchen table top at height zero and return its front edge."""
    wide, deep, thick = d["table"]
    maple = material("Maple", (0.72, 0.48, 0.27), (0.2, 9, 6), 0.009)
    box("Kitchen table", (0, 0, -thick / 2), (wide, deep, thick), maple, 0.3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("Table leg", (sx * (wide / 2 - 4), sy * (deep / 2 - 4), -thick - 36), (5, 5, 72), maple, 0.3)
    return -deep / 2, deep / 2


def _row(d, finishes, y):
    """Lay the six strips side by side, each with the same width and length."""
    pitch = d["strip_width"] + d["row_gap"]
    first = -pitch * (len(d["strip_names"]) - 1) / 2
    ink = material("Marker line", (0.02, 0.04, 0.08), (8, 8, 8), 0.0005, 0.6)
    line = y - d["strip_length"] / 2 + d["overhang"]
    for i, name in enumerate(d["strip_names"]):
        part = _strip(name, d, (first + i * pitch, y, d["thickness"][name] / 2), finishes)
        (x0, x1), (y0, y1), _ = mesh_bounds(part)
        check_length(f"{name} width", round(x1 - x0, 4), d["strip_width"])
        check_length(f"{name} length", round(y1 - y0, 4), d["strip_length"])
        box(
            "Marker line", (first + i * pitch, line, d["thickness"][name] + 0.02), (d["strip_width"], 0.3, 0.04), ink, 0
        )
    print(f"Six strips {d['strip_width']:g} × {d['strip_length']:g} cm, pitch {pitch:g} cm")


def _remove(*parts):
    """Take away parts that only served a fit check."""
    for part in parts:
        bpy.data.objects.remove(part, do_unlink=True)


def _edge_test(d, finishes, edge):
    """Check how much of a strip rests on the table when its marked line lies on the edge."""
    rest = d["strip_length"] - d["overhang"]
    if d["overhang"] <= rest:
        raise ValueError("The longer end must reach over the edge")
    part = _strip("card", d, (0, edge + rest - d["strip_length"] / 2, d["thickness"]["card"] / 2), finishes)
    (_, _), (y0, y1), _ = mesh_bounds(part)
    check_length("Strip over the edge", round(edge - y0, 4), d["overhang"])
    check_length("Strip on the table", round(y1 - edge, 4), rest)
    _remove(part)
    print(f"Overhang {d['overhang']:g} cm, rest {rest:g} cm; a hand must press the shorter end")


def _torch(d, finishes):
    """Stand the torch on its tail with the lens up and check that a strip covers the lens."""
    lens, head, height = d["torch_lens"], d["torch_head"], d["torch_height"]
    if lens + 2 * d["lens_margin"] > d["strip_width"]:
        raise ValueError("A strip must cover the lens with a margin on both sides")
    yellow = material("Torch body", (0.95, 0.62, 0.12), (9, 9, 9), 0.002, 0.4)
    teal = material("Torch head", (0.05, 0.42, 0.38), (9, 9, 9), 0.002, 0.4)
    glow = material("Lens", (1.0, 0.95, 0.75), (9, 9, 9), 0.001, 0.2)
    x, y = -30, 0
    neck = height - d["torch_head_height"]
    beveled_cylinder("Torch", (x, y, neck / 2), d["torch_body"] / 2, neck, yellow)
    top_part = beveled_cylinder("Torch head", (x, y, (neck + height) / 2), head / 2, height - neck, teal)
    beveled_cylinder("Torch lens", (x, y, height + 0.1), lens / 2, 0.2, glow)
    top = mesh_bounds(top_part)[2][1]
    part = _strip("bottle", d, (x, y, top + 0.2 + d["thickness"]["bottle"] / 2), finishes)
    (x0, x1), _, (z0, _) = mesh_bounds(part)
    check_length("Strip sits on the lens", round(z0, 4), round(top + 0.2, 4))
    _remove(part)
    print(f"Lens {lens:g} cm under a {x1 - x0:g} cm strip, margin {(x1 - x0 - lens) / 2:g} cm each side")


def _dropper(d, tip, turn, upright):
    """Build a dropper with its tip at the given point, upright or lying on its side."""
    glass = material("Dropper", (0.82, 0.95, 1), (12, 12, 12), 0.001, 0.12)
    red = material("Dropper bulb", (0.85, 0.16, 0.1), (9, 9, 9), 0.002, 0.5)
    long, radius = d["dropper_length"], d["dropper_radius"]
    pieces = [
        ("Dropper tip", 0, 0.2, 0.4, glass),
        ("Dropper", 0.2, 0.68, 1, glass),
        ("Dropper bulb", 0.68, 1, 1.5, red),
    ]
    parts = []
    for name, start, end, wide, finish in pieces:
        middle = (start + end) / 2 * long
        lean = Vector((0, 0, middle)) if upright else Vector((cos(turn) * middle, sin(turn) * middle, 0))
        part = beveled_cylinder(name, tuple(Vector(tip) + lean), radius * wide, (end - start) * long, finish)
        if not upright:
            part.rotation_euler = (0, radians(90), turn)
        parts.append(part)
    return parts


def _drop_test(d, finishes):
    """Check a strip and a held dropper over the saucer, then leave the dropper lying there."""
    r, h, rim = d["saucer"] / 2, d["saucer_height"], d["saucer_rim"]
    if d["strip_length"] > 2 * (r - rim):
        raise ValueError("The strip must lie flat inside the saucer rim")
    china = material("Saucer", (0.93, 0.93, 0.9), (9, 9, 9), 0.002, 0.3)
    blue = material("Cup", (0.12, 0.38, 0.72), (9, 9, 9), 0.002, 0.4)
    water = material("Water", (0.55, 0.78, 0.95), (6, 6, 6), 0.0005, 0.05)
    x, y = 31, -1
    top = mesh_bounds(beveled_cylinder("Saucer", (x, y, h / 2), r, h, china))[2][1]
    part = _strip("bag", d, (x, y, top + d["thickness"]["bag"] / 2), finishes)
    surface = mesh_bounds(part)[2][1]
    held = _dropper(d, (x, y, surface + d["drop_height"]), 0, True)
    check_length("Dropper above strip", round(mesh_bounds(held[0])[2][0] - surface, 4), d["drop_height"])
    _remove(part, *held)
    _dropper(d, (x - 4, y - 2, top + d["dropper_radius"] * 1.5), radians(28), False)
    cup = beveled_cylinder("Cup", (43, 12, d["cup_height"] / 2), d["cup_radius"], d["cup_height"], blue)
    beveled_cylinder("Water", (43, 12, d["cup_height"] + 0.02), d["cup_radius"] - 0.4, 0.1, water)
    print(
        f"Dropper {d['drop_height']:g} cm above the strip on a {2 * r:g} cm saucer; cup {mesh_bounds(cup)[2][1]:g} cm tall"
    )


def _coat(centre, paint):
    """Paint a raincoat with a hood and two hanging sleeves as one flat shape on the sign."""
    half = [(0, 3.1), (0.9, 2.8), (1.2, 1.9), (1.9, 1.5), (4, -0.6), (3, -1.5), (2, -0.6), (2.3, -3), (0, -3)]
    outline = half + [(-dx, dz) for dx, dz in reversed(half[1:-1])]
    x, y, z = centre
    mesh = bpy.data.meshes.new("Raincoat shape")
    mesh.from_pydata([(x + dx, y - 0.13, z + dz) for dx, dz in outline], [], [list(range(len(outline)))[::-1]])
    mesh.materials.append(paint)
    shape = bpy.data.objects.new("Raincoat shape", mesh)
    bpy.context.collection.objects.link(shape)


def _boxes(d):
    """Set three open shoeboxes in a row and check that a strip fits inside each one."""
    wide, deep, high = d["box_size"]
    wall = d["box_wall"]
    if d["strip_length"] > deep - 2 * wall:
        raise ValueError("A strip must lie inside the shoebox")
    carton = material("Shoebox", (0.82, 0.74, 0.58), (14, 14, 14), 0.004)
    paper = material("Sign paper", (0.96, 0.96, 0.94), (8, 8, 8), 0.001, 0.6)
    # Each mark: middle x, middle height above the sign centre, width, height, colour.
    signs = {
        "Window": [(0, 0, 8, 5.6, "ink"), (-1.95, 1.35, 3.5, 2.3, "sky"), (1.95, 1.35, 3.5, 2.3, "sky")]
        + [(-1.95, -1.35, 3.5, 2.3, "sky"), (1.95, -1.35, 3.5, 2.3, "sky")],
        "Towel": [
            (0, 2.6, 8, 0.4, "ink"),
            (0, -0.2, 5, 5.2, "sky"),
            (0, -1.4, 5, 0.5, "ink"),
            (0, -2.2, 5, 0.3, "ink"),
        ],
        "Raincoat": [(0, -0.9, 0.25, 4, "ink")],
    }
    colours = {"ink": (0.05, 0.14, 0.3), "sky": (0.4, 0.68, 0.92), "coat": (0.98, 0.6, 0.06)}
    paints = {name: material(f"Sign {name}", tone, (8, 8, 8), 0.001, 0.5) for name, tone in colours.items()}
    pitch = wide + d["box_gap"]
    for i, (name, marks) in enumerate(signs.items()):
        x, y = (i - 1) * pitch, 22
        box(f"Box floor {name}", (x, y, wall / 2), (wide, deep, wall), carton, 0.1)
        for sx in (-1, 1):
            box(f"Box end {name}", (x + sx * (wide - wall) / 2, y, high / 2), (wall, deep, high), carton, 0.1)
        for sy in (-1, 1):
            box(f"Box side {name}", (x, y + sy * (deep - wall) / 2, high / 2), (wide, wall, high), carton, 0.1)
        front = y - deep / 2
        box(f"{name} sign", (x, front - 0.06, high / 2), (11, 0.12, 6.8), paper, 0.05)
        if name == "Raincoat":
            _coat((x, front, high / 2), paints["coat"])
        for n, (dx, dz, w, h, tone) in enumerate(marks):
            depth = 0.14 + 0.04 * n
            box(f"{name} mark", (x + dx, front - depth / 2, high / 2 + dz), (w, depth, h), paints[tone], 0.02)
    print(
        f"Three boxes {wide:g} × {deep:g} × {high:g} cm; inner depth {deep - 2 * wall:g} cm holds a {d['strip_length']:g} cm strip"
    )


def assemble() -> None:
    """Stage the table with the six strips and the three tests, then light it."""
    d = dimensions()
    if len(d["strip_names"]) != 6 or set(d["strip_names"]) != set(LOOKS):
        raise ValueError("Six strips with a known look are needed")
    edge, _ = _table(d)
    finishes = {name: _strip_material(name) for name in d["strip_names"]}
    _row(d, finishes, 0)
    _edge_test(d, finishes, edge)
    _torch(d, finishes)
    _drop_test(d, finishes)
    _boxes(d)
    floorboards(-d["table"][2] - 72, cool=True)
    light((-70, -110, 150), (-5, 0, 0), 230000, 120)
    light((90, -50, 120), (10, 0, 0), 120000, 100)
