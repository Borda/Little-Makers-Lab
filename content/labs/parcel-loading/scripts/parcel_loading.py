"""Show a cardboard delivery van with its door open and three numbered parcels waiting beside it.

Purpose: Check the size of the door and cargo bay for a one-row unloading puzzle.
Scope: Dimensions in centimetres describe an open tray and representative rectangular parcels.
Usage: Run make model parcel-loading from the project root and build the lab to render the opening.
Outputs: Add the van, numbered parcels, tabletop and lighting to the studio scene. Measure the parcels
    in one row inside the van, print the delivery counts for the three loading orders, then stand the
    parcels outside so that the opening picture keeps the result open.
Failure: Raise ValueError if there is not enough clearance, if two parcels can pass side by side,
    or if the sample loading orders do not yield the expected outcomes.
Used by: tools/studio.py when preparing standalone and collected lab editions.
"""

from itertools import combinations, pairwise, permutations
from math import pi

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
    room = _bounds(back)[0][0] + length / 2 - sum(x1 - x0 for (x0, x1), _, _ in measured)
    if room <= 0:
        raise ValueError("The row of parcels is longer than the bay")
    print(f"Clear width {width:.2f} cm, spare length {room:.2f} cm")
    counts = {load: _delivered(load) for load in permutations((1, 2, 3))}
    if [counts[load] for load in ((1, 2, 3), (2, 3, 1), (3, 2, 1))] != [0, 1, 3] or 2 in counts.values():
        raise ValueError("Unexpected count for first blocked delivery")
    for load, count in counts.items():
        print(f"Loaded in the order {load}: {count} delivered")


def _delivered(load):
    """Count the stops served before a parcel loaded later stands in front of the wanted one."""
    from_door = load[::-1]
    return next((i for i, stop in enumerate(from_door) if stop != i + 1), len(from_door))


def _draw_side(length, face, ink):
    """Add the two wheels and the window that the child draws on the near side."""
    rim = material("Marker wheel paper", (0.80, 0.84, 0.86), (20, 20, 20), 0.004)
    glass = material("Marker window paper", (0.40, 0.68, 0.84), (20, 20, 20), 0.004)
    for x in (3.4, 12.6):
        for radius, depth, colour in ((0.78, 0.02, ink), (0.3, 0.04, rim)):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=48,
                radius=radius,
                depth=depth,
                location=(x - length / 2, face, 1.05),
                rotation=(pi / 2, 0, 0),
            )
            bpy.context.object.name = "Drawn wheel"
            bpy.context.object.data.materials.append(colour)
    box("Drawn window", (15.6 - length / 2, face, 1.5), (1.7, 0.02, 1.05), glass, 0.004)


def _stand_outside(groups, thickness):
    """Move the measured parcels onto the table in front of the open door."""
    for parts, (x, y) in zip(groups, ((-19, 1.1), (-13.9, -3.0), (-12.6, 3.6))):
        start = parts[0].location.copy()
        for part in parts:
            part.location.x += x - start.x
            part.location.y += y - start.y
            part.location.z -= thickness


def assemble() -> None:
    """Build the van, check the loaded row, then unload it for the picture."""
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

    parcels, groups = [], []
    edge = -length / 2 + 0.66
    shades = ((0.76, 0.19, 0.086), (0.92, 0.56, 0.095), (0.10, 0.43, 0.37))
    for label, (size, colour) in enumerate(zip(d["parcels"], shades), 1):
        depth, _across, tall = size
        x = edge + depth / 2
        parcel = material(f"Parcel paper {label}", colour, (18, 19, 18), 0.009)
        parcels.append(box(f"Parcel {label}", (x, 0, thickness + tall / 2), size, parcel, 0.05))
        z = thickness + tall
        plate = box("Label", (x, 0, z), (1.7, 2.5, 0.03), paper, 0.014)
        bpy.ops.object.text_add(location=(x, 0, z + 0.021))
        number = bpy.context.object
        digit = number.data
        digit.body, digit.align_x, digit.align_y, digit.size = str(label), "CENTER", "CENTER", 1.8
        digit.materials.append(ink)
        groups.append((parcels[-1], plate, number))
        edge += depth + 0.68
    _verify(floor, walls[0], walls[1], back, parcels, length)
    _draw_side(length, -width / 2 - thickness, ink)
    _stand_outside(groups, thickness)
    tabletop = material("Blue tabletop", (0.047, 0.17, 0.25), (7, 7, 8), 0.012)
    box("Table", (0, 0, -0.5), (130, 130, 1), tabletop, 0.06)
    light((-16, -12, 21), (0, 0, 1), 3600, 11)
    light((10, 15, 22), (0, 0, 1), 2400, 15)
