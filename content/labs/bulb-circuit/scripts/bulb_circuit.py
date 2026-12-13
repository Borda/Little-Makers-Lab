"""Arrange a single cell, two leads and a miniature lamp on the workbench.

Purpose: Let a child match each lead in the paper diagrams to a separate contact on the lamp holder.
Scope: Use representative kit dimensions in centimetres from out/geometry.json. Check the seated AA and
    the two removable connectors in all three trials. The plugs meet flat terminals in this simplified
    model. It does not simulate electricity, brightness, heat, internal wiring or the spring contacts.
Usage: Run make model bulb-circuit or make render bulb-circuit from the repository root.
Outputs: Report the measured gaps and leave the fully connected assembly in the shared Blender scene.
Failure: Raise ValueError on an invalid fit before the scene can be saved.
Used by: tools/studio.py for the illustrated card and chapter opening.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _round_part(name, center, radius, length, finish, *, horizontal=False):
    """Turn a cylinder onto the cell axis or leave it upright for the lamp socket."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=length, location=center, rotation=(0, pi / 2 if horizontal else 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.026, length / 4)
    bevel.segments = 4
    return obj


def _extent(obj, axis):
    """Measure an evaluated mesh along one world axis in centimetres."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    coords = [(mesh.matrix_world @ vertex.co)[axis] for vertex in mesh.data.vertices]
    return min(coords), max(coords)


def _check(name, actual, expected):
    """Allow for Blender's single-precision coordinates."""
    if not isclose(actual, expected, abs_tol=0.00001):
        raise ValueError(f"{name}: measured {actual:g} cm, expected {expected:g} cm")


def _holder(d, dark, nickel, gold):
    """Seat the jacket and end cap of one AA between opposed contact blocks."""
    length, depth, y = d["holder_length"], d["holder_depth"], d["holder_y"]
    radius, span = d["cell_diameter"] / 2, d["cell_length"]
    if length <= span + 0.4 or depth <= 2 * radius + 0.3:
        raise ValueError("AA must fit inside the holder walls")
    floor = box("Tray", (0, y, 0.1), (length, depth, 0.2), dark, 0.08)
    z = 0.2 + radius
    teal = material("Teal jacket", (0.008, 0.34, 0.42), (10, 10, 10), 0.002, 0.3)
    white = material("Printed marks", (0.98, 0.98, 0.94), (8, 8, 8), 0)
    cell = _round_part("Cell", (-0.08, y, z), radius, span - 0.16, teal, horizontal=True)
    button = _round_part("Positive button", (span / 2 - 0.08, y, z), 0.25, 0.16, nickel, horizontal=True)
    _round_part("Gold band", (span / 2 - 1.0, y, z), radius + 0.004, 0.16, gold, horizontal=True)
    _check("AA length", _extent(button, 0)[1] - _extent(cell, 0)[0], span)
    _check("Cell rests on tray", _extent(cell, 2)[0], _extent(floor, 2)[1])
    for side in (-1, 1):
        box("Lip", (0, y + side * (depth - 0.15) / 2, 0.44), (length, 0.15, 0.48), dark, 0.05)
        box("End wall", (side * (length / 2 - 0.1), y, 0.85), (0.2, depth, 1.3), dark, 0.06)
        width = (length - span) / 2 - 0.2
        pad = box("Contact", (side * (span + width) / 2, y, z), (width, 0.8, 0.85), nickel, 0.025)
        _check("AA contact", _extent(pad, 0)[side < 0], _extent(button if side > 0 else cell, 0)[side > 0])
        box("Polarity", (side * 1.87, y, z + radius), (0.43, 0.09, 0.012), white, 0.004)
    box("Positive mark", (1.87, y, z + radius - 0.015), (0.09, 0.43, 0.045), white, 0.004)


def _lamp(d, nickel, gold):
    """Mount a frosted miniature bulb between the two side terminals."""
    y = d["socket_y"]
    base = material("Orange enamel", (0.94, 0.22, 0.025), (12, 12, 12), 0.002, 0.32)
    porcelain = material("Ceramic", (0.92, 0.86, 0.71), (8, 8, 8), 0.001, 0.26)
    glass = material("Frosted glass", (1, 0.87, 0.55), (20, 20, 20), 0.001, 0.19)
    shader = glass.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (1, 0.64, 0.12, 1)
    shader.inputs["Emission Strength"].default_value = 1.9
    box("Lamp base", (0, y, 0.21), (d["contact_spacing"] + 0.6, 2.45, 0.42), base, 0.15)
    for z, radius, height, finish in [
        (0.53, 1.06, 0.22, porcelain),
        (0.92, 0.83, 0.56, porcelain),
        (1.23, 0.74, 0.12, gold),
        (1.48, 0.54, 0.4, nickel),
        (1.86, 0.53, 0.4, glass),
    ]:
        _round_part("Bulb socket", (0, y, z), radius, height, finish)
    for z in (1.35, 1.47, 1.59):
        _round_part("Thread", (0, y, z), 0.59, 0.07, nickel)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.91, location=(0, y, 2.7))
    globe = bpy.context.object
    globe.name = "Lamp globe"
    globe.data.materials.append(glass)
    bpy.ops.object.shade_smooth()


def _lead(d, side, x, finish):
    """Curve the insulated wire from the holder end to the seated connector."""
    start = d["holder_length"] / 2
    front, back = d["holder_y"], d["socket_y"]
    curve = bpy.data.curves.new("Insulation", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["wire_radius"]
    curve.bevel_resolution = 5
    line = curve.splines.new("BEZIER")
    line.bezier_points.add(4)
    points = [(start, front, 0.83), (5, front, 0.35), (5.9, (front + back) / 2, 0.12), (5, back, 0.35), (x, back, 0.8)]
    for point, (px, py, pz) in zip(line.bezier_points, points):
        point.co = (side * px, py, pz)
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Lead", curve))


def assemble() -> None:
    """Check the three connector arrangements and retain the complete circuit."""
    d = dimensions()
    dark = material("Black ABS", (0.022, 0.032, 0.048), (9, 9, 9), 0.003, 0.38)
    red = material("Red PVC", (0.78, 0.018, 0.012), (9, 9, 9), 0.003, 0.36)
    nickel = material("Nickel", (0.65, 0.72, 0.74), (14, 14, 14), 0.001, 0.21)
    gold = material("Brass", (0.97, 0.58, 0.14), (15, 15, 15), 0.001, 0.24)
    for metal in (nickel, gold):
        metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.87
    _holder(d, dark, nickel, gold)
    _lamp(d, nickel, gold)
    x, y = d["contact_spacing"] / 2, d["socket_y"]
    radius, gap = d["contact_radius"], d["open_gap"]
    if x <= 1.06 + radius or gap <= 0 or y - d["holder_y"] <= 1.225 + d["holder_depth"] / 2:
        raise ValueError("Keep the socket, terminals, open plugs and battery holder separate")
    connections = []
    for side, color in [(-1, dark), (1, red)]:
        terminal = box("Terminal", (side * x, y, 0.8), (2 * radius, 0.7, 0.76), nickel, 0.06)
        _round_part("Cap", (side * x, y, 1.24), 0.27, 0.12, gold)
        tip = _round_part(
            "Plug tip", (side * (x + radius + 0.25), y, 0.8), d["plug_radius"], 0.5, gold, horizontal=True
        )
        _round_part("Grip", (side * (x + radius + 0.95), y, 0.8), 0.37, 0.9, color, horizontal=True)
        _lead(d, side, x + radius + 1.4, color)
        connections.append((side, terminal, tip))

    # Slide the two metal tips along their axes. Only these contact faces determine the gap.
    for name, offsets in [("Left only", (0, gap)), ("Right only", (gap, 0)), ("Both", (0, 0))]:
        for (side, terminal, tip), offset in zip(connections, offsets):
            tip.location.x = side * (x + radius + 0.25 + offset)
            face = _extent(terminal, 0)[side > 0]
            edge = _extent(tip, 0)[side < 0]
            _check(name, side * (edge - face), offset)
            for axis in (1, 2):
                _check("Plug centred", sum(_extent(tip, axis)) / 2, sum(_extent(terminal, axis)) / 2)
        print(f"{name}: checked left and right gaps {offsets} cm")

    stone = material("Cool porcelain", (0.45, 0.65, 0.75), (5, 5, 5), 0.004)
    box("Table", (0, 0, -1), (100, 100, 2), stone, 0.1)
    light((-8, -8, 14), Vector((0, 0, 1)), 2200, 9)
    light((10, 4, 9), Vector((0, 0, 1)), 1100, 8)
