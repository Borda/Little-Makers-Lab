"""Arrange two removable lamps in one loop on a single-AA classroom kit.

Purpose: Let the reader match the two lamp symbols to separate sockets on one unbranched path.
Scope: Read representative centimetre dimensions from the studio input. Check cell fit,
    separate socket bases, bulb shell clearance and the centre-contact lifts for all trials.
    Check that the paper path and its bulbs fit an A4 sheet.
    The model illustrates how removing either lamp leaves a physical interruption.
Usage: Run make model series-bulbs or make render series-bulbs from the repository root.
Outputs: Log checked cell and lamp measurements and save the complete circuit pose for the studio.
Failure: Raise ValueError when the source or either removable lamp fails its fit check.
Used by: tools/studio.py for standalone and chapter illustrations.
"""

from math import isclose

import bpy
from geometry import beveled_cylinder, insulated_lead, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def _holder(d, dark, nickel, teal, white):
    """Fit the single AA to the tray and connect its two opposed contacts."""
    y = d["holder_y"]
    span, radius = d["cell_length"], d["cell_diameter"] / 2
    floor = box("Fused holder tray", (0, y, 0.1), (d["holder_length"], d["holder_depth"], 0.2), dark, 0.07)
    jacket = beveled_cylinder("AA jacket", (-0.08, y, radius + 0.2), radius, span - 0.16, teal, horizontal=True)
    button = beveled_cylinder(
        "AA positive button", (span / 2 - 0.08, y, radius + 0.2), 0.25, 0.16, nickel, horizontal=True
    )
    if not isclose(mesh_extent(jacket, 2)[0], mesh_extent(floor, 2)[1], abs_tol=0.00001):
        raise ValueError("Seat the AA on the tray")
    for side in (-1, 1):
        half_depth = d["holder_depth"] / 2
        box("Holder wall", (0, y + side * (half_depth - 0.07), 0.37), (d["holder_length"], 0.14, 0.45), dark, 0.045)
        width = (d["holder_length"] - span) / 2
        if width <= 0 or half_depth - 0.14 <= radius:
            raise ValueError("Leave space for the AA holder walls")
        terminal = box("Holder terminal", (side * (span + width) / 2, y, 0.8), (width, 0.72, 0.79), nickel, 0.026)
        if not isclose(
            mesh_extent(terminal, 0)[side < 0],
            mesh_extent(button if side > 0 else jacket, 0)[side > 0],
            abs_tol=0.00001,
        ):
            raise ValueError("Seat the AA against both terminal faces")
    length = mesh_extent(button, 0)[1] - mesh_extent(jacket, 0)[0]
    diameter = mesh_extent(jacket, 2)[1] - mesh_extent(jacket, 2)[0]
    print(f"AA envelope {length:.2f} × {diameter:.2f} cm seated.")
    rest = d["loose_cell_y"]
    if rest - radius <= y + d["holder_depth"] / 2 or rest + radius >= d["socket_y"] - 1.13:
        raise ValueError("Leave the loose AA clear of its holder and the sockets")
    for part in (jacket, button):
        part.location.y += rest - y
        part.location.z -= 0.2
    for mark_y, z in ((y, 0.2), (rest, 2 * radius)):
        for side in (-1, 1):
            box("Polarity bar", (side * 1.7, mark_y, z), (0.32, 0.06, 0.018), white, 0.005)
        box("Positive mark", (1.7, mark_y, z), (0.06, 0.32, 0.032), white, 0.005)


def _lamp(d, center, orange, ivory, nickel, glass):
    """Build a socket with an open bore and a movable five-part bulb."""
    x, y = center
    half_space = d["terminal_spacing"] / 2
    contact_z, bore_radius = d["centre_contact_height"], d["socket_bore_radius"]
    base = box("Socket base", (x, y, 0.23), (2 * half_space + 0.58, 2.26, 0.46), orange, 0.13)
    for side in (-1, 1):
        beveled_cylinder("Lead terminal", (x + side * half_space, y, 0.55), 0.27, 0.37, nickel)
    contact = beveled_cylinder("Socket centre contact", (x, y, contact_z - 0.07), 0.21, 0.14, nickel)
    bpy.ops.mesh.primitive_torus_add(location=(x, y, 0.82), major_radius=bore_radius + 0.13, minor_radius=0.13)
    rim = bpy.context.object
    rim.name = "Ceramic socket rim"
    rim.data.materials.append(ivory)
    tip = beveled_cylinder("Bulb centre contact", (x, y, contact_z + 0.07), 0.17, 0.14, nickel)
    shell = beveled_cylinder("Screw shell", (x, y, contact_z + 0.33), d["bulb_shell_radius"], 0.39, nickel)
    collar = beveled_cylinder("Bulb flange", (x, y, contact_z + 0.62), 0.67, 0.18, nickel)
    neck = beveled_cylinder("Glass neck", (x, y, contact_z + 0.86), 0.48, 0.35, glass)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.81, location=(x, y, contact_z + 1.49))
    globe = bpy.context.object
    globe.name = "Frosted bulb"
    globe.data.materials.append(glass)
    bpy.ops.object.shade_smooth()
    measured_shell = (mesh_extent(shell, 0)[1] - mesh_extent(shell, 0)[0]) / 2
    measured_bore = min(vertex.co.xy.length for vertex in rim.data.vertices)
    if measured_shell >= measured_bore:
        raise ValueError("The lamp shell must clear the bore")
    return base, contact, (tip, shell, collar, neck, globe)


def _paper_path(d):
    """Check that both paper bulbs fill their gaps and that each path fits on a landscape A4 sheet."""
    piece, width, height, margin = (d[f"paper_{key}"] for key in ("bulb", "path_width", "path_height", "margin"))
    if not isclose(5 * piece, width) or not isclose(3 * piece + 4 * d["paper_third_line"], width):
        raise ValueError("Lines and gaps must add up to the width of the paper path")
    if margin + width > 29.7 or margin + height > 21 or d["paper_battery"] >= width:
        raise ValueError("The paper path must fit on A4")
    print(f"Paper path {width:.1f} × {height:.1f} cm with {piece:.1f} cm gaps fits on A4.")


def assemble() -> None:
    """Check all three socket states and retain the complete loop for rendering."""
    d = dimensions()
    _paper_path(d)
    dark = material("Dark ABS", (0.024, 0.041, 0.056), (14, 14, 14), 0.004)
    teal = material("Teal AA jacket", (0.035, 0.36, 0.41), (15, 15, 15), 0.002)
    red = material("Red insulated lead", (0.73, 0.025, 0.022), (15, 15, 15), 0.002)
    amber = material("Amber insulated link", (0.85, 0.42, 0.079), (15, 15, 15), 0.002)
    orange = material("Orange socket base", (0.85, 0.20, 0.032), (14, 14, 14), 0.002)
    ivory = material("Ivory ceramic and marks", (0.93, 0.88, 0.73), (16, 16, 16), 0.001)
    nickel = material("Brushed nickel", (0.61, 0.68, 0.73), (26, 26, 26), 0.002, 0.32)
    nickel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.74
    glass = material("Warm frosted glass", (0.97, 0.78, 0.42), (16, 16, 16), 0.001, 0.25)
    bench = material("Matte slate blue", (0.21, 0.38, 0.53), (12, 12, 12), 0.006)
    _holder(d, dark, nickel, teal, ivory)

    half_spacing, y = d["socket_spacing"] / 2, d["socket_y"]
    assemblies = [_lamp(d, (side * half_spacing, y), orange, ivory, nickel, glass) for side in (-1, 1)]
    if mesh_extent(assemblies[0][0], 0)[1] >= mesh_extent(assemblies[1][0], 0)[0]:
        raise ValueError("Leave clearance between socket bases")
    measurements = []
    for trial, shifts in [("A", (0, 0)), ("B", (d["unseated_lift"], 0)), ("C", (0, d["unseated_lift"]))]:
        measured = []
        for (_, socket, parts), shift in zip(assemblies, shifts):
            for part in parts:
                part.location.z += shift
            bpy.context.view_layer.update()
            gap = mesh_extent(parts[0], 2)[0] - mesh_extent(socket, 2)[1]
            if not isclose(gap, shift, abs_tol=0.00001):
                raise ValueError(f"{trial}: unexpected centre contact gap {gap:g} cm")
            if shift and mesh_extent(parts[0], 2)[0] <= 0.95:
                raise ValueError("The lifted lamp remains inside the socket")
            measured.append(gap)
            for part in parts:
                part.location.z -= shift
        measurements.append(f"{trial} {measured[0]:.2f}/{measured[1]:.2f}")
    print(f"Socket centres {half_spacing * 2:.2f} cm apart. Gaps left/right (cm): {'; '.join(measurements)}.")

    outer = half_spacing + d["terminal_spacing"] / 2
    inner = half_spacing - d["terminal_spacing"] / 2
    front = d["holder_y"]
    insulated_lead(
        "AA positive to right socket",
        [(3, front, 0.8), (5.6, -4.4, 0.22), (7.2, -2.05, 0.2), (7.1, 0.5, 0.2), (outer, y, 0.62)],
        red,
    )
    insulated_lead(
        "Right socket to left socket", [(inner, y, 0.62), (0.95, 2.7, 0.2), (-0.95, 2.7, 0.2), (-inner, y, 0.62)], amber
    )
    insulated_lead(
        "Left socket to AA negative",
        [(-outer, y, 0.62), (-7.1, 0.5, 0.2), (-7.2, -2.05, 0.2), (-5.6, -4.4, 0.22), (-3, front, 0.8)],
        dark,
    )
    box("Worktop", (0, 0, -1), (100, 100, 2), bench, 0.1)
    light((-8, -8, 16), Vector((0, 0, 0)), 2750, 10)
    light((10, 4, 11), Vector((0, 0, 0)), 1400, 8)
