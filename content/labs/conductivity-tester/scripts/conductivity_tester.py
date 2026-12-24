"""Build the spoon tester with an open gap and two spoons waiting beside it.

Purpose: Show the circuit before the first trial. The AA lies beside its empty holder, the bulb is
    dark and either spoon can close the gap between the two free clips.
Scope: Read representative centimetre dimensions from the studio input. Test the fit of the cell
    in its holder and of each handle under both clips before laying the parts out for the opening.
Usage: Run make model conductivity-tester or make render conductivity-tester from the repository root.
Outputs: Log checked dimensions and leave the open circuit on a matte tabletop for the studio.
Failure: Raise ValueError if the cell, handles or clips cannot fit their checked positions.
Used by: tools/studio.py for standalone and chapter illustrations.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from geometry import beveled_cylinder, insulated_lead, mesh_extent, mesh_object
from studio import box, dimensions, light, material


def spoon_strip(name: str, sections: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Skin a closed strip through cross-sections given as x, half width, rim height, hollow and thickness."""
    count = 25
    vertices = []
    for x, half, rim, hollow, thickness in sections:
        across = [2 * i / (count - 1) - 1 for i in range(count)]
        tops = [rim - hollow * (1 - v * v) for v in across]
        vertices += [(x, v * half, top) for v, top in zip(across, tops, strict=True)]
        vertices += [(x, v * half, top - thickness) for v, top in reversed(list(zip(across, tops, strict=True)))]
    ring = 2 * count
    faces: list = [
        (a + k, a + (k + 1) % ring, a + ring + (k + 1) % ring, a + ring + k)
        for a in range(0, ring * (len(sections) - 1), ring)
        for k in range(ring)
    ]
    faces += [tuple(range(ring)), tuple(range(ring * (len(sections) - 1), ring * len(sections)))]
    part = mesh_object(name, vertices, faces, finish)
    part.data.shade_smooth()
    part.data.set_sharp_from_angle(angle=0.7)
    return part


def lay_spoon(name: str, finish: bpy.types.Material, d: dict, y: float) -> tuple:
    """Lay a spoon with its flat handle over the gap and its bowl to the left.

    Return the handle and all parts.
    """
    end = d["clip_spacing"] / 2 + 3.1
    neck = 1.2
    start = end - d["handle_length"] + neck
    half, wide = d["handle_width"] / 2, d["bowl_width"] / 2
    reach = (d["spoon_length"] - d["handle_length"]) / 2
    tip = [(end - 0.4 + 0.4 * sin(a), half - 0.4 * (1 - cos(a)), 0.18, 0, 0.18) for a in (0, 0.4, 0.8, 1.2, 1.57)]
    handle = spoon_strip(f"{name} handle", [(start, half, 0.18, 0, 0.18), *tip], finish)
    # The neck widens smoothly into the elliptic bowl at the point where their slopes agree.
    centre, join = neck + reach, neck + 0.4 * reach
    u = (join - centre) / reach
    join_half = wide * sqrt(1 - u * u)
    slope = -wide * u / (reach * sqrt(1 - u * u)) * join
    sections = []
    for i in range(81):
        along = (neck + 2 * reach) * sin(pi / 2 * i / 80)
        t = min(1, along / join)
        u = (along - centre) / reach
        if along < join:
            width = half + (3 * t**2 - 2 * t**3) * (join_half - half) + (t**3 - t**2) * slope
        else:
            width = max(0.02, wide * sqrt(max(0, 1 - u * u)))
        lift = min(1, along / neck)
        sections.append(
            (start - along, width, 0.18 + 0.38 * lift**2 * (3 - 2 * lift), 0.42 * max(0, 1 - u * u), 0.18 - 0.04 * lift)
        )
    parts = [handle, spoon_strip(f"{name} bowl", sections, finish)]
    for part in parts:
        part.location.y = y
    return handle, parts


def place_clip(x: float, y: float, steel: bpy.types.Material, finish: bpy.types.Material, handles: list) -> None:
    """Check that the jaw seats on every handle, then rest the free clip on the table."""
    pad = box("Clip jaw", (x, y, 0.30), (0.5, 0.9, 0.24), steel, 0.05)
    for handle in handles:
        inside = all(
            mesh_extent(handle, axis)[0]
            < mesh_extent(pad, axis)[0]
            < mesh_extent(pad, axis)[1]
            < mesh_extent(handle, axis)[1]
            for axis in (0, 1)
        )
        if not inside or not isclose(mesh_extent(pad, 2)[0], mesh_extent(handle, 2)[1], abs_tol=0.00001):
            raise ValueError("Each metal or plastic handle must seat under both jaws")
    pad.location.z = 0.26
    box("Insulated clip body", (x, y + 1.45, 0.26), (0.76, 2.2, 0.52), finish, 0.16)


def seat_cell(d: dict, dark, teal, gold, ivory, nickel) -> tuple:
    """Check the AA between the end contacts of its holder.

    Return the cell parts and the length.
    """
    cell_length = d["cell_length"]
    radius, x, y = d["cell_diameter"] / 2, d["holder_x"], d["holder_y"]
    tray = box("Fused holder tray", (x, y, 0.1), (d["holder_length"], d["holder_depth"], 0.2), dark, 0.08)
    cell = beveled_cylinder("AA jacket", (x + 0.08, y, radius + 0.2), radius, cell_length - 0.16, teal, horizontal=True)
    band = beveled_cylinder("AA plus end", (x - 1.75, y, radius + 0.2), radius + 0.006, 1.2, gold, horizontal=True)
    button = beveled_cylinder(
        "AA positive", (x - cell_length / 2 + 0.08, y, radius + 0.2), 0.25, 0.16, nickel, horizontal=True
    )
    length = mesh_extent(cell, 0)[1] - mesh_extent(button, 0)[0]
    if not isclose(length, cell_length, abs_tol=0.00001):
        raise ValueError(f"AA length measured {length:g} cm")
    if not isclose(mesh_extent(cell, 2)[0], mesh_extent(tray, 2)[1], abs_tol=0.00001):
        raise ValueError("Seat the AA on the holder floor")
    half_width = d["holder_depth"] / 2
    for side in (-1, 1):
        box("Holder lip", (x, y + side * (half_width - 0.08), 0.40), (d["holder_length"], 0.16, 0.48), dark, 0.06)
        width = (d["holder_length"] - cell_length) / 2
        pad = box("AA end contact", (x + side * (cell_length + width) / 2, y, 0.6), (width, 0.8, 0.82), nickel, 0.022)
        terminal_face = mesh_extent(pad, 0)[side < 0]
        cell_face = mesh_extent(cell if side > 0 else button, 0)[side > 0]
        if not isclose(terminal_face, cell_face, abs_tol=0.00001) or half_width - 0.16 <= radius:
            raise ValueError("AA must clear the tray walls and touch both end contacts")
        box("Holder polarity bar", (x + side * 1.6, y, 0.21), (0.7, 0.14, 0.03), ivory, 0)
    box("Holder plus", (x - 1.6, y, 0.21), (0.14, 0.7, 0.03), ivory, 0)
    return (cell, band, button), length


def assemble() -> None:
    """Check the AA fit and the contact of both spoons, then pose the open gap before the trials."""
    d = dimensions()
    dark = material("Dark ABS", (0.06, 0.13, 0.18), (14, 14, 14), 0.004)
    lead = material("Dark insulation", (0.035, 0.09, 0.13), (15, 15, 15), 0.002)
    teal = material("Teal plastic", (0.02, 0.42, 0.38), (15, 15, 15), 0.002, 0.35)
    gold = material("Gold jacket", (0.92, 0.50, 0.05), (15, 15, 15), 0.002, 0.35)
    green = material("Green plastic", (0.16, 0.55, 0.22), (15, 15, 15), 0.001, 0.3)
    red = material("Warm red insulation", (0.74, 0.06, 0.03), (15, 15, 15), 0.002)
    ivory = material("Polarity and ceramic", (0.89, 0.86, 0.72), (15, 15, 15), 0.0)
    nickel = material("Brushed steel", (0.63, 0.69, 0.72), (38, 38, 38), 0.001, 0.31)
    nickel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.72
    glass = material("Clear bulb glass", (0.86, 0.93, 0.96), (15, 15, 15), 0.0, 0.12)
    bench = material("Light worktop", (0.80, 0.70, 0.56), (12, 12, 12), 0.005)

    cell_parts, measured_length = seat_cell(d, dark, teal, gold, ivory, nickel)
    x, y, half_centre = d["socket_x"], d["socket_y"], d["terminal_spacing"] / 2
    box("Lamp base", (x, y, 0.23), (2 * half_centre + 0.55, 2.0, 0.46), teal, 0.14)
    for side in (-1, 1):
        beveled_cylinder("Lamp contact", (x + side * half_centre, y, 0.52), 0.26, 0.35, gold)
    beveled_cylinder("Bulb collar", (x, y, 0.95), 0.62, 1.0, nickel)
    for z in (0.8, 1.05, 1.3):
        beveled_cylinder("Bulb thread", (x, y, z), 0.67, 0.1, nickel)
    beveled_cylinder("Bulb neck", (x, y, 1.55), 0.6, 0.35, glass)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.1, segments=64, ring_count=32, location=(x, y, 2.55))
    bpy.context.object.name = "Dark bulb"
    bpy.context.object.data.materials.append(glass)
    bpy.ops.object.shade_smooth()

    gap_y, half_gap = -1.0, d["clip_spacing"] / 2
    metal, metal_parts = lay_spoon("Metal spoon", nickel, d, gap_y)
    plastic, plastic_parts = lay_spoon("Plastic spoon", green, d, gap_y)
    for side in (-1, 1):
        place_clip(side * half_gap, gap_y, nickel, lead, [metal, plastic])
    # Every position above was checked in place. The opening shows the parts before the first trial.
    for part in metal_parts:
        part.location.y -= 2.6
    for part in plastic_parts:
        part.location.y -= 5.2
        part.rotation_euler.z = pi
    for part in cell_parts:
        part.rotation_euler = (pi / 2, 0, 0)
        part.location = (9.9, -4.2 - (part.location.x - d["holder_x"]), d["cell_diameter"] / 2)

    clip_end = gap_y + 2.5
    plus, minus = d["holder_x"] - 3, d["holder_x"] + 3
    insulated_lead(
        "Holder plus to lamp",
        [(plus, d["holder_y"], 0.6), (0.6, 3.3, 0.12), (-2.6, 3.5, 0.12), (x + half_centre, y, 0.72)],
        red,
    )
    insulated_lead(
        "Lamp to left clip",
        [
            (x - half_centre, y, 0.72),
            (-9.7, 2.3, 0.12),
            (-8.0, 1.2, 0.12),
            (-4.0, 1.9, 0.12),
            (-half_gap, clip_end, 0.26),
        ],
        lead,
    )
    insulated_lead(
        "Right clip to holder minus",
        [(half_gap, clip_end, 0.26), (4.0, 1.9, 0.12), (8.2, 1.2, 0.12), (9.9, 2.5, 0.12), (minus, d["holder_y"], 0.6)],
        lead,
    )

    print(f"AA {measured_length:.2f} × {d['cell_diameter']:.2f} cm fits its holder.")
    print(f"Clips {2 * half_gap:.2f} cm apart seat on both {d['handle_width']:.2f} cm handles.")
    box("Worktop", (0, 0, -1), (100, 100, 2), bench, 0.10)
    light((-8, -8, 16), (0, 0, 0), 2500, 10)
    light((10, 4, 11), (0, 0, 0), 1550, 8)
