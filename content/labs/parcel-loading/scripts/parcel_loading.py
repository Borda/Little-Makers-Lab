"""Show a cardboard delivery van with its door open and three numbered parcels waiting beside it.

Purpose: Check the size of the door and cargo bay for a one-row unloading puzzle, and the fit of the cab and caps.
Scope: Dimensions in centimetres describe an open tray, a closed cab box, four fixed bottle caps and
    representative rectangular parcels. The caps identify the van. They do not roll.
Usage: Run make model parcel-loading from the project root and build the lab to render the opening.
Outputs: Add the van, numbered parcels, tabletop and lighting to the studio scene. Measure the parcels
    in one row inside the van, print the delivery counts for the three loading orders, then stand the
    parcels outside so that the opening picture keeps the result open.
Failure: Raise ValueError if there is not enough clearance, if two parcels can pass side by side,
    if the cab or a cap lifts the van off the table or loses contact with its tape, or if the sample loading orders do not yield the expected outcomes.
Used by: tools/studio.py when preparing standalone and collected lab editions.
"""

from itertools import combinations, pairwise, permutations
from math import pi

import bpy
from geometry import box_bounds, cardboard_ring, flat_disc, mesh_bounds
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
    depth = _bounds(lower_wall)[2][1] - min(z[1] for _, _, z in measured)
    if depth > 1.5:
        raise ValueError("The lowest parcel sits too deep for fingers")
    if measured[0][0][0] < -length / 2 or measured[-1][0][1] > _bounds(back)[0][0]:
        raise ValueError("The line of parcels extends beyond the bay")
    room = _bounds(back)[0][0] + length / 2 - sum(x1 - x0 for (x0, x1), _, _ in measured)
    if room <= 0:
        raise ValueError("The row of parcels is longer than the bay")
    print(f"Top of the lowest parcel lies {depth:.2f} cm under the rim")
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


def _add_cab(d, tape, double, ink):
    """Stand the closed cab box against the closed end and tape the joint on both sides."""
    length, width, thickness, height = (d[k] for k in ("tray_length", "tray_width", "wall_thickness", "wall_height"))
    cab_length, cab_width, cab_height = d["cab"]
    strip, across, gap = d["cab_tape"]
    joint = length / 2
    cab_card = material("Cab box", (0.86, 0.87, 0.84), (14, 14, 28), 0.012)
    glass = material("Blue marker window", (0.16, 0.45, 0.78), (20, 20, 20), 0.004)
    front = joint + gap + cab_length
    cab = box("Cab", (front - cab_length / 2, 0, cab_height / 2), d["cab"], cab_card, 0.05)
    for z in d["cab_tape_heights"]:
        if not across / 2 <= z <= height - across / 2:
            raise ValueError("The double-sided tape must lie wholly on the closed end")
        box("Double-sided cab tape", (joint + gap / 2, 0, z), (gap, strip, across), double, 0)
    over, wide = d["joint_tape"]
    for side in (-1, 1):
        for x, y in ((joint - over / 4, width / 2 + thickness), (joint + over / 4, cab_width / 2)):
            box("Joint tape", (x, side * (y + 0.01), height / 2), (over / 2 + 0.02, 0.03, wide), tape, 0.004)
        box("Side window", (front - cab_length / 2, side * cab_width / 2, 4.4), (2.7, 0.02, 1.7), glass, 0.004)
    box("Windscreen", (front, 0, 4.4), (0.02, 5.6, 1.9), glass, 0.004)
    for y in (-2.4, 2.4):
        light_mark = flat_disc("Drawn headlight", (front, y, 1.6), 0.55, 0.03, ink)
        light_mark.rotation_euler.y = pi / 2
    bpy.context.view_layer.update()
    (_, end), sides, (bottom, top) = box_bounds(cab)
    step = width / 2 + thickness - sides[1]
    if abs(bottom) > 1e-5 or not 0 <= step <= 0.3 or top < height + 2:
        raise ValueError("The cab must stand on the table, match the van width and rise above the bay")
    print(f"Cab stands on the table, {top - height:.2f} cm above the bay walls, side step {step:.2f} cm")
    print(f"Double-sided tape holds {len(d['cab_tape_heights']) * strip * across:.1f} cm² of the closed end")
    print(f"Whole van {end + length / 2:.2f} cm long")


def _add_caps(d, tape, polymer, hub):
    """Stick one cap near the door and one on the cab at each side, all standing on the table."""
    length, width, thickness, height = (d[k] for k in ("tray_length", "tray_width", "wall_thickness", "wall_height"))
    radius, depth, shell = d["cap_diameter"] / 2, d["cap_depth"], 0.1
    size, layer = d["cap_tape"]
    cab_length, cab_width, _ = d["cab"]
    places = (
        (d["cap_from_door"] - length / 2, width / 2 + thickness, -length / 2 + 0.57, length / 2),
        (length / 2 + d["cab_tape"][2] + cab_length / 2, cab_width / 2, length / 2, length / 2 + 4.1),
    )
    for side in (-1, 1):
        for x, wall, low, high in places:
            box("Double-sided cap tape", (x, side * (wall + layer / 2), radius), (size, layer, size), tape, 0)
            y = side * (wall + layer)
            face = flat_disc("Flat cap side against tape", (x, y + side * shell / 2, radius), radius, shell, hub)
            face.rotation_euler.x = -side * pi / 2
            rim = cardboard_ring("Cap rim facing out", (0, 0, 0), radius, shell, depth - shell, polymer)
            rim.rotation_euler.x = -side * pi / 2
            rim.location = (x, y + side * shell, radius)
            bpy.context.view_layer.update()
            (x0, x1), _, (bottom, top) = mesh_bounds(rim)
            if abs(bottom) > 1e-3:
                raise ValueError("Each cap must touch the table without lifting the van")
            if x0 < low or x1 > high:
                raise ValueError("Each cap must clear the door tape and stay on its own wall")
            if radius + size / 2 > height:
                raise ValueError("The tape square must lie wholly on the wall")
    print(f"Four caps touch the table, {top - height:.2f} cm above the bay walls, base stays flat")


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
    box("Tape over the base edge", (-length / 2 + 0.28, 0, thickness), (0.57, width, 0.02), tape, 0.004)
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
    double = material("Double-sided tape", (0.86, 0.80, 0.55), (13, 30, 13), 0.006)
    _add_cab(d, tape, double, ink)
    rim = material("Cap plastic", (0.022, 0.026, 0.03), (24, 24, 24), 0.002)
    hub = material("Cap inside", (0.22, 0.26, 0.29), (24, 24, 24), 0.002)
    _add_caps(d, double, rim, hub)
    _stand_outside(groups, thickness)
    tabletop = material("Blue tabletop", (0.047, 0.17, 0.25), (7, 7, 8), 0.012)
    box("Table", (0, 0, -0.5), (130, 130, 1), tabletop, 0.06)
    light((-16, -12, 21), (0, 0, 1), 3600, 11)
    light((20, -16, 20), (4, 0, 1), 2600, 13)
