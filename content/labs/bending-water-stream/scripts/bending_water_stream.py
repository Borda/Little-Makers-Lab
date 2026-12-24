"""Model a paper target behind a straight reference stream at a sink.

Purpose: Show a representative test site with a tap turned aside, a dry paper target, and the comb and scarf set down dry.
Scope: Dimensions are centimetres. The water is a static reference cylinder, and the comb is a rigid geometry sketch.
    The scene shows the state before the test and does not calculate the electrostatic effect.
Usage: Run make model bending-water-stream or make render bending-water-stream from the repository root.
Outputs: Populate the Blender sink scene and report the comb gap, the target alignment and the clear view past the pipe.
Failure: Raise ValueError if the comb would touch the water, the pipe hides the target or a dry part misses its support.
Used by: Standalone, chapter and book publication rendering via tools/studio.py.
"""

from math import atan2, hypot, pi

from geometry import check_length, flat_disc, mesh_extent, smooth_cylinder
from studio import box, dimensions, light, material

LEDGE = 16
DECK = 5


def add_sink(d: dict) -> None:
    """Place the basin, the dry worktop around it and the wall behind it."""
    half, rear, floor, rim = d["sink_width"] / 2, d["sink_depth"] / 2, d["sink_floor"], d["rim_height"]
    steel = material("Satin stainless steel", (0.50, 0.62, 0.66), (10, 11, 12), 0.008, 0.30)
    counter = material("Light worktop", (0.68, 0.74, 0.65), (13, 14, 14), 0.011)
    tiles = material("Painted wall", (0.70, 0.80, 0.80), (13, 14, 14), 0.004)
    box("Sink bottom", (0, 0, floor - 0.35), (2 * half, 2 * rear, 0.7), steel, 0.3)
    wall_height, wall_z = rim - floor, (rim + floor) / 2
    for side in (-1, 1):
        box("Sink wall", (side * (half + 0.35), 0, wall_z), (0.7, 2 * rear, wall_height), steel, 0.2)
        box("Sink front or back", (0, side * (rear + 0.35), wall_z), (2 * half, 0.7, wall_height), steel, 0.2)
        box("Worktop side", (side * (half + LEDGE / 2), 0, rim - 0.6), (LEDGE, 2 * (rear + DECK), 1.2), counter, 0.1)
        box("Worktop strip", (0, side * (rear + DECK / 2), rim - 0.6), (2 * half, DECK, 1.2), counter, 0.1)
    cabinet = material("Painted cabinet front", (0.32, 0.46, 0.46), (13, 14, 14), 0.004)
    front = -rear - DECK + 0.6
    box("Cabinet front", (0, front, rim - 7.2), (2 * (half + LEDGE), 0.6, 12), cabinet, 0.1)
    box("Dry wall", (0, rear + DECK + 0.2, 10), (2 * (half + LEDGE), 0.4, 28), tiles, 0.1)


def add_tap(d: dict):
    """Turn the spout from the pipe to the stream and return the stream and the pipe."""
    chrome = material("Chrome tap", (0.42, 0.50, 0.54), (10, 11, 12), 0.004, 0.22)
    water = material("Water reference", (0.08, 0.49, 0.8), (9, 9, 12), 0.003, 0.16)
    jet, pipe_x, pipe_y = d["jet_x"], d["pipe_x"], d["sink_depth"] / 2 + 2
    top, rim, floor = d["spout_height"], d["rim_height"], d["sink_floor"]
    pipe = smooth_cylinder("Tap pipe", (pipe_x, pipe_y, (top + rim) / 2), 0.8, top - rim + 1.2, chrome, sides=48)
    spout = box(
        "Tap spout",
        ((pipe_x + jet) / 2, pipe_y / 2, top),
        (hypot(pipe_x - jet, pipe_y) + 1.6, 1.6, 1.2),
        chrome,
        0.5,
    )
    spout.rotation_euler[2] = atan2(pipe_y, pipe_x - jet)
    smooth_cylinder("Tap nozzle", (jet, 0, top - 1), 0.75, 1.6, chrome, sides=48)
    start = top - 1.7
    return flat_disc("Thin stream", (jet, 0, (start + floor) / 2), 0.2, start - floor, water), pipe


def add_target(d: dict):
    """Hang the squared paper with its line, reading row and dot, and return the sheet and the dot."""
    paper = material("Off-white square paper", (0.98, 0.86, 0.52), (16, 16, 16), 0.003)
    ink = material("Grid print", (0.20, 0.34, 0.42), (12, 12, 13), 0.003)
    pencil = material("Dark pencil line", (0.03, 0.08, 0.12), (12, 12, 13), 0.003)
    row_ink = material("Orange pencil row", (0.80, 0.28, 0.03), (12, 12, 13), 0.003)
    tape = material("Yellow masking tape", (0.88, 0.69, 0.21), (11, 12, 11), 0.003)
    size, base = d["grid_size"], d["rim_height"]
    line, y = d["jet_x"], d["sink_depth"] / 2 + DECK - 0.03
    left = line - d["line_from_edge"]
    middle, height = left + size / 2, base + size / 2
    grid = box("Squared paper", (middle, y, height), (size, 0.05, size), paper, 0)
    for index in range(1, 2 * size):
        offset = index * 0.5
        box("Grid line", (left + offset, y - 0.028, height), (0.03, 0.01, size), ink, 0)
        box("Grid line", (middle, y - 0.028, base + offset), (size, 0.01, 0.03), ink, 0)
    box("Zero line", (line, y - 0.036, height), (0.18, 0.018, size), pencil, 0)
    box("Reading row", (middle, y - 0.04, base + d["row_height"]), (size, 0.018, 0.18), row_ink, 0)
    dot = flat_disc("Comb dot", (line + d["dot_gap"], y - 0.05, base + d["dot_height"]), 0.38, 0.03, pencil)
    dot.rotation_euler[0] = pi / 2
    for side in (-1, 1):
        box("Tape", (middle + side * (size / 2 - 0.3), y - 0.05, base + size - 0.2), (2.2, 0.03, 1.1), tape, 0.01)
    return grid, dot


def add_dry_parts(d: dict):
    """Lay the comb on the right worktop and the folded scarf on the left one, and return the comb spine."""
    plastic = material("Comb plastic", (0.05, 0.46, 0.41), (11, 12, 14), 0.003)
    wool = material("Red wool cloth", (0.68, 0.10, 0.07), (12, 12, 12), 0.01)
    half, rim, length = d["sink_width"] / 2, d["rim_height"], d["comb_length"]
    left = half + 2.5
    spine = box("Comb spine", (left + length / 2, -2, rim + 0.16), (length, 0.9, 0.3), plastic, 0.1)
    for index in range(25):
        box("Comb tooth", (left + 0.16 + index * 0.32, -3.6, rim + 0.12), (0.17, 2.6, 0.2), plastic, 0.05)
    for layer in range(3):
        box("Folded wool cloth", (-half - 8, -2, rim + 0.4 + layer * 0.75), (10, 8 - 0.2 * layer, 0.75), wool, 0.32)
    return spine


def assemble() -> None:
    """Build the scene and check the gap, the alignment and the clear view."""
    d = dimensions()
    add_sink(d)
    stream, pipe = add_tap(d)
    grid, dot = add_target(d)
    spine = add_dry_parts(d)
    jet, half, rim = d["jet_x"], d["sink_width"] / 2, d["rim_height"]
    check_length("Paper edge to the zero line", jet - mesh_extent(grid, 0)[0], d["line_from_edge"])
    check_length("Zero line to the dot", sum(mesh_extent(dot, 0)) / 2 - jet, d["dot_gap"])
    check_length("Comb length", mesh_extent(spine, 0)[1] - mesh_extent(spine, 0)[0], d["comb_length"])
    if d["dot_gap"] <= mesh_extent(stream, 0)[1] - jet:
        raise ValueError("The comb end at the dot must stay clear of the water")
    if mesh_extent(pipe, 0)[0] <= mesh_extent(grid, 0)[1]:
        raise ValueError("The pipe must not stand in front of the paper target")
    if mesh_extent(stream, 1)[1] >= mesh_extent(grid, 1)[0] or mesh_extent(grid, 2)[0] < rim - 0.01:
        raise ValueError("The target must hang behind the stream and above the rim")
    if not 0 < d["row_height"] < d["dot_height"] - 3.4 < d["grid_size"]:
        raise ValueError("The comb teeth must stay above the reading row")
    if not half < mesh_extent(spine, 0)[0] < mesh_extent(spine, 0)[1] < half + LEDGE:
        raise ValueError("The comb must rest on the dry worktop")
    print(f"Checked {d['dot_gap']:g} cm comb gap, the zero line behind the stream and a clear view past the pipe")
    light((-20, -25, 34), (0, 0, 5), 4800, 25)
    light((24, 8, 32), (0, 0, 5), 2600, 22)
