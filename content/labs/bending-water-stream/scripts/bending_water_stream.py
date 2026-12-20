"""Model the dry guide and a straight reference stream at a sink.

Purpose: Show a representative test site with a live water path, dry guide, dry backdrop and a comb held to the stop.
Scope: Dimensions are centimetres. The water is a static reference cylinder, and the comb is a rigid geometry sketch.
    The cards, sink rim and spout locate the three-dimensional arrangement behind the two-dimensional visual reading.
Usage: Run make model bending-water-stream or make render bending-water-stream from the repository root.
Outputs: Populate the Blender sink scene and report clearance, cardboard support and the fixed reading position.
Failure: Raise ValueError if the comb touches the water, the cardboard is unsupported or the grid misses the reading.
Used by: Standalone, chapter and book publication rendering via tools/studio.py.
"""

from geometry import check_length, flat_disc, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the dry guide, comb, grid and unbent water path in the sink scene."""
    d = dimensions()
    half, rear, floor = d["sink_width"] / 2, d["sink_depth"] / 2, d["sink_floor"]
    jet = d["jet_x"]
    read, outer_z = d["read_height"], d["guide_height"]
    steel = material("Satin stainless steel", (0.50, 0.62, 0.66), (10, 11, 12), 0.008, 0.30)
    counter = material("Light worktop", (0.68, 0.74, 0.65), (13, 14, 14), 0.011)
    paper = material("Off-white square paper", (0.96, 0.93, 0.80), (16, 16, 16), 0.003)
    ink = material("Grid pencil", (0.28, 0.40, 0.44), (12, 12, 13), 0.003)
    row_ink = material("Reading row pencil", (0.73, 0.42, 0.014), (12, 12, 13), 0.003)
    card = material("Brown cardboard", (0.53, 0.29, 0.14), (13, 15, 17), 0.009)
    tape = material("Yellow masking tape", (0.88, 0.69, 0.21), (11, 12, 11), 0.003)
    plastic = material("Comb plastic", (0.055, 0.22, 0.52), (11, 12, 14), 0.003)
    water = material("Water reference", (0.08, 0.49, 0.8), (9, 9, 12), 0.003, 0.16)

    box("Sink bottom", (0, 0, floor - 0.35), (2 * half, 2 * rear, 0.7), steel, 0.3)
    wall_height = outer_z - floor
    wall_z = (outer_z + floor) / 2
    for side in (-1, 1):
        box("Sink wall", (side * (half + 0.35), 0, wall_z), (0.7, 2 * rear, wall_height), steel, 0.2)
        box("Dry side ledge", (side * (half + 4), 0, outer_z - 0.6), (8, 2 * rear + 4, 1.2), counter, 0.1)
        box("Sink front or back", (0, side * (rear + 0.38), wall_z), (2 * half, 0.76, wall_height), steel, 0.2)
    box("Dry wall", (0, rear + 1.0, 9), (2 * half + 16, 0.4, 24), counter, 0.1)

    size = d["grid_size"]
    grid_y = rear + 0.76
    grid = box("Dry grid", (jet, grid_y, 6), (size, 0.045, size), paper, 0)
    for index in range(25):
        offset = (index - 12) * 0.5
        box("Grid line", (jet + offset, grid_y - 0.026, 6), (0.018, 0.01, size), ink, 0)
        box("Grid line", (jet, grid_y - 0.026, 6 + offset), (size, 0.01, 0.018), ink, 0)
    box("Observation row", (jet, grid_y - 0.034, read), (size, 0.018, 0.09), row_ink, 0)

    spout = d["spout_height"]
    box("Faucet riser", (jet, rear - 2, (spout + outer_z) / 2), (1.8, 1.8, spout - outer_z), steel, 0.36)
    box("Faucet spout", (jet, rear / 2 - 1, spout), (1.8, rear, 1.3), steel, 0.35)
    stream = flat_disc("Thin stream", (jet, 0, (spout - 0.6 + floor) / 2), 0.11, spout - 0.6 - floor, water)

    stop = jet + d["stop_gap"]
    guide_length = d["guide_length"]
    guide = box(
        "Cardboard stop", (stop + guide_length / 2, 0, outer_z + 0.08), (guide_length, d["guide_width"], 0.16), card, 0
    )
    box("Tape", (half + 3.5, 0, outer_z + 0.18), (2, 4.0, 0.03), tape, 0.01)
    comb_length = d["comb_length"]
    comb = box("Comb spine", (stop + comb_length / 2, 0, read), (comb_length, 0.68, 0.23), plastic, 0)
    for index in range(20):
        x = stop + 0.28 + index * 0.28
        box("Comb tooth", (x, -0.75, read), (0.12, 1, 0.15), plastic, 0.04)

    check_length("Guide beside jet centre", mesh_extent(guide, 0)[0] - jet, d["stop_gap"])
    check_length("Comb tip aligned with guide", mesh_extent(comb, 0)[0], mesh_extent(guide, 0)[0])
    if not (mesh_extent(stream, 0)[1] < mesh_extent(comb, 0)[0] < half < mesh_extent(guide, 0)[1] < half + 8):
        raise ValueError("The comb must clear the water and the guide must overlap the dry ledge")
    if mesh_extent(comb, 2)[0] <= mesh_extent(guide, 2)[1]:
        raise ValueError("The comb must pass above both the dry ledge and the guide")
    if not (mesh_extent(stream, 1)[1] < rear < mesh_extent(grid, 1)[0] and 0 < read < size):
        raise ValueError("The grid must be behind the run and include the observation row")
    print(f"Checked {d['stop_gap']:g} cm stop gap from stream centre and dry guide support across the rim")
    light((-20, -25, 30), (0, 0, 3), 4800, 25)
    light((24, 8, 28), (0, 0, 3), 2600, 22)
