"""Build the standing card reader and check three rows from both faces of the card.

Purpose: Give the lab opening a dimensioned view of the glued reader, its base and the perforated card.
Scope: Read centimetres from the isolated lab's out/geometry.json. Construct the front with three windows, the notched
    back, two rails, the base and the card. Trace whole windows to confirm which holes line up at each stop.
Usage: Run make model punched-card or make render punched-card from the repository root.
Outputs: Populate the shared Blender scene and log the clear columns for every row and card position, then show one row.
Failure: Raise an error on inconsistent dimensions, a blocked window or an unexpected alignment.
Used by: Standalone lab proof and chapter cover preparation in the shared build workflow.
"""

from math import cos, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cut(part: bpy.types.Object, place: tuple[float, float], size: tuple[float, float]) -> None:
    """Remove a rectangle through the full thickness of an upright sheet."""
    cutter = box(
        "Aperture cutter", (place[0], part.location.y, place[1]), (size[0], 1, size[1]), part.data.materials[0], 0
    )
    bpy.context.view_layer.objects.active = part
    opening = part.modifiers.new("Square opening", "BOOLEAN")
    opening.operation = "DIFFERENCE"
    opening.object = cutter
    bpy.ops.object.modifier_apply(modifier=opening.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _clear(parts: list[bpy.types.Object], x: float, z: float) -> bool:
    """Send one horizontal ray from the child's side through all sheets."""
    for part in parts:
        inverse = part.matrix_world.inverted()
        origin = inverse @ Vector((x, -5, z))
        if part.ray_cast(origin, (inverse.to_3x3() @ Vector((0, 1, 0))).normalized())[0]:
            return False
    return True


def _check_sizes(d: dict) -> None:
    """Confirm that the card slides, stays held and never meets the notch or rails with a hole."""
    width, length, thickness = d["card"]
    plate, height, _ = d["plate"]
    rail, rail_length, rail_height = d["rail"]
    pitch, half = d["pitch"], d["hole_side"] / 2
    slot, tall = plate - 2 * rail, height - d["foot"]
    side = (slot - width) / 2
    if not (0 < side < 0.2 * d["hole_side"] and thickness < rail_height):
        raise ValueError("The slot must let the card slide and keep the holes in line")
    if rail_length != tall or tall != length - pitch:
        raise ValueError("Row 1 must reach the windows when the card stands on the base")
    if not (pitch + half + side < d["notch"][0] / 2 < width / 2 - side):
        raise ValueError("The notch must clear the outer holes and still hold the card")
    if d["base"][0] <= plate or d["base"][1] <= 2 * d["foot"] + rail_height:
        raise ValueError("The base must reach beyond the reader")
    print(f"Slot: {side * 10:.0f} mm free on each side, {rail_height - thickness:.2f} cm free through")
    print(f"Card held: {tall:g} cm at row 1, {tall - 2 * pitch:g} cm at row 3")


def _sheet_stack(d: dict, stocks: dict) -> list[bpy.types.Object]:
    """Glue the base, front, notched back and rails and return the two upright sheets."""
    plate, height, sheet = d["plate"]
    rail, _, rail_height = d["rail"]
    base_x, base_y, floor = d["base"]
    foot, pitch, tall = d["foot"], d["pitch"], height - d["foot"]
    middle, offset = floor + tall / 2, (rail_height + sheet) / 2
    box("Reader base", (0, 0, floor / 2), (base_x, base_y, floor), stocks["board"], 0.02)
    front = box("Reader front", (0, -offset, middle), (plate, sheet, tall), stocks["reader"], 0)
    rear = box("Reader back", (0, offset, middle), (plate, sheet, tall), stocks["reader"], 0)
    for x in (-pitch, 0, pitch):
        _cut(front, (x, floor + tall - pitch / 2), (d["hole_side"], d["hole_side"]))
    _cut(rear, (0, floor + tall - d["notch"][1] / 2 + 0.5), (d["notch"][0], d["notch"][1] + 1))
    for sign in (-1, 1):
        box("Glued rail", (sign * (plate - rail) / 2, 0, middle), (rail, rail_height, tall), stocks["board"], 0.01)
        outside = sign * (rail_height / 2 + foot / 2)
        box("Folded foot", (0, outside, floor + sheet / 2), (plate, foot, sheet), stocks["reader"], 0.01)
    return [front, rear]


def _check_rows(d: dict, card: bpy.types.Object, sheets: list[bpy.types.Object]) -> None:
    """Read every row through whole windows in the three positions the child tries."""
    pitch, floor = d["pitch"], d["base"][2]
    window = floor + d["plate"][1] - d["foot"] - pitch / 2
    play = (d["plate"][0] - 2 * d["rail"][0] - d["card"][0]) / 2
    corner = d["hole_side"] / 2 - play - 0.05
    spots = [(a, b) for a in (-corner, 0, corner) for b in (-corner, 0, corner)]
    pattern = d["pattern"]
    mirrored = [line[::-1] for line in pattern]
    for name, spin, expected in (
        ("lines to the child", (0, 0, 0), pattern),
        ("turned over", (0, 0, pi), mirrored),
        ("upside down", (0, pi, 0), mirrored[::-1]),
    ):
        card.rotation_euler = spin
        for row, line in enumerate(expected):
            # The base stops the card at row 1. Each further row needs a pull of one cell.
            card.location.z = floor + d["card"][1] / 2 + row * pitch
            bpy.context.view_layer.update()
            seen = [{_clear([*sheets, card], x + a, window + b) for a, b in spots} for x in (-pitch, 0, pitch)]
            if seen != [{bool(bit)} for bit in line]:
                raise ValueError(f"Row {row + 1} {name} reads {seen}, expected {line}")
            print(f"Row {row + 1}, {name}: {''.join(map(str, line))} at {row * pitch} cm above the base")
    card.rotation_euler = (0, 0, 0)


def _stroke(points: list[tuple[float, float]], depth: float, pencil: bpy.types.Material, closed: bool = False) -> None:
    """Draw one pencil stroke on the front of an upright sheet."""
    curve = bpy.data.curves.new("Pencil key", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.035
    line = curve.splines.new("POLY")
    line.points.add(len(points) - 1)
    for spot, (x, z) in zip(line.points, points, strict=True):
        spot.co = (x, depth, z, 1)
    line.use_cyclic_u = closed
    curve.materials.append(pencil)
    bpy.context.collection.objects.link(bpy.data.objects.new("Pencil key", curve))


def _arc(x: float, z: float, wide: float, high: float, start: float, stop: float) -> list[tuple[float, float]]:
    """List points along an ellipse between two angles in degrees."""
    angles = [radians(start + (stop - start) * k / 40) for k in range(41)]
    return [(x + wide * cos(a), z + high * sin(a)) for a in angles]


def _draw_key(level: float, depth: float, pencil: bpy.types.Material) -> None:
    """Draw the sun with 1 and the moon with 0 that the child adds below the windows."""
    _stroke(_arc(-3.1, level, 0.8, 0.8, 0, 351), depth, pencil, closed=True)
    for k in range(8):
        a = radians(45 * k)
        _stroke([(-3.1 + r * cos(a), level + r * sin(a)) for r in (1.05, 1.4)], depth, pencil)
    _stroke([(-1.05, level + 0.4), (-0.65, level + 0.8), (-0.65, level - 0.8)], depth, pencil)
    _stroke(_arc(1.6, level, 0.8, 0.8, 60, 300) + _arc(2.15, level, 0.709, 0.709, 258, 102), depth, pencil, closed=True)
    _stroke(_arc(3.6, level, 0.5, 0.8, 0, 351), depth, pencil, closed=True)


def _draw_lines(d: dict, middle: float) -> None:
    """Mark the cells and the key on the sides that face the child."""
    pencil = material("Pencil line", (0.06, 0.04, 0.03), (28, 28, 28), 0)
    width, _, thickness = d["card"]
    plate, height, sheet = d["plate"]
    pitch, top = d["pitch"], d["base"][2] + height - d["foot"]
    face, reader_face = -thickness / 2, -d["rail"][2] / 2 - sheet
    for level in (-1.5, -0.5, 0.5, 1.5):
        box("Card row line", (0, face, middle + level * pitch), (width, 0.01, 0.05), pencil, 0)
    for x in (-pitch / 2, pitch / 2):
        box("Card cell line", (x, face, middle), (0.05, 0.01, 3 * pitch), pencil, 0)
    box("Window row line", (0, reader_face, top - pitch), (plate, 0.01, 0.05), pencil, 0)
    for x in (-1.5 * pitch, -pitch / 2, pitch / 2, 1.5 * pitch):
        box("Window cell line", (x, reader_face, top - pitch / 2), (0.05, 0.01, pitch), pencil, 0)
    _draw_key(top - 5.8, reader_face, pencil)


def assemble() -> None:
    """Assemble the reader and confirm the encoded readings in every position the child tries."""
    d = dimensions()
    _check_sizes(d)
    stocks = {
        "card": material("Terracotta cereal box", (0.63, 0.27, 0.07), (28, 28, 28), 0.008),
        "reader": material("Dark teal cereal box", (0.016, 0.20, 0.24), (28, 28, 28), 0.008),
        "board": material("Kraft corrugated cardboard", (0.50, 0.31, 0.15), (18, 18, 18), 0.01),
    }
    sheets = _sheet_stack(d, stocks)
    width, length, thickness = d["card"]
    pitch, side = d["pitch"], d["hole_side"]
    card = box("Sliding punched card", (0, 0, 0), (width, thickness, length), stocks["card"], 0)
    for row, line in enumerate(d["pattern"]):
        for x, bit in zip((-pitch, 0, pitch), line, strict=True):
            if bit:
                _cut(card, (x, pitch * (1 - row)), (side, side))
    _check_rows(d, card, sheets)
    card.location.z = d["base"][2] + length / 2 + (d["view_row"] - 1) * pitch
    _draw_lines(d, card.location.z)

    surface = material("Pale limestone", (0.82, 0.78, 0.60), (8, 8, 8), 0.009)
    box("Table", (0, 0, -1), (90, 90, 2), surface, 0.05)
    light((-14, -26, 30), (0, 0, 8), 11000, 18)
    light((16, -14, 24), (0, 0, 8), 5000, 14)
