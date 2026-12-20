"""Build the two-hole wheel and its gauge stand.

Purpose: Check the ideal rim clearances for both axle holes.
Scope: Model the assembled stand on a level table, in centimetres.
Usage: Run make model wheel-gauge-stand.
Outputs: Blender scene and minimum and maximum pointer clearances.
Failure: Raise if any input creates interference or unusable dimensions.
Used by: The lab's studio model and render commands.
"""

from math import pi

import bpy
from geometry import check_length, flat_disc, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def _axial(name: str, position: tuple, radius: float, length: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Place a cylindrical part along the axle direction."""
    result = flat_disc(name, position, radius, length, finish)
    result.rotation_euler.x = pi / 2
    return result


def _bore(part: bpy.types.Object, cutter: bpy.types.Object) -> None:
    """Remove the tool volume and leave a real opening in the part."""
    modifier = part.modifiers.new("Axle hole", "BOOLEAN")
    modifier.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def assemble() -> None:
    """Measure the two rotation ranges and assemble the centred setting."""
    d = dimensions()
    height, radius, offset = d["axle_height"], d["radius"], d["offset"]
    if not d["axle_radius"] < d["hole_radius"] or not 2 * d["hole_radius"] < offset < radius - d["hole_radius"]:
        raise ValueError("Both holes must be separate, inside the wheel and clear of the skewer")
    gap, depth, width = d["stand_gap"], d["box_depth"], d["box_width"]
    if d["axle_length"] <= gap + 2 * depth or gap <= d["board_thickness"] + 1:
        raise ValueError("The axle must span both supports and leave room for the wheel and collars")
    if min(height, d["box_height"] - height, width / 2) <= d["hole_radius"]:
        raise ValueError("Each support must contain its axle hole")

    kraft = material("Kraft boxes", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    card = material("Blue cardboard", (0.04, 0.33, 0.58), (9, 9, 24), 0.009)
    tape = material("Yellow tape", (0.82, 0.56, 0.04), (12, 12, 12), 0.003)
    wood = material("Bamboo", (0.67, 0.48, 0.23), (20, 1, 21), 0.005)
    wheel = _axial("Cardboard wheel", (0, 0, height), radius, d["board_thickness"], card)
    for x in (0, offset):
        _bore(wheel, _axial("Wheel punch", (x, 0, height), d["hole_radius"], 1, wood))
    pointer_x = d["pointer_x"]
    stand_top = height - 2
    box("Gauge support", (pointer_x + 2.5, 0, stand_top / 2), (4, 3.8, stand_top), kraft, 0.03)
    pointer = box("Cardboard pointer", (pointer_x + 0.3, 0, height - 1), (0.6, 0.22, 2), tape, 0)
    pointer_tip, _ = mesh_extent(pointer, 0)
    _, rim = mesh_extent(wheel, 0)
    centred_gap = pointer_tip - rim
    check_length("Centred wheel gap", centred_gap, pointer_x - radius)
    if centred_gap - offset <= 0:
        raise ValueError("The lowest offset rim must clear the pointer")
    print(f"Wheel gap A {centred_gap:.2f} cm; gap B {centred_gap - offset:.2f}–{centred_gap + offset:.2f} cm")

    for side in (-1, 1):
        y = side * (gap + depth) / 2
        support = box("Cardboard carton", (0, y, d["box_height"] / 2), (width, depth, d["box_height"]), kraft, 0.03)
        _bore(support, _axial("Carton punch", (0, y, height), d["hole_radius"], depth + 1, wood))
        _axial("Tape collar", (0, side * 0.42, height), 0.24, 0.38, tape)
        box("Anchor tape", (0, y, 0.015), (width + 1.4, 1.8, 0.03), tape, 0)
    _axial("Skewer", (0, 0, height), d["axle_radius"], d["axle_length"], wood)
    for side in (-1, 1):
        _axial("Covered end", (0, side * (d["axle_length"] / 2 - 0.2), height), 0.19, 0.4, tape)
    table = material("Pale tabletop", (0.70, 0.74, 0.76), (8, 8, 12), 0.008)
    box("Tabletop", (0, 0, -1), (100, 84, 2), table, 0.08)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 5)), power, 22)
