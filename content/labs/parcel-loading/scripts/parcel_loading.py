"""Show a cardboard delivery tray with a straight route from three parcels to its open end.

Purpose: Check the size of the door and cargo bay for a one-row unloading puzzle.
Scope: Dimensions in centimetres describe an open tray and representative rectangular parcels.
Usage: Run make model parcel-loading from the project root and build the lab to render the opening.
Outputs: Add the box, numbered parcels, tabletop and lighting to the studio scene. Print fit and
    delivery counts for the three proposed loading orders.
Failure: Raise ValueError if there is not enough clearance, if two parcels can pass side by side,
    or if the sample loading orders do not yield the expected outcomes.
Used by: tools/studio.py when preparing standalone and collected lab editions.
"""

from itertools import combinations, pairwise

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh bounds in world coordinates."""
    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _verify(floor, lower_wall, upper_wall, back, parcels, length):
    """Measure the bay and cargo, then apply the straight-slide rule to each order."""
    bpy.context.view_layer.update()
    width = _bounds(upper_wall)[1][0] - _bounds(lower_wall)[1][1]
    measured = [_bounds(parcel) for parcel in parcels]
    widths = [y1 - y0 for _, (y0, y1), _ in measured]
    if min(width - size for size in widths) <= 0 or any(sum(pair) <= width for pair in combinations(widths, 2)):
        raise ValueError("Each parcel needs clearance but two cannot fit side by side")
    if any(abs(z[0] - _bounds(floor)[2][1]) > 1e-5 for _, _, z in measured):
        raise ValueError("All parcels must sit on the tray floor")
    if _bounds(back)[0][0] > length / 2 + 1e-5:
        raise ValueError("Back wall sits behind the floor")
    if any(first[0][1] > second[0][0] for first, second in pairwise(measured)):
        raise ValueError("The shown parcels overlap")
    if measured[0][0][0] < -length / 2 or measured[-1][0][1] > _bounds(back)[0][0]:
        raise ValueError("The line of parcels extends beyond the bay")
    for order, expected in (((1, 2, 3), 3), ((3, 2, 1), 0), ((1, 3, 2), 1)):
        delivered = next((i for i, stop in enumerate(order) if stop != i + 1), len(order))
        if delivered != expected:
            raise ValueError("Unexpected count for first blocked delivery")
        print(f"From door {order}: {delivered} deliveries, clear width {width:.2f} cm")


def assemble() -> None:
    """Build the tray, with parcel one closest to the door on the left."""
    d = dimensions()
    length, width, thickness, height = (
        d[key] for key in ("tray_length", "tray_width", "wall_thickness", "wall_height")
    )
    kraft = material("Tray card", (0.50, 0.24, 0.085), (14, 14, 28), 0.012)
    tape = material("Door tape", (0.96, 0.58, 0.09), (13, 30, 13), 0.006)
    paper = material("Number label", (0.94, 0.89, 0.75), (20, 20, 20), 0.004)
    ink = material("Marker", (0.026, 0.037, 0.047), (20, 20, 20), 0.004)
    floor = box("Cargo floor", (0, 0, thickness / 2), (length, width + 2 * thickness, thickness), kraft, 0.035)
    walls = []
    for sign in (-1, 1):
        y = sign * (width + thickness) / 2
        walls.append(box("Side wall", (0, y, height / 2), (length, thickness, height), kraft, 0.035))
        box("Tape over cut end", (-length / 2 + 0.28, y, height / 2), (0.57, thickness + 0.05, height), tape, 0.018)
    back = box("Rear wall", (length / 2 - thickness / 2, 0, height / 2), (thickness, width, height), kraft, 0.035)

    parcels = []
    edge = -length / 2 + 0.66
    shades = ((0.76, 0.19, 0.086), (0.92, 0.56, 0.095), (0.10, 0.43, 0.37))
    for label, (size, colour) in enumerate(zip(d["parcels"], shades), 1):
        depth, _across, tall = size
        x = edge + depth / 2
        parcel = material(f"Parcel paper {label}", colour, (18, 19, 18), 0.009)
        parcels.append(box(f"Parcel {label}", (x, 0, thickness + tall / 2), size, parcel, 0.05))
        z = thickness + tall
        box("Label", (x, 0, z), (1.7, 2.5, 0.03), paper, 0.014)
        bpy.ops.object.text_add(location=(x, 0, z + 0.021))
        digit = bpy.context.object.data
        digit.body, digit.align_x, digit.align_y, digit.size = str(label), "CENTER", "CENTER", 1.8
        digit.materials.append(ink)
        edge += depth + 0.68
    _verify(floor, walls[0], walls[1], back, parcels, length)
    tabletop = material("Blue tabletop", (0.047, 0.17, 0.25), (7, 7, 8), 0.012)
    box("Table", (0, 0, -0.5), (130, 130, 1), tabletop, 0.06)
    light((-16, -12, 21), (0, 0, 1), 3600, 11)
    light((10, 15, 22), (0, 0, 1), 2400, 15)
