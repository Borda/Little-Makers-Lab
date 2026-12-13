"""Assemble the tilted Galton board and check room for a marble between the caps.

Purpose: Reproduce the board, four staggered cap rows and five bins for the lab opening.
Scope: Use nominal dimensions in centimetres and treat the tray, book and cardboard as rigid for the fit check.
Usage: Run make model galton-board or make render galton-board at the repository root.
Outputs: Provide the Blender scene and report cap clearance, bin width and the nominal incline.
Failure: Raise an error if the assembled openings cannot admit the marble or if the support cannot prop up the board.
Used by: The shared Blender studio when it prepares the proof and publication artwork; physical rolling and exit frequencies require a bench trial.
"""

from itertools import pairwise
from math import asin, degrees, dist, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the guides on the board, measure the openings, and tilt the tray insert onto a book."""
    d = dimensions()
    width, length, thickness = d["board_width"], d["board_length"], d["board_thickness"]
    rim, height = d["rim_thickness"], d["rim_height"]
    radius, cap_height, pitch = d["cap_diameter"] / 2, d["cap_height"], d["pitch"]
    marble = d["ball_diameter"]
    cardboard = material("Warm cream cardboard", (0.78, 0.63, 0.42), (10, 8, 24), 0.016)
    edge = material("Brown corrugated cuts", (0.44, 0.27, 0.13), (11, 12, 4), 0.021)
    teal = material("Teal bottle caps", (0.02, 0.46, 0.49), (22, 22, 3), 0.007)
    gold = material("Amber marble", (0.96, 0.38, 0.035), (9, 9, 9), 0.004, 0.23)
    board = [box("Card base", (0, 0, thickness / 2), (width, length, thickness), cardboard, 0.055)]
    for side in (-1, 1):
        board.append(
            box("Side rim", (side * (width - rim) / 2, 0, thickness + height / 2), (rim, length, height), edge, 0.045)
        )
        board.append(
            box(
                "End rim",
                (0, side * (length - rim) / 2, thickness + height / 2),
                (width - 2 * rim, rim, height),
                edge,
                0.045,
            )
        )
    for row in range(d["rows"]):
        for col in range(row + 1):
            x = (col - row / 2) * pitch
            y = length / 2 - d["first_row"] - row * pitch
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=32, radius=radius, depth=cap_height, location=(x, y, thickness + cap_height / 2)
            )
            cap = bpy.context.object
            cap.name = f"Cap {row + 1}.{col + 1}"
            cap.data.materials.append(teal)
            bevel = cap.modifiers.new("Moulded cap edge", "BEVEL")
            bevel.width = 0.11
            bevel.segments = 3
            board.append(cap)
    caps = board[5:]
    dividers = []
    divider_depth = length - d["bin_start"] - rim
    for col in range(d["rows"]):
        x = (col - (d["rows"] - 1) / 2) * pitch
        dividers.append(
            box(
                "Bin divider",
                (x, -length / 2 + rim + divider_depth / 2, thickness + height / 2),
                (d["divider_thickness"], divider_depth, height),
                edge,
                0.04,
            )
        )
    board.extend(dividers)
    # The five openings use the rim as their outside walls and the dividers as inner ones.
    measured_gap = min(
        dist(a.location.xy, b.location.xy) - (a.dimensions.x + b.dimensions.x) / 2
        for i, a in enumerate(caps)
        for b in caps[i + 1 :]
    )
    bounds = [(-width / 2, -width / 2 + rim)]
    bounds.extend((p.location.x - p.dimensions.x / 2, p.location.x + p.dimensions.x / 2) for p in dividers)
    bounds.append((width / 2 - rim, width / 2))
    min_bin = min(right[0] - left[1] for left, right in pairwise(bounds))
    start_y = length / 2 - d["first_row"] + d["start_lead"]
    if min(measured_gap, min_bin, divider_depth) <= marble or height <= marble or cap_height <= marble / 2:
        raise ValueError(f"Marble diameter {marble:g} cm exceeds a board opening or retaining wall")
    if min(length / 2 - rim - start_y, d["start_lead"] - radius) < marble / 2:
        raise ValueError("The launch mark must leave room for the marble")
    ink = material("Start ink", (0.15, 0.17, 0.13), (21, 21, 16), 0.001)
    board.append(box("Launch mark", (0, start_y, thickness + 0.005), (1.45, 0.11, 0.01), ink, 0.004))
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=24, ring_count=12, radius=marble / 2, location=(0, start_y, thickness + marble / 2)
    )
    ball = bpy.context.object
    ball.name = "Marble at launch"
    ball.data.materials.append(gold)
    board.append(ball)

    # Rotate about the lower edge so the book supports the panel at the far contact.
    book_depth = 8.0
    angle = asin(d["book_height"] / (length - book_depth / 2))
    pivot = Vector((0, -length / 2, 0))
    transform = Matrix.Translation(pivot) @ Matrix.Rotation(angle, 4, "X") @ Matrix.Translation(-pivot)
    for part in board:
        part.matrix_world = transform @ part.matrix_world
    slate = material("Blue recycled tray", (0.065, 0.21, 0.31), (11, 12, 25), 0.012)
    linen = material("Book jacket", (0.68, 0.15, 0.07), (21, 21, 21), 0.016)
    paper = material("Book pages", (0.90, 0.81, 0.67), (2, 2, 22), 0.013)
    # The book's downstream edge touches the board; the board rises above the rest of the cover.
    book_y = (transform @ Vector((0, length / 2 - book_depth / 2, 0))).y + book_depth / 2
    box(
        "Book pages",
        (0, book_y, d["book_height"] / 2),
        (width - 6, book_depth - 0.28, d["book_height"] - 0.25),
        paper,
        0.09,
    )
    for z in (0.10, d["book_height"] - 0.10):
        box("Book cover", (0, book_y, z), (width - 5.5, book_depth, 0.20), linen, 0.065)
    box("Tray", (0, 1.5, -0.22), (30, 40, 0.44), slate, 0.20)
    for side in (-1, 1):
        box("Tray rim", (side * 14.7, 1.5, 1), (0.60, 40, 2), slate, 0.22)
        box("Tray end", (0, 1.5 + side * 19.7, 1), (29, 0.60, 2), slate, 0.22)
    table = material("Painted pale worktop", (0.61, 0.74, 0.65), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1.44), (180, 160, 2), table, 0.22)
    light((-29, -7, 38), (0, 0, 2), 17000, 25)
    light((24, 21, 34), (0, 0, 2), 7000, 28)
    print(
        f"Galton fit: {len(caps)} caps, minimum cap gap {measured_gap:.2f} cm, 5 bins at least {min_bin:.2f} cm wide, {degrees(angle):.1f}° incline, rise {(length - book_depth / 2) * sin(angle):g} cm"
    )
