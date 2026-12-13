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
from studio import box, dimensions, light, material


def _bounds(obj: bpy.types.Object) -> list[tuple[float, float]]:
    """Measure finished mesh bounds in world coordinates after modifiers."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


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


def assemble() -> None:
    """Expose the fitted towel and clock while keeping the matching lid in view."""
    d = dimensions()
    width, depth, height = d["box"]
    t, clear, skirt = d["card"], d["lid_clearance"], d["lid_skirt"]
    liner, liner_height = d["liner_thickness"], d["liner_height"]
    inner_w, inner_d = width - 2 * t, depth - 2 * t
    radius = d["clock_diameter"] / 2
    casing_depth = d["clock_depth"]
    x = -width / 2 - 1
    clock_z = t + d["clock_foot"] + radius
    needed = 2 * (inner_w + inner_d - 2 * liner)
    towel_width, towel_length = d["towel"]
    if needed > towel_length or towel_width < 4 * liner_height:
        raise ValueError(f"Towel needs {needed:.2f} cm of length and room for four layers")

    kraft = material("Brown box board", (0.50, 0.27, 0.11), (0.6, 2, 0.9), 0.033)
    lid_ink = material("Painted card", (0.59, 0.18, 0.09), (0.8, 1.5, 1), 0.025)
    mint = material("Turquoise terry towel", (0.08, 0.48, 0.41), (4, 4, 4), 0.09)
    green = material("Clock enamel", (0.11, 0.29, 0.25), (2, 2, 2), 0.009, 0.34)
    white = material("Clock dial", (0.95, 0.89, 0.74), (3, 3, 3), 0.003)
    ink = material("Clock markings", (0.03, 0.06, 0.06), (3, 3, 3), 0.002)
    table = material("Pale blue tabletop", (0.37, 0.54, 0.65), (0.2, 1, 1), 0.038)

    body = _tray("Shoebox", (x, 0, 0), (width, depth, height), t, kraft)
    cap_w, cap_d = width + 2 * (clear + t), depth + 2 * (clear + t)
    # First measure the upside-down lid on the tabletop. Its local dimensions also describe the closed fit.
    lid = _tray("Lid", (-x, 0, 0), (cap_w, cap_d, skirt), t, lid_ink)
    textile = []
    for sign in (-1, 1):
        textile.append(
            box(
                "Long towel fold",
                (x, sign * (inner_d - liner) / 2, t + liner_height / 2),
                (inner_w, liner, liner_height),
                mint,
                0.23,
            )
        )
        textile.append(
            box(
                "Short towel fold",
                (x + sign * (inner_w - liner) / 2, 0, t + liner_height / 2),
                (liner, inner_d - 2 * liner, liner_height),
                mint,
                0.23,
            )
        )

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
    top = max(_bounds(part)[2][1] for part in body)
    casing_parts = [casing, dial, *feet]
    clock_top = max(_bounds(part)[2][1] for part in casing_parts)
    towel_top = max(_bounds(part)[2][1] for part in textile)
    lid_side_clearance = min(
        _bounds(lid[1])[1][1] - _bounds(lid[1])[1][0], _bounds(lid[2])[0][1] - _bounds(lid[2])[0][0]
    )
    clock_to_liner_x = _bounds(textile[3])[0][0] - _bounds(casing)[0][1]
    clock_to_liner_y = _bounds(dial)[1][0] - _bounds(textile[0])[1][1]
    lid_open_width = _bounds(lid[4])[0][0] - _bounds(lid[2])[0][1]
    lid_open_depth = _bounds(lid[3])[1][0] - _bounds(lid[1])[1][1]
    lid_gap = min(lid_open_width - width, lid_open_depth - depth) / 2
    if not isclose(lid_gap, clear, abs_tol=0.005) or not isclose(lid_side_clearance, t, abs_tol=0.005):
        raise ValueError("The lid must seat around the same box in both covered trials")
    if min(top - clock_top, top - towel_top, clock_to_liner_x, clock_to_liner_y) <= 0:
        raise ValueError("The lid and towel must both stay clear of the clock")
    if any(not isclose(_bounds(foot)[2][0], t, abs_tol=0.005) for foot in feet):
        raise ValueError("The clock feet must rest on the bare box floor")
    print(f"Quiet box fit: {needed:.2f} cm of towel runs around the walls")
    print(f"Quiet box fit: lid clears clock by {top - clock_top:.2f} cm and liner by {top - towel_top:.2f} cm")
    print(f"Quiet box fit: {min(clock_to_liner_x, clock_to_liner_y):.2f} cm minimum horizontal clock clearance")
    print(f"Quiet box fit: {lid_gap:.2f} cm lid clearance each side, {skirt - t:.2f} cm skirt overlap")

    box("Tabletop", (0, 0, -0.5), (140, 140, 1), table, 0.06)
    light((-30, -25, 52), (0, 0, 4), 6400, 36)
    light((25, 23, 42), (0, 0, 3), 4100, 32)
