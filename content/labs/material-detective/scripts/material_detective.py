"""Build the material detective table and check the three tests on equal strips.

Purpose: Check that six equal strips fit each test: the table edge, the torch lens, the saucer under the dropper and the shoeboxes.
Scope: Work in centimetres from the prepared geometry. Every strip has the same width and length and differs only in
    its material. The foil strip hangs over the edge at a fixed angle to show a bending strip. The cardboard strip
    stays straight. The model fixes positions and clearances. It does not simulate stiffness, light or water.
Usage: Run make model material-detective or make render material-detective from the project root.
Outputs: Print measurements and leave the three tests and three boxes ready in the shared Blender studio.
Failure: Reject a strip that cannot cover the lens, hang over the edge, lie on the saucer or fit a box, and a dropper too far away.
Used by: The studio for the material detective card and the chapter preview.
"""

from math import cos, radians, sin

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from playroom import floorboards
from studio import box, dimensions, light, material

LOOKS = {
    "foil": ((0.78, 0.8, 0.82), 0.62),
    "bag": ((0.82, 0.92, 1.0), 0.18),
    "cloth": ((0.12, 0.35, 0.62), 0.85),
    "tissue": ((0.95, 0.93, 0.86), 0.9),
    "card": ((0.62, 0.43, 0.24), 0.8),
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
        shader.inputs["Transmission Weight"].default_value = 0.9
    return finish


def _strip(name, d, centre, finishes, *, angle=0.0):
    """Place one strip at the given centre; a hanging strip turns about its x axis."""
    part = box(
        f"Strip {name}",
        centre,
        (d["strip_width"], d["strip_length"] if not angle else d["overhang"], d["thickness"][name]),
        finishes[name],
        0,
    )
    part.rotation_euler = (radians(angle), 0, 0)
    return part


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
    first = -53
    for i, name in enumerate(d["strip_names"]):
        part = _strip(name, d, (first + i * pitch, y, d["thickness"][name] / 2), finishes)
        (x0, x1), (y0, y1), _ = mesh_bounds(part)
        check_length(f"{name} width", round(x1 - x0, 4), d["strip_width"])
        check_length(f"{name} length", round(y1 - y0, 4), d["strip_length"])
    print(f"Six strips {d['strip_width']:g} × {d['strip_length']:g} cm, pitch {pitch:g} cm")


def _edge_tests(d, finishes, edge):
    """Hold the stiff strip 5 cm over the edge and let the soft strip hang from the same line."""
    rest = d["strip_length"] - d["overhang"]
    card_t = d["thickness"]["card"]
    stiff = _strip("card", d, (-44, edge + rest / 2 - d["overhang"] / 2, card_t / 2), finishes)
    stiff.dimensions = (d["strip_width"], d["strip_length"], card_t)
    (_, _), (y0, y1), _ = mesh_bounds(stiff)
    check_length("Cardboard over the edge", round(edge - y0, 4), d["overhang"])
    check_length("Cardboard on the table", round(y1 - edge, 4), rest)
    flat = _strip("foil", d, (-32, edge + rest / 2, d["thickness"]["foil"] / 2), finishes)
    flat.dimensions = (d["strip_width"], rest, d["thickness"]["foil"])
    theta = radians(d["droop_angle"])
    reach, drop = d["overhang"] * cos(theta), d["overhang"] * sin(theta)
    hanging = _strip("foil", d, (-32, edge - reach / 2, -drop / 2 + 0.05), finishes, angle=d["droop_angle"])
    (_, _), (hy0, _), (hz0, _) = mesh_bounds(hanging)
    if abs((edge - hy0) - reach) > 0.05 or abs(-hz0 - drop) > 0.05:
        raise ValueError("The hanging strip must keep its 5 cm length below the edge")
    print(f"Overhang {d['overhang']:g} cm, rest {rest:g} cm; the soft strip tip drops {drop:.2f} cm")


def _torch(d, finishes):
    """Stand the torch on its tail with the lens up, then lay a strip over the lens."""
    lens, body, height = d["torch_lens"], d["torch_body"], d["torch_height"]
    if lens + 2 * d["lens_margin"] > d["strip_width"]:
        raise ValueError("A strip must cover the lens with a margin on both sides")
    steel = material("Torch body", (0.12, 0.14, 0.17), (9, 9, 9), 0.003, 0.4)
    glow = material("Lens", (1.0, 0.95, 0.75), (9, 9, 9), 0.001, 0.2)
    base = beveled_cylinder("Torch", (-8, -14, height / 2), body / 2, height, steel)
    beveled_cylinder("Torch lens", (-8, -14, height + 0.1), lens / 2, 0.2, glow)
    top = mesh_bounds(base)[2][1]
    t = d["thickness"]["bottle"]
    part = _strip("bottle", d, (-8, -14, top + 0.2 + t / 2), finishes)
    (x0, x1), _, (z0, _) = mesh_bounds(part)
    check_length("Strip sits on the lens", round(z0, 4), round(top + 0.2, 4))
    print(f"Lens {lens:g} cm under a {x1 - x0:g} cm strip, margin {(x1 - x0 - lens) / 2:g} cm each side")


def _drop_test(d, finishes):
    """Rest a strip on the saucer and hold the dropper 1 cm above it."""
    r, h, rim = d["saucer"] / 2, d["saucer_height"], d["saucer_rim"]
    if d["strip_length"] > 2 * (r - rim):
        raise ValueError("The strip must lie flat inside the saucer rim")
    china = material("Saucer", (0.93, 0.93, 0.9), (9, 9, 9), 0.002, 0.3)
    base = beveled_cylinder("Saucer", (16, -14, h / 2), r, h, china)
    top = mesh_bounds(base)[2][1]
    t = d["thickness"]["bag"]
    part = _strip("bag", d, (16, -14, top + t / 2), finishes)
    surface = mesh_bounds(part)[2][1]
    plastic = material("Dropper", (0.82, 0.95, 1), (12, 12, 12), 0.001, 0.12)
    tip_z = surface + d["drop_height"]
    tube = beveled_cylinder(
        "Dropper", (16, -14, tip_z + d["dropper_length"] / 2), d["dropper_radius"], d["dropper_length"], plastic
    )
    bottom = mesh_bounds(tube)[2][0]
    check_length("Dropper above strip", round(bottom - surface, 4), d["drop_height"])
    water = material("Water", (0.55, 0.78, 0.95), (6, 6, 6), 0.0005, 0.05)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["drop_radius"], location=(16, -14, surface + d["drop_radius"]))
    bpy.context.object.name = "Water drop"
    bpy.context.object.data.materials.append(water)
    cup = beveled_cylinder("Cup", (34, -18, d["cup_height"] / 2), d["cup_radius"], d["cup_height"], plastic)
    print(
        f"Dropper {d['drop_height']:g} cm above the strip on a {2 * r:g} cm saucer; cup {mesh_bounds(cup)[2][1]:g} cm tall"
    )


def _boxes(d):
    """Set three open shoeboxes in a row and check that a strip fits inside each one."""
    wide, deep, high = d["box_size"]
    wall = d["box_wall"]
    if d["strip_length"] > deep - 2 * wall:
        raise ValueError("A strip must lie inside the shoebox")
    carton = material("Shoebox", (0.82, 0.74, 0.58), (14, 14, 14), 0.004)
    signs = {
        "Window": ((0.55, 0.78, 0.95), [(-1.8, 0, 3), (1.8, 0, 3)]),
        "Towel": ((0.98, 0.84, 0.35), [(0, 0, 4.5)]),
        "Raincoat": ((0.98, 0.7, 0.15), [(0, 0, 4.2), (0, 0, 1.4)]),
    }
    pitch = wide + d["box_gap"]
    for i, (name, (colour, marks)) in enumerate(signs.items()):
        x, y = i * pitch + 3 - wide / 2 + 10, 22
        box(f"Box floor {name}", (x, y, wall / 2), (wide, deep, wall), carton, 0.1)
        for sx in (-1, 1):
            box(f"Box end {name}", (x + sx * (wide - wall) / 2, y, high / 2), (wall, deep, high), carton, 0.1)
        for sy in (-1, 1):
            box(f"Box side {name}", (x, y + sy * (deep - wall) / 2, high / 2), (wide, wall, high), carton, 0.1)
        sign = material(f"{name} sign", colour, (8, 8, 8), 0.001, 0.5)
        box(f"{name} sign", (x, y - deep / 2 - 0.06, high / 2), (11, 0.12, 6.4), sign, 0.05)
        ink = material(f"{name} mark", (0.1, 0.2, 0.35), (8, 8, 8), 0.001, 0.5)
        for dx, _, dz in marks:
            size = (2.4, 0.14, 2.4) if name == "Window" else (6, 0.14, 1.6)
            box(f"{name} mark", (x + dx, y - deep / 2 - 0.14, high / 2 + dz - 3), size, ink, 0.03)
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
    _row(d, finishes, 24)
    _edge_tests(d, finishes, edge)
    _torch(d, finishes)
    _drop_test(d, finishes)
    _boxes(d)
    floorboards(-d["table"][2] - 72, cool=True)
    light((-70, -110, 150), (-5, 0, 0), 230000, 120)
    light((90, -50, 120), (10, 0, 0), 120000, 100)
