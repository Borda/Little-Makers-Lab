"""Build the three gridded skies and the folded strip that follows their rows.

Purpose: Check the paper tool for counting cloud-covered grid points and the counts that the three skies give.
Scope: Model a sheet with three different skies, equal square grids and a strip folded three times from a square note.
    Clouds are unions of circles in grid squares. Other measurements are local centimetres.
Usage: Run make model cloud-cover or make render cloud-cover from the repository root.
Outputs: Add the sky sheet, the strip, the table surface and lighting to the shared studio scene. Log the counted dots,
    the cloud area, the touched squares and the clearance of the strip at each row.
Failure: Raise an error when a dot is hard to judge, a count differs from the stated one, the strip covers a dot or
    fails to span the three pictures.
Used by: The lab's standalone model and illustration pipeline.
"""

from math import hypot, isclose

import bpy
from studio import box, dimensions, light, material


def _edge_distance(circles: list, across: float, down: float) -> float:
    """Measure how far a place lies outside the cloud edge, negative inside, in grid squares."""
    return min(hypot(across - x, down - y) - r for x, y, r in circles)


def _check_sky(name: str, circles: list, dot: float, dots: int, touched: int) -> None:
    """Compare the dot count with the cloud area and keep every dot clear of a cloud edge."""
    distances = [_edge_distance(circles, i + 0.5, j + 0.5) for j in range(4) for i in range(4)]
    if min(abs(value) for value in distances) <= dot:
        raise ValueError(f"A cloud edge crosses a dot in sky {name}")
    fine = [(k + 0.5) / 25 for k in range(100)]
    white = [(int(x), int(y)) for y in fine for x in fine if _edge_distance(circles, x, y) < 0]
    count, area, squares = sum(value < 0 for value in distances), len(white) / 625, len(set(white))
    if count != dots or squares != touched or abs(area - count) > 0.5:
        raise ValueError(f"Sky {name} gives {count} dots, {squares} squares and an area of {area:.2f} squares")
    print(f"Sky {name}: {count} dots of 16, cloud area {area:.2f} squares, {squares} squares touched")


def _disc(name: str, place: tuple, radius: float, depth: float, finish: bpy.types.Material) -> None:
    """Lay one round patch of ink on the sheet."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=place)
    bpy.context.object.name = name
    bpy.context.object.data.materials.append(finish)


def _letter(name: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Print the picture's letter above its sky."""
    label = bpy.data.curves.new(f"Picture letter {name}", type="FONT")
    label.body = name
    label.size = 0.55
    label.align_x = "CENTER"
    label.offset = 0.012
    label.materials.append(ink)
    letter = bpy.data.objects.new(label.name, label)
    bpy.context.collection.objects.link(letter)
    letter.location = (x, y, z)


def _check_strip(d: dict, strip: bpy.types.Object) -> None:
    """Move the strip below each row and leave it on the table under the sheet."""
    side, step, dot = d["picture_side"], d["picture_side"] / 4, d["dot_radius"]
    if not isclose(d["note_side"] / 8, d["strip_depth"]) or not isclose(d["note_side"], d["strip_length"]):
        raise ValueError("Three folds of the note must give the strip")
    if strip.dimensions.x < 2 * d["picture_pitch"] + side:
        raise ValueError("The strip must span all three pictures")
    for row in range(4):
        dot_y = side / 2 - (row + 0.5) * step
        edge = dot_y - d["strip_clearance"]
        if not dot_y - step + dot < edge < dot_y - dot:
            raise ValueError(f"Strip at row {row + 1} covers a dot of that row or shows the next one")
        print(f"Cloud grid row {row + 1}: {dot_y - edge:.2f} cm from the dot centres to the strip")
    strip.location.y = -side / 2 - d["sheet_bottom_margin"] - d["strip_parking_gap"] - d["strip_depth"] / 2


def assemble() -> None:
    """Lay the sheet of three skies on the table with the folded strip ready below it."""
    d = dimensions()
    side, pitch, page_z = d["picture_side"], d["picture_pitch"], d["sheet_thickness"]
    top, bottom = d["sheet_top_margin"], d["sheet_bottom_margin"]
    ivory = material("Ivory paper", (0.93, 0.82, 0.60), (15, 18, 18), 0.005)
    sky = material("Blue printing ink", (0.04, 0.30, 0.62), (15, 15, 20), 0.003)
    white = material("White cloud ink", (0.98, 0.98, 0.98), (15, 15, 20), 0.002)
    ink = material("Dark blue ink", (0.008, 0.03, 0.07), (8, 8, 22), 0.002)
    gold = material("Yellow folded paper", (0.88, 0.45, 0.04), (20, 7, 25), 0.004)
    width = 2 * pitch + side + 2 * d["sheet_side_margin"]
    box("Sheet of skies", (0, (top - bottom) / 2, page_z / 2), (width, side + top + bottom, page_z), ivory, 0.005)
    step = side / 4
    skies = zip("ABC", (-pitch, 0, pitch), d["cloud_circles"], d["dots_in_cloud"], d["squares_touched"], strict=True)
    for name, x, circles, dots, touched in skies:
        _check_sky(name, circles, d["dot_radius"] / step, dots, touched)
        _letter(name, x, side / 2 + 0.13, page_z + 0.004, ink)
        box("Printed blue sky", (x, 0, page_z + 0.003), (side, side, 0.006), sky, 0)
        for across, down, radius in circles:
            place = (x - side / 2 + across * step, side / 2 - down * step, page_z + 0.007)
            _disc("Cloud", place, radius * step, 0.004, white)
        for index in range(5):
            offset = step * (index - 2)
            line = 0.03 if index in (0, 4) else 0.012
            box("Grid row line", (x, offset, page_z + 0.01), (side, line, 0.004), ink, 0)
            box("Grid column line", (x + offset, 0, page_z + 0.01), (line, side, 0.004), ink, 0)
        for i in range(4):
            for j in range(4):
                place = (x + (i - 1.5) * step, (j - 1.5) * step, page_z + 0.014)
                _disc("Sampling dot", place, d["dot_radius"], 0.006, ink)

    thickness = d["strip_thickness"]
    strip = box("Folded strip", (0, 0, thickness / 2), (d["strip_length"], d["strip_depth"], thickness), gold, 0.02)
    _check_strip(d, strip)
    desk = material("Blue-grey tabletop", (0.25, 0.43, 0.52), (5, 6, 8), 0.009)
    box("Table", (0, 0, -1), (60, 45, 2), desk, 0.2)
    light((-12, -6, 30), (0, 0, 0), 6800, 20)
    light((14, 12, 24), (0, 0, 0), 2400, 16)
