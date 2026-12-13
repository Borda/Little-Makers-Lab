"""Build two bendable card towers on a shared sliding board.

Purpose: Check the positions of two folded feet and the intended travel past two floor marks.
Scope: Resolve static dimensions in centimetres for the short tower, tall tower and marker positions.
    Tower deflection and the hand-driven movement are left to the family trial.
Usage: Run make model earthquake-table from the repository root.
Outputs: Populate the Blender scene and report the two tower heights, cuts, feet and stroke.
Failure: Raise ValueError if either tower loses contact or its foot exceeds the board, or the marks cross the track.
Used by: The earthquake shake table card via tools/build.py and tools/studio.py.
"""

from math import isclose

from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the two feet share one board and both floor marks clear its path."""
    d = dimensions()
    width, length, depth = d["board_size"]
    strip = d["tower_width"]
    thickness = d["card_thickness"]
    foot = d["foot_length"]
    stroke = d["stroke"]
    marker = d["mark_width"]

    kraft = material("Reclaimed corrugated card", (0.50, 0.26, 0.13), (11, 25, 16), 0.018)
    card = material("Cream cereal carton", (0.82, 0.70, 0.49), (22, 22, 22), 0.011)
    blue = material("Blue masking tape", (0.028, 0.33, 0.59), (15, 15, 15), 0.009)
    floor = material("Slate blue floor", (0.12, 0.19, 0.25), (7, 7, 7), 0.015)
    box("Floor", (0, 0, -0.5), (220, 220, 1), floor, 0.1)
    board = box("Sliding board", (0, 0, depth / 2), (width, length, depth), kraft, 0.025)
    board_top = board.location.z + board.dimensions.z / 2

    positions = (-d["tower_spacing"] / 2, d["tower_spacing"] / 2)
    if d["tower_spacing"] <= strip + 0.9:
        raise ValueError("Both tower feet need room for tape without overlapping")
    for x, height in zip(positions, d["tower_heights"], strict=True):
        base = box("Folded foot", (x, foot / 2, board_top + thickness / 2), (strip, foot, thickness), card, 0)
        blade = box("Standing tower", (x, -thickness / 2, board_top + height / 2), (strip, thickness, height), card, 0)
        base_left, base_right = (base.location.x + sign * base.dimensions.x / 2 for sign in (-1, 1))
        if not (-width / 2 < base_left < base_right < width / 2 and foot < length / 2 and 0 < thickness < height):
            raise ValueError("The feet and folded towers must fit inside the board")
        if not isclose(base.location.z - base.dimensions.z / 2, board_top, abs_tol=1e-5):
            raise ValueError("A foot floats off the board")
        if not isclose(
            base.location.y - base.dimensions.y / 2, blade.location.y + blade.dimensions.y / 2, abs_tol=1e-5
        ):
            raise ValueError("The tower and its folded foot do not meet along the crease")
        if not isclose(blade.location.z + blade.dimensions.z / 2 - board_top, height, abs_tol=1e-5):
            raise ValueError("A tower does not reach its marked height")
        # A pair of narrow tape pieces straddles the edges of each folded foot.
        for edge in (base_left, base_right):
            box("Foot tape", (edge, foot / 2, board_top + thickness + 0.008), (0.9, foot, 0.016), blue, 0)

    track_x = -board.dimensions.x / 2 - 0.2
    stops = [
        box("Floor mark", (track_x - 0.7, sign * stroke / 2, 0.009), (1.4, marker, 0.018), blue, 0) for sign in (-1, 1)
    ]
    box("Board reference mark", (track_x + 0.65, 0, board_top + 0.008), (0.9, marker, 0.016), blue, 0)
    if not isclose(stops[1].location.y - stops[0].location.y, stroke, abs_tol=1e-5):
        raise ValueError("The floor marks do not set the requested stroke")
    if marker >= stroke or any(mark.location.x + mark.dimensions.x / 2 >= -width / 2 for mark in stops):
        raise ValueError("The floor marks must be distinct and visible throughout the travel")

    light((-20, -14, 26), (0, 0, 7), 6100, 17)
    light((17, 15, 20), (0, 0, 7), 3400, 19)
    print(
        f"Shake table fit: {width} × {length} cm board, {foot} cm feet, heights {d['tower_heights']} cm, {stroke} cm stroke"
    )
