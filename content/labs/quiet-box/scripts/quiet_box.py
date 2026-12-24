"""Build the lined shoebox, ticking clock and removable lid.

Purpose: Check the fixed clock position, dry towel lining and complete closure used for the listening comparison.
Scope: Read the lab dimensions in centimetres and assemble a cardboard box, removable lid, folded towel and clock.
    Inspect mesh clearances for the lined condition and preserve the clock position for the open and closed tests.
Usage: Run make model quiet-box or make lab quiet-box from the repository root.
Outputs: Populate the shared Blender studio and print the space around the clock, the lining and the lid.
Failure: Insufficient stock, clearance or lid overlap stops the publication build.
Used by: The printed card and chapter artwork. A static model checks how the pieces fit. Absorption, audibility
    and subjective differences between listening trials depend on physical testing.
"""

from math import cos, isclose, pi, sin

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material


def _tray(name: str, center: tuple, size: tuple, t: float, ink: bpy.types.Material) -> list[bpy.types.Object]:
    """Build matching rectangular trays with a base and four abutting walls."""
    x, y, z = center
    width, depth, height = size
    bevel = t * 0.12
    parts = [box(f"{name} panel", (x, y, z + t / 2), (width, depth, t), ink, bevel)]
    for sign in (-1, 1):
        parts.append(
            box(
                f"{name} long wall",
                (x, y + sign * (depth - t) / 2, z + (height + t) / 2),
                (width, t, height - t),
                ink,
                bevel,
            )
        )
        parts.append(
            box(
                f"{name} short wall",
                (x + sign * (width - t) / 2, y, z + (height + t) / 2),
                (t, depth - 2 * t, height - t),
                ink,
                bevel,
            )
        )
    return parts


def _disc(name: str, center: tuple, radius: float, depth: float, ink: bpy.types.Material) -> bpy.types.Object:
    """Put a round clock part in the plane facing the listener."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=depth, location=center, rotation=(pi / 2, 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(ink)
    return obj


def _towel(x: float, inner: tuple, liner: tuple, floor: float, ink: bpy.types.Material) -> list[bpy.types.Object]:
    """Stand the towel on edge along the front, left, back and right walls as four rounded folds side by side."""
    (inner_w, inner_d), (thick, height), folds = inner, liner, 4
    leaf = thick / folds
    parts = []
    for sign in (-1, 1):
        for i in range(folds):
            inset = (i + 0.5) * leaf
            wide = (inner_w - 2 * i * leaf, leaf, height)
            deep = (leaf, inner_d - 2 * (i + 1) * leaf, height)
            z = floor + height / 2
            parts.append(box("Long towel fold", (x, sign * (inner_d / 2 - inset), z), wide, ink, leaf * 0.45))
            parts.append(box("Short towel fold", (x + sign * (inner_w / 2 - inset), 0, z), deep, ink, leaf * 0.45))
    return parts


def assemble() -> None:
    """Expose the fitted towel and clock while keeping the matching lid in view."""
    d = dimensions()
    width, depth, height = d["box"]
    t, clear, skirt = d["card"], d["lid_clearance"], d["lid_skirt"]
    liner, liner_height = d["liner_thickness"], d["liner_height"]
    inner_w, inner_d = width - 2 * t, depth - 2 * t
    radius = d["clock_diameter"] / 2
    casing_depth = d["clock_depth"]
    gap = d["listener_distance"]
    # The box, the ruler and the table edge follow one another from left to right.
    x = -gap / 2
    edge = x + width / 2 + gap
    clock_z = t + d["clock_foot"] + radius
    needed = 2 * (inner_w + inner_d - 2 * liner)
    towel_width, towel_length = d["towel"]
    folds = d["towel_folds"]
    if needed > towel_length or not isclose(towel_width / 2**folds, liner_height, abs_tol=0.05):
        raise ValueError(f"Towel needs {needed:.2f} cm of length and {folds} halvings down to {liner_height:.2f} cm")

    kraft = material("Brown box board", (0.50, 0.27, 0.11), (0.6, 2, 0.9), 0.033)
    lid_ink = material("Painted card", (0.59, 0.18, 0.09), (0.8, 1.5, 1), 0.025)
    mint = material("Turquoise bath towel", (0.08, 0.48, 0.41), (4, 4, 4), 0.09)
    green = material("Clock enamel", (0.11, 0.29, 0.25), (2, 2, 2), 0.009, 0.34)
    white = material("Clock dial", (0.95, 0.89, 0.74), (3, 3, 3), 0.003)
    ink = material("Clock markings", (0.03, 0.06, 0.06), (3, 3, 3), 0.002)
    table = material("Pale blue tabletop", (0.37, 0.54, 0.65), (0.2, 1, 1), 0.038)

    body = _tray("Shoebox", (x, 0, 0), (width, depth, height), t, kraft)
    cap_w, cap_d = width + 2 * (clear + t), depth + 2 * (clear + t)
    # First measure the upside-down lid on the tabletop. Its local dimensions also describe the closed fit.
    lid = _tray("Lid", (x + 17, depth / 2 + cap_d / 2 + 2, 0), (cap_w, cap_d, skirt), t, lid_ink)
    textile = _towel(x, (inner_w, inner_d), (liner, liner_height), t, mint)

    casing = _disc("Clock casing", (x, 0, clock_z), radius, casing_depth, green)
    dial_y = -casing_depth / 2 - 0.03
    dial = _disc("Ivory dial", (x, dial_y, clock_z), 0.87 * radius, 0.06, white)
    feet = [
        box(
            "Clock foot",
            (x + sign * radius / 3, 0, t + d["clock_foot"] * 0.83),
            (1.3, 1.9, d["clock_foot"] * 1.66),
            green,
            0.12,
        )
        for sign in (-1, 1)
    ]
    for hour in range(12):
        angle = hour * pi / 6
        mark = box(
            "Hour tick",
            (x + 0.72 * radius * sin(angle), dial_y - 0.04, clock_z + 0.72 * radius * cos(angle)),
            (0.13, 0.02, 0.45),
            ink,
            0.01,
        )
        mark.rotation_euler.y = angle
    for angle, reach in ((pi / 3, 0.54), (-pi / 3, 0.73)):
        hand = box(
            "Clock hand",
            (x + radius * reach / 2 * sin(angle), dial_y - 0.06, clock_z + radius * reach / 2 * cos(angle)),
            (0.22, 0.04, radius * reach),
            ink,
            0.04,
        )
        hand.rotation_euler.y = angle
    _disc("Hand pivot", (x, dial_y - 0.09, clock_z), 0.23, 0.08, green)

    bpy.context.view_layer.update()
    top = max(mesh_bounds(part)[2][1] for part in body)
    casing_parts = [casing, dial, *feet]
    clock_top = max(mesh_bounds(part)[2][1] for part in casing_parts)
    towel_top = max(mesh_bounds(part)[2][1] for part in textile)
    lid_side_clearance = min(
        mesh_bounds(lid[1])[1][1] - mesh_bounds(lid[1])[1][0], mesh_bounds(lid[2])[0][1] - mesh_bounds(lid[2])[0][0]
    )
    # Towel parts alternate long and short, the front and left walls first and the innermost fold last.
    clock_to_liner_x = mesh_bounds(textile[-1])[0][0] - mesh_bounds(casing)[0][1]
    clock_to_liner_y = mesh_bounds(dial)[1][0] - mesh_bounds(textile[6])[1][1]
    lid_open_width = mesh_bounds(lid[4])[0][0] - mesh_bounds(lid[2])[0][1]
    lid_open_depth = mesh_bounds(lid[3])[1][0] - mesh_bounds(lid[1])[1][1]
    lid_gap = min(lid_open_width - width, lid_open_depth - depth) / 2
    if not isclose(lid_gap, clear, abs_tol=0.005) or not isclose(lid_side_clearance, t, abs_tol=0.005):
        raise ValueError("The lid must seat around the same box in both covered trials")
    if min(top - clock_top, top - towel_top, clock_to_liner_x, clock_to_liner_y) <= 0:
        raise ValueError("The lid and towel must both stay clear of the clock")
    if any(not isclose(mesh_bounds(foot)[2][0], t, abs_tol=0.005) for foot in feet):
        raise ValueError("The clock feet must rest on the bare box floor")
    print(f"Quiet box fit: {needed:.2f} cm of towel runs around the walls")
    print(f"Quiet box fit: lid clears clock by {top - clock_top:.2f} cm and liner by {top - towel_top:.2f} cm")
    print(f"Quiet box fit: {min(clock_to_liner_x, clock_to_liner_y):.2f} cm minimum horizontal clock clearance")
    print(f"Quiet box fit: {lid_gap:.2f} cm lid clearance each side, {skirt - t:.2f} cm skirt overlap")

    print(f"Quiet box fit: {edge - (x + width / 2):.2f} cm from the box wall to the listener at the table edge")

    # The ruler touches the box wall and ends where the listener's ear belongs.
    yellow = material("Yellow wooden ruler", (0.86, 0.55, 0.12), (1, 1, 1), 0.01)
    box("Ruler", (edge - gap / 2, 1, 0.15), (gap, 3, 0.3), yellow, 0.04)
    for mark in range(1, int(gap)):
        long = 1.6 if mark % 5 == 0 else 0.9
        box("Ruler mark", (edge - gap + mark, 2.5 - long / 2, 0.31), (0.12, long, 0.02), ink, 0.005)
    box("Tabletop", (edge - 70, 0, -0.5), (140, 140, 1), table, 0.06)
    light((-30, -25, 52), (0, 0, 4), 6400, 36)
    light((25, 23, 42), (0, 0, 3), 4100, 32)
