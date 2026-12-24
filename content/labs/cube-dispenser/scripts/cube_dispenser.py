"""Build a gravity-fed cardboard dispenser and inspect its three stop positions.

Purpose: Give the lab an editable view of the hopper, stop, pusher and tray.
Scope: Dimensions are centimetres from the lab geometry file. The model samples only
    the end of each stroke and the reset pose. Friction, tipping and reliable feeding
    require a physical trial.
Usage: Run make model cube-dispenser or make render cube-dispenser from the root.
Outputs: Populate the Blender scene and report opening clearances and stop travel.
Failure: Invalid dimensions or positions raise ValueError before the model is saved.
Used by: The shared studio during local geometry checks and illustrated builds.
"""

from math import isclose

import bpy
from geometry import box_bounds
from studio import box, dimensions, light, material


def mark_details(d: dict, tape: bpy.types.Material) -> None:
    """Show the glued flap of the chute and the start line on the box."""
    flap = material("Flap highlight", (0.98, 0.62, 0.10), (12, 12, 12), 0.012)
    ink = material("Marker line", (0.02, 0.04, 0.07), (10, 10, 10), 0.002)
    _, width, deck = d["base"]
    middle = deck + d["chute_height"] / 2
    face = -(d["chute_inside"] / 2 + d["wall"])
    box("Glued flap", (-d["flap"] / 2, face - 0.04, middle), (d["flap"], 0.08, d["chute_height"]), flap, 0.01)
    box("Tape along flap", (-d["flap"], face - 0.1, middle), (1.4, 0.03, d["chute_height"] - 0.8), tape, 0.01)
    start = -d["chute_inside"] - 3 * d["block"]
    box("Start mark", (start, 1.7 - width / 2, deck + 0.01), (0.2, 2.2, 0.02), ink, 0.005)


def assemble() -> None:
    """Check that the pusher passes the hopper while the taller stop contacts it."""
    d = dimensions()
    size, inside, wall = d["block"], d["chute_inside"], d["wall"]
    opening, height = d["opening_height"], d["chute_height"]
    length, width, deck = d["base"]
    front, back = 0, -inside
    blue = material("Blue foam", (0.03, 0.40, 0.71), (14, 14, 14), 0.03)
    yellow = material("Amber foam", (0.98, 0.46, 0.025), (14, 14, 14), 0.03)
    kraft = material("Kraft board", (0.54, 0.33, 0.16), (4, 17, 7), 0.025)
    mint = material("Mint tray", (0.17, 0.52, 0.43), (18, 18, 18), 0.01)
    red = material("Red cardboard stop", (0.84, 0.13, 0.07), (12, 12, 12), 0.01)
    tape = material("Paper tape", (0.89, 0.76, 0.39), (16, 16, 16), 0.008)
    surface = material("Blue laminate", (0.32, 0.50, 0.63), (17, 17, 17), 0.007)

    mark_details(d, tape)
    base = box("Cardboard platform", (-length / 2, 0, deck / 2), (length, width, deck), kraft, 0.05)
    walls = []
    for side in (-1, 1):
        y = side * (inside + wall) / 2
        walls.append(box("Chute side", (-inside / 2, y, deck + height / 2), (inside, wall, height), kraft, 0.014))
        box("Tape at foot of hopper", (-inside / 2, y * 1.11, deck + 0.06), (3.8, 0.8, 0.12), tape, 0.02)
    shutters = [
        box(
            "Chute bridge",
            (x - wall / 2, 0, deck + (height + opening) / 2),
            (wall, inside + 2 * wall, height - opening),
            kraft,
            0.014,
        )
        for x in (back, front)
    ]
    blocks = [
        box("Block in chute", (-size / 2, 0, deck + (level + 0.5) * size), (size,) * 3, yellow, 0.06)
        for level in range(2)
    ]
    pusher = [
        box("Pusher block", (back - (index + 0.5) * size, 0, deck + size / 2), (size,) * 3, blue, 0.045)
        for index in range(3)
    ]
    for index in (1, 2):
        box("Tape across seam", (back - index * size, -size / 2 - 0.015, deck + size / 2), (1, 0.03, 2.9), tape, 0.005)

    bpy.context.view_layer.update()
    throat = box_bounds(walls[1])[1][0] - box_bounds(walls[0])[1][1]
    roof = box_bounds(shutters[0])[2][0]
    lip = box_bounds(base)[0][1]
    if not throat > size or not deck + size < roof < deck + 2 * size or box_bounds(blocks[1])[2][1] > deck + height:
        raise ValueError("The opening must admit one block and the chute must hold two blocks")
    if box_bounds(pusher[-1])[0][0] < -length or not isclose(lip, front, abs_tol=0.00001):
        raise ValueError("The pusher must rest on the platform and the exit must end at its lip")

    for travel in d["travel"]:
        # At full stroke the stop's front face should touch the rear wall.
        stop_x = box_bounds(shutters[0])[0][0] - wall / 2
        stop = box(
            "Movable stop",
            (stop_x - travel, 0, deck + size + d["stop_height"] / 2),
            (wall, size, d["stop_height"]),
            red,
            0.014,
        )
        foot = box(
            "Taped foot of stop",
            (stop_x - travel - (wall + d["stop_foot"]) / 2, 0, deck + size + wall / 2),
            (d["stop_foot"], size, wall),
            red,
            0.014,
        )
        bpy.context.view_layer.update()
        (_, contact), _, (_, top) = box_bounds(stop)
        distance = box_bounds(shutters[0])[0][0] - contact
        pusher_front = box_bounds(pusher[0])[0][1]
        if box_bounds(foot)[0][0] < box_bounds(pusher[-1])[0][0] or contact > pusher_front or top <= roof:
            raise ValueError("The stop must sit on the pusher and meet the opening rim")
        if not isclose(distance, travel, abs_tol=0.00001):
            raise ValueError("The stop does not limit travel to the intended distance")
        print(f"Stop travel {distance:.1f} cm; lowest block back edge after stroke: {-size + distance:.1f} cm from lip")
        if travel != d["travel"][-1]:
            for part in (stop, foot):
                bpy.data.objects.remove(part, do_unlink=True)
    print(f"Opening clearance: {throat - size:.1f} cm across, {roof - deck - size:.1f} cm high")

    box("Tray floor", (4.1, 0, 0.2), (8.2, 10, 0.4), mint, 0.09)
    for side in (-1, 1):
        box("Tray side", (4.1, side * 4.88, 0.58), (8.2, 0.24, 0.5), mint, 0.08)
    box("Tray end", (8.08, 0, 0.58), (0.24, 9.5, 0.5), mint, 0.08)
    box("Table", (0, 0, -1), (100, 90, 2), surface, 0.1)
    light((-13, -20, 26), (-3, 0, 6), 8500, 18)
    light((17, 12, 23), (-3, 0, 6), 9500, 20)
