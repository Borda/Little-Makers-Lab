"""Build the spoon tester with the reference sample between two clips.

Purpose: Show where the dry sample closes the gap in a circuit with a single AA and a
    miniature lamp. Use the same positions of the source, lamp and clips for all three trials.
Scope: Read representative centimetre dimensions from the studio input. Test the fit of the cell
    and the contact pads at both sample positions. The outer sizes of the two spoons are shared
    for the contact check. Only the metal spoon appears in the saved scene.
Usage: Run make model conductivity-tester or make render conductivity-tester from the repository root.
Outputs: Log checked dimensions and leave the metal reference on a matte tabletop for the studio.
Failure: Raise ValueError if the cell, handle or clips cannot fit their checked positions.
Used by: tools/studio.py for standalone and chapter illustrations.
"""

from math import isclose

import bpy
from geometry import beveled_cylinder, insulated_lead, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the AA fit and sample contact placement before posing the metal trial."""
    d = dimensions()
    dark = material("Dark ABS", (0.023, 0.036, 0.052), (14, 14, 14), 0.004)
    teal = material("AA jacket", (0.01, 0.35, 0.45), (15, 15, 15), 0.002, 0.35)
    orange = material("Socket orange", (0.86, 0.19, 0.027), (14, 14, 14), 0.002)
    red = material("Warm red insulation", (0.74, 0.028, 0.026), (15, 15, 15), 0.002)
    ivory = material("Polarity and ceramic", (0.89, 0.86, 0.72), (15, 15, 15), 0.0)
    nickel = material("Brushed steel", (0.63, 0.69, 0.72), (38, 38, 38), 0.001, 0.31)
    nickel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.72
    glow = material("Frosted glass", (1.0, 0.75, 0.27), (15, 15, 15), 0.001, 0.23)
    shader = glow.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (1, 0.56, 0.12, 1)
    shader.inputs["Emission Strength"].default_value = 0.85
    bench = material("Matte blue worktop", (0.20, 0.43, 0.57), (12, 12, 12), 0.005)

    cell_length = d["cell_length"]
    radius, y = d["cell_diameter"] / 2, d["holder_y"]
    tray = box("Fused holder tray", (0, y, 0.1), (d["holder_length"], d["holder_depth"], 0.2), dark, 0.08)
    cell = beveled_cylinder("AA jacket", (-0.08, y, radius + 0.2), radius, cell_length - 0.16, teal, horizontal=True)
    button = beveled_cylinder(
        "AA positive", (cell_length / 2 - 0.08, y, radius + 0.2), 0.25, 0.16, nickel, horizontal=True
    )
    measured_length = mesh_extent(button, 0)[1] - mesh_extent(cell, 0)[0]
    if not isclose(measured_length, cell_length, abs_tol=0.00001):
        raise ValueError(f"AA length measured {measured_length:g} cm")
    if not isclose(mesh_extent(cell, 2)[0], mesh_extent(tray, 2)[1], abs_tol=0.00001):
        raise ValueError("Seat the AA on the holder floor")
    for side in (-1, 1):
        half_width = d["holder_depth"] / 2
        box("Holder lip", (0, y + side * (half_width - 0.08), 0.40), (d["holder_length"], 0.16, 0.48), dark, 0.06)
        width = (d["holder_length"] - cell_length) / 2
        pad = box("AA end contact", (side * (cell_length + width) / 2, y, 0.8), (width, 0.8, 0.82), nickel, 0.022)
        terminal_face = mesh_extent(pad, 0)[side < 0]
        cell_face = mesh_extent(button if side > 0 else cell, 0)[side > 0]
        if not isclose(terminal_face, cell_face, abs_tol=0.00001) or half_width - 0.16 <= radius:
            raise ValueError("AA must clear the tray walls and touch both end contacts")
        box("Polarity bar", (side * 1.77, y, 0.2 + 2 * radius), (0.33, 0.06, 0.018), ivory, 0.008)
    box("Positive mark", (1.77, y, 0.2 + 2 * radius - 0.014), (0.06, 0.33, 0.035), ivory, 0.008)

    x, y = d["socket_x"], d["socket_y"]
    half_centre = d["terminal_spacing"] / 2
    box("Lamp base", (x, y, 0.23), (2 * half_centre + 0.55, 2.26, 0.46), orange, 0.14)
    for side in (-1, 1):
        beveled_cylinder("Lamp contact", (x + side * half_centre, y, 0.52), 0.26, 0.35, nickel)
    beveled_cylinder("Ceramic socket", (x, y, 0.66), 0.73, 0.47, ivory)
    beveled_cylinder("Bulb collar", (x, y, 1.00), 0.53, 0.24, nickel)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.79, location=(x, y, 1.71))
    bpy.context.object.name = "Lit bulb illustration"
    bpy.context.object.data.materials.append(glow)
    bpy.ops.object.shade_smooth()

    length, handle_length = d["spoon_length"], d["handle_length"]
    spoon_y = -0.92
    handle = box(
        "Spoon handle",
        ((handle_length - length) / 2, spoon_y, 0.32),
        (handle_length, d["handle_width"], 0.18),
        nickel,
        0.08,
    )
    bowl_length = length - handle_length
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(length / 2 - bowl_length / 2, spoon_y, 0.30))
    bowl = bpy.context.object
    bowl.name = "Spoon bowl"
    bowl.scale = (bowl_length / 2 + 0.1, d["bowl_width"] / 2, 0.25)
    bowl.data.materials.append(nickel)
    bpy.ops.object.shade_smooth()

    left, right = -d["clip_spacing"] / 2 - 1.7, d["clip_spacing"] / 2 - 1.7
    pads = []
    for clip_x, finish in [(left, dark), (right, red)]:
        pad = box("Clip jaw", (clip_x, spoon_y, 0.53), (0.54, 0.64, 0.24), nickel, 0.05)
        # Both spoon variants use the same contact envelope. The empty trial removes the sample.
        if not all(
            mesh_extent(handle, axis)[0]
            < mesh_extent(pad, axis)[0]
            < mesh_extent(pad, axis)[1]
            < mesh_extent(handle, axis)[1]
            for axis in (0, 1)
        ) or not isclose(mesh_extent(pad, 2)[0], mesh_extent(handle, 2)[1], abs_tol=0.00001):
            raise ValueError("Each metal or plastic handle must seat under both jaws")
        box("Insulated clip body", (clip_x, spoon_y + 0.74, 0.58), (0.66, 1.18, 0.52), finish, 0.11)
        pads.append(pad)
    if mesh_extent(pads[0], 0)[1] >= mesh_extent(pads[1], 0)[0]:
        raise ValueError("The empty gap must leave the clip jaws apart")

    insulated_lead(
        "AA positive to lamp",
        [
            (3, d["holder_y"], 0.75),
            (5, -4.7, 0.2),
            (7.4, -2.6, 0.2),
            (7.0, 2.7, 0.2),
            (0, 3.1, 0.2),
            (x + half_centre, y, 0.6),
        ],
        red,
    )
    insulated_lead(
        "Lamp to left clip",
        [(x - half_centre, y, 0.6), (-6.5, 0.15, 0.18), (-5.5, 0.3, 0.16), (left, spoon_y + 1.32, 0.58)],
        dark,
    )
    insulated_lead(
        "Right clip to AA negative",
        [
            (right, spoon_y + 1.32, 0.58),
            (2.1, 0.66, 0.35),
            (1.6, -2.0, 0.2),
            (-4.2, -2.25, 0.2),
            (-4.7, -3.4, 0.2),
            (-3, d["holder_y"], 0.75),
        ],
        red,
    )

    print(
        f"AA {measured_length:.2f} × {d['cell_diameter']:.2f} cm seated. Metal and plastic contact envelope {d['handle_width']:.2f} cm wide."
    )
    print(f"Clip centres {right - left:.2f} cm apart. The empty reference leaves the pads apart.")
    box("Worktop", (0, 0, -1), (100, 100, 2), bench, 0.10)
    light((-8, -8, 16), Vector((0, 0, 0)), 2500, 10)
    light((10, 4, 11), Vector((0, 0, 0)), 1550, 8)
