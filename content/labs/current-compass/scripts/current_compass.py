"""Build a compass inside a wire coil beside a lamp circuit whose clips are still off.

Purpose: Check that three turns on each side leave a clear gap for the needle, that the coil and both tails fit
    on 2 m of bell wire and that the cell stays well away from the compass.
Scope: Work in centimetres from the prepared geometry. The needle rests in the gap between the wires. The scene
    freezes the open circuit before the first trial. It does not calculate the current or the magnetic field.
Usage: Run make model current-compass or make render current-compass from the repository root.
Outputs: Print the measured gap, wire use and distances and leave the opening scene in the shared studio.
Failure: Raise ValueError when a wire touches the needle, the wire runs short, the cell is close or a clip is on.
Used by: The lab builder via tools/studio.py.
"""

from itertools import pairwise
from math import cos, dist, pi, sin

import bpy
from geometry import beveled_cylinder, cardboard_ring, insulated_lead, mesh_bounds, mesh_object, smooth_cylinder
from studio import box, dimensions, light, material


def _wire(name, points, radius, finish):
    """Sweep a round wire along straight segments and return its centre-line length."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, position in zip(path.points, points, strict=True):
        point.co = (*position, 1)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))
    return sum(dist(a, b) for a, b in pairwise(points))


def _compass(d, colours):
    """Lay the compass on the square and return the needle height and the top of the rim."""
    x, y = d["square_at"]
    base = d["wire_diameter"] + d["card_thickness"]
    box("Card square", (x, y, base - d["card_thickness"] / 2), (d["square"], d["square"], 0.1), colours["card"], 0.02)
    radius, height = d["compass_diameter"] / 2, d["compass_height"]
    smooth_cylinder("Compass base", (x, y, base + 0.2), radius - 0.02, 0.4, colours["blue"], sides=96)
    smooth_cylinder("Dial", (x, y, base + 0.41), radius - d["rim"], 0.04, colours["ivory"], sides=96)
    cardboard_ring("Compass rim", (x, y, base), radius, d["rim"], height, colours["blue"])
    for i in range(12):
        angle, offset = i * pi / 6, radius - d["rim"] - 0.25
        place = (x - offset * sin(angle), y + offset * cos(angle), base + 0.44)
        box("Tick", place, (0.06, 0.3, 0.02), colours["ink"], 0.004).rotation_euler.z = angle
    level = base + 0.58
    half, side = d["needle_length"] / 2, d["needle_width"] / 2
    for name, tip, finish in (("Red tip", half, "red"), ("Pale tip", -half, "steel")):
        corners = [(x + a, y + b, level + c) for c in (0, 0.03) for a, b in ((-side, 0), (side, 0), (0, tip))]
        faces = [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
        mesh_object(name, corners, faces, colours[finish])
    smooth_cylinder("Pivot", (x, y, level + 0.04), 0.13, 0.08, colours["gold"], sides=32)
    if half >= radius - d["rim"]:
        raise ValueError("The needle must turn inside the rim")
    return level + 0.08, base + height


def _loops(centre, radii, z, start):
    """Lay flat rounds of slack that begin and end at the same side."""
    steps = 48
    return [
        (centre[0] + r * cos(start + turn * pi * i / 24), centre[1] + r * sin(start + turn * pi * i / 24), z + 0.12 * n)
        for n, (r, turn) in enumerate(zip(radii, (-1, -1), strict=True))
        for i in range(steps + 1)
    ]


def _coil(d, rim_top, finish):
    """Wind three turns, leave the gap and wind three more, then lead both tails to the clips."""
    x, y = d["square_at"]
    r, half = d["wire_diameter"] / 2, d["square"] / 2 + 0.06
    first = d["gap"] / 2 + r + 0.005
    columns = [first + i * d["wire_pitch"] for i in range(d["turns_per_side"])]
    columns = [*reversed(columns), *(-c for c in columns)]
    over, ledge = rim_top + r, d["wire_diameter"] + d["card_thickness"] + r
    run = d["compass_diameter"] / 2 - 0.1
    wound = []
    for i, column in enumerate(columns):
        a = x + column
        if i:
            wound.extend([(a, y + half, r), (a, y + half, ledge)])
        wound.extend([(a, y + half, ledge), (a, y + run, over), (a, y - run, over), (a, y - half, ledge)])
        if i < len(columns) - 1:
            wound.append((a, y - half, r))
    end_x, end_y = d["tag_at"]
    lengths = []
    for sign, column, start in ((1, columns[0], pi / 2), (-1, columns[-1], -pi / 2)):
        loop_x = -5.2
        loops = _loops((loop_x, sign * (end_y - d["slack"][0])), d["slack"], r, start)
        first_leg = [(x + column, y + sign * half, ledge), (x + column, sign * end_y, r)]
        name = "Tail 1" if sign > 0 else "Tail 2"
        length = _wire(name, [*first_leg, *loops, (end_x, sign * end_y, r)], r, finish)
        lengths.append(length)
    used = _wire("Six turns", wound, r, finish)
    free = (d["wire_length"] - used) / 2
    if min(lengths) > free or free < d["tail"]:
        raise ValueError(f"The coil leaves only {free:.1f} cm for each tail")
    print(f"Six turns use {used:.1f} cm and leave {free:.1f} cm for each tail")
    print(f"The scene shows {lengths[0]:.1f} cm and {lengths[1]:.1f} cm of the tails")
    clear = 2 * (first - r)
    if clear < d["gap"] or clear <= d["needle_width"]:
        raise ValueError("The needle must show in the gap")
    print(f"Clear gap {clear:.2f} cm for a needle {d['needle_width']:.2f} cm wide")
    return over - r


def _number(value, x, y, colours):
    """Fold a numbered piece of paper tape round one wire end."""
    box("Paper tape", (x, y, 0.09), (1.35, 1.35, 0.14), colours["tape"], 0.03)
    curve = bpy.data.curves.new("Number", "FONT")
    curve.body, curve.size, curve.extrude = value, 1.35, 0.005
    curve.align_x, curve.align_y = "CENTER", "CENTER"
    curve.materials.append(colours["ink"])
    mark = bpy.data.objects.new("Number", curve)
    mark.location = (x, y, 0.175)
    bpy.context.collection.objects.link(mark)


def _clip(name, x, y, finish, steel):
    """Lay a crocodile clip on the table with its jaws towards the bare end."""
    for side in (-1, 1):
        box(name + " jaw", (x + 0.5, y + side * 0.11, 0.25), (1.0, 0.14, 0.35), steel, 0.05)
    box(name + " boot", (x + 1.7, y, 0.28), (1.6, 0.75, 0.55), finish, 0.2)
    return x + 2.5


def _circuit(d, colours):
    """Join the lamp and the holder and leave the red and black clips off the numbered ends."""
    steel = colours["steel"]
    x, y = d["lamp_at"]
    box("Socket base", (x, y, 0.22), (4.1, 2.35, 0.44), colours["teal"], 0.14)
    for z, radius, height, finish in (
        (0.58, 0.94, 0.28, "teal"),
        (0.90, 0.74, 0.36, "steel"),
        (1.13, 0.65, 0.12, "steel"),
        (1.34, 0.56, 0.30, "glass"),
    ):
        beveled_cylinder("Socket and bulb shell", (x, y, z), radius, height, colours[finish])
    for side in (-1, 1):
        beveled_cylinder("Lamp terminal", (x + side * 1.54, y, 0.61), 0.30, 0.34, steel)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.84, location=(x, y, 2.02))
    bpy.context.object.name = "Unlit bulb"
    bpy.context.object.data.materials.append(colours["glass"])
    bpy.ops.object.shade_smooth()

    hx, hy = d["holder_at"]
    length, depth = d["holder"]
    box("Battery tray", (hx, hy, 0.125), (length, depth, 0.25), colours["ink"], 0.09)
    for side in (-1, 1):
        box("Tray lip", (hx, hy + side * (depth / 2 - 0.085), 0.42), (length, 0.17, 0.54), colours["ink"], 0.07)
        box("End wall", (hx + side * (length / 2 - 0.1), hy, 0.7), (0.2, depth, 1.1), colours["ink"], 0.06)
        contact = (length - d["cell_length"]) / 2 - 0.2
        place = (hx + side * (d["cell_length"] + contact) / 2, hy, 0.97)
        box("Cell contact", place, (contact, 0.74, 0.68), steel, 0.02)
    radius, z = d["cell_diameter"] / 2, 0.25 + d["cell_diameter"] / 2
    cell = beveled_cylinder(
        "AA cell", (hx - 0.08, hy, z), radius, d["cell_length"] - 0.16, colours["teal"], horizontal=True
    )
    band = (hx + 1.55, hy, z)
    beveled_cylinder("Plus end band", band, radius + 0.005, 1.4, colours["gold"], horizontal=True)
    button = (hx + d["cell_length"] / 2 - 0.08, hy, z)
    beveled_cylinder("Plus button", button, 0.25, 0.16, steel, horizontal=True)

    end_x, end_y = d["tag_at"]
    jaws = end_x + 0.68 + d["strip"] + d["clip_gap"]
    red = _clip("Red clip", jaws, end_y, colours["red"], steel)
    black = _clip("Black clip", jaws, -end_y, colours["ink"], steel)
    left, right = x - 1.54, x + 1.54
    insulated_lead("Red lead", [(red, end_y, 0.28), (red + 2, end_y - 0.4, 0.1), (left, y, 0.75)], colours["red"])
    low = (hx - length / 2, hy, 0.6)
    insulated_lead("Black lead", [(black, -end_y, 0.28), (black + 2, -end_y + 0.3, 0.1), low], colours["ink"])
    far = hx + length / 2
    insulated_lead(
        "Yellow lead", [(right, y, 0.75), (far + 1, 1.4, 0.1), (far + 1.1, -2, 0.1), (far, hy, 0.6)], colours["gold"]
    )
    if d["clip_gap"] <= 0:
        raise ValueError("The clips must stay off the bare ends")
    return cell


def assemble() -> None:
    """Assemble the opening scene and check the needle, the wire and the distances."""
    d = dimensions()
    colours = {
        "blue": material("Compass bezel", (0.032, 0.33, 0.47), (6, 6, 15), 0.004),
        "ivory": material("Compass dial", (0.94, 0.90, 0.74), (13, 13, 13), 0.002),
        "red": material("Red wire insulation", (0.80, 0.035, 0.025), (9, 9, 9), 0.001, 0.36),
        "ink": material("Charcoal rubber", (0.025, 0.042, 0.051), (8, 8, 8), 0.002, 0.38),
        "gold": material("Yellow wire insulation", (0.95, 0.55, 0.06), (9, 9, 9), 0.001, 0.36),
        "steel": material("Polished steel", (0.77, 0.80, 0.85), (17, 17, 17), 0.003, 0.29),
        "teal": material("Teal plastic", (0.016, 0.33, 0.38), (8, 8, 8), 0.002, 0.31),
        "glass": material("Unlit frosted bulb", (0.90, 0.92, 0.93), (22, 22, 22), 0.002, 0.19),
        "card": material("Thin cardboard", (0.72, 0.48, 0.26), (12, 12, 12), 0.003),
        "tape": material("Pale masking tape", (0.95, 0.68, 0.20), (20, 20, 20), 0.002),
    }
    orange = material("Orange wire insulation", (0.93, 0.25, 0.04), (9, 9, 9), 0.001, 0.36)
    copper = material("Bare copper", (0.72, 0.33, 0.14), (9, 9, 9), 0.001, 0.3)
    needle_top, rim_top = _compass(d, colours)
    wire_low = _coil(d, rim_top, orange)
    if wire_low <= needle_top:
        raise ValueError("The wires must pass above the needle")
    print(f"Wires pass {wire_low - needle_top:.2f} cm above the needle")

    x, y = d["square_at"]
    half = d["square"] / 2
    base = d["wire_diameter"] + d["card_thickness"]
    for side in (-1, 1):
        box(
            "Tape over a wire",
            (x + side * 0.72, y + side * (half - 0.45), base + 0.12),
            (1.3, 0.8, 0.03),
            colours["tape"],
            0.01,
        )
        box("Tape on the table", (x + side * half, y, base + 0.015), (1.6, 1.1, 0.03), colours["tape"], 0.01)
    end_x, end_y = d["tag_at"]
    for value, sign in (("1", 1), ("2", -1)):
        _number(value, end_x, sign * end_y, colours)
        _wire(
            "Bare end", [(end_x, sign * end_y, 0.055), (end_x + 0.68 + d["strip"], sign * end_y, 0.055)], 0.05, copper
        )
    cell = _circuit(d, colours)
    bpy.context.view_layer.update()
    distance = mesh_bounds(cell)[0][0] - (x + d["compass_diameter"] / 2)
    if distance < d["clearance"]:
        raise ValueError(f"The cell lies only {distance:.1f} cm from the compass")
    print(f"The cell lies {distance:.1f} cm from the compass")

    table = material("Warm grey tabletop", (0.72, 0.68, 0.61), (6, 6, 14), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.12)
    light((-9, -9, 20), (0, 0, 0.5), 5000, 11)
    light((10, 4, 16), (0, 0, 0.5), 2500, 9)
