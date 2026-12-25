"""Check how the folded legs of the small card stool fit its seat and meet the table and the bump.

Purpose: Measure the seat, slits, folded legs and bump, and compare how far the stool rocks on three and four legs.
Scope: Dimensions are in centimetres. The analysis finds the resting plane of the stiff stool for a light press on
    each dot, with the bump under every leg in turn. Tilts are small, so heights above the table are linear in plan.
    The opening render shows the level stool with the loose bump beside it.
    Card bending, tape stretch, hand force and slipping are outside this geometry check.
Usage: Run make model uneven-stool or make render uneven-stool from the repository root.
Outputs: Create the level four-legged stool and the loose bump in Blender and print contact measurements.
Failure: Raise ValueError when a leg does not fit its slit, seat or bump, when four legs do not rock on the bump or
    when three legs do.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from itertools import combinations
from math import isclose

import bpy
from geometry import check_length, mesh_bounds, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

#: Outer edge of each leg as signs of the offset, then the directions of the tab wing and of the other wing.
LEGS = {
    "back left": ((-1, 1), (1, 0), (0, -1)),
    "front left": ((-1, -1), (0, 1), (1, 0)),
    "front right": ((1, -1), (-1, 0), (0, 1)),
    "back right": ((1, 1), (0, -1), (-1, 0)),
    "front middle": ((0, -1), (-1, 0), (0, 1)),
}
FOUR = ("back left", "front left", "front right", "back right")
THREE = ("back left", "back right", "front middle")
#: Smallest strip of card left between two slits or between a slit and the seat edge.
MIN_CARD = 0.9


def _side(a: tuple, b: tuple, p: tuple) -> float:
    """Return twice the signed area of a triangle in plan."""
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _feet(d: dict, names: tuple, raised: str = "") -> list[tuple]:
    """List the three floor points of each folded leg with the height of the surface below them."""
    points, wide = [], d["wing_foot"]
    for name in names:
        corner, *wings = LEGS[name]
        x, y = (sign * d["leg_offset"] for sign in corner)
        z = d["shim_layers"] * d["card_thickness"] if name == raised else 0
        points.append((x, y, z))
        points += [(x + wide * way[0], y + wide * way[1], z) for way in wings]
    return points


def _resting_plane(points: list[tuple], press: tuple) -> tuple[float, float, float]:
    """Find the stable plane z = ax + by + c of the feet for a press at one point of the seat.

    Args:
        points: Floor points in centimetres with the height of the surface below each.
        press: Position of the finger in plan.

    Returns:
        The three plane coefficients.

    Raises:
        ValueError: If no three feet can carry the press.

    Examples:
        >>> _resting_plane([(0, 0, 0), (2, 0, 0), (0, 2, 0)], (0.5, 0.5))
        (0.0, 0.0, 0.0)
    """
    for p, q, r in combinations(points, 3):
        area = _side(p, q, r)
        if isclose(area, 0, abs_tol=1e-9):
            continue
        a = ((q[2] - p[2]) * (r[1] - p[1]) - (r[2] - p[2]) * (q[1] - p[1])) / area
        b = ((q[0] - p[0]) * (r[2] - p[2]) - (r[0] - p[0]) * (q[2] - p[2])) / area
        c = p[2] - a * p[0] - b * p[1]
        carried = all(_side(m, n, press) * area >= -1e-9 for m, n in ((p, q), (q, r), (r, p)))
        if carried and all(a * x + b * y + c >= z - 1e-9 for x, y, z in points):
            return a, b, c
    raise ValueError("The press lies outside the feet and would tip the stool over")


def _travel(d: dict, names: tuple, raised: str) -> tuple[float, float]:
    """Press both dots in turn and return the largest travel of a seat corner and the largest gap under a foot."""
    points = _feet(d, names, raised)
    planes = [_resting_plane(points, (0, sign * d["dot_offset"])) for sign in (-1, 1)]
    half = d["seat_side"] / 2
    heights = [[a * x + b * y + c for a, b, c in planes] for x in (-half, half) for y in (-half, half)]
    gaps = [min(a * x + b * y + c - z for x, y, z in _feet(d, (name,), raised)) for a, b, c in planes for name in names]
    return max(abs(front - back) for front, back in heights), max(gaps)


def _check_fit(d: dict) -> None:
    """Confirm that tabs, slits, legs and bump leave enough card and room."""
    seat, card, offset = d["seat_side"], d["card_thickness"], d["leg_offset"]
    if not d["tab_width"] < d["slit_length"] < d["wing_top"] or d["tab_length"] < card + 1:
        raise ValueError("The tab must pass its slit and leave 1 cm to fold over the seat")
    if d["wing_foot"] >= d["wing_top"]:
        raise ValueError("The legs must taper towards the foot")
    # The nearest neighbours are the middle slit and the front right slit, which lie on one line.
    margin = (d["wing_top"] - d["slit_length"]) / 2
    between = (offset - d["wing_top"] + margin) - (0 - margin)
    if min(seat / 2 - offset, between) < MIN_CARD:
        raise ValueError("The slits leave too little card")
    rim = (d["shim_side"] - d["wing_foot"]) / 2
    clear = 2 * offset - d["wing_foot"] - d["shim_side"] + rim
    if rim < 1 or clear < 1:
        raise ValueError("The bump must hold a whole foot and stay clear of the next one")
    print(f"Slits: {between:g} cm of card between the two nearest, {seat / 2 - offset:g} cm to the seat edge.")
    print(f"Bump: {d['shim_layers'] * card:g} cm high, rim {rim:g} cm round a foot, {clear:g} cm to the next foot.")


def _check_rocking(d: dict) -> None:
    """Compare the travel of the seat on the flat table and with the bump under every leg."""
    for names in (FOUR, THREE):
        flat, _ = _travel(d, names, "")
        results = {name: _travel(d, names, name) for name in names}
        moves = [move for move, _ in results.values()]
        gaps = [gap for _, gap in results.values()]
        if not isclose(flat, 0, abs_tol=1e-9):
            raise ValueError("The stool must stand still on the flat table")
        if len(names) == 4 and min(moves) < 0.5:
            raise ValueError("Four legs must rock visibly with the bump under any leg")
        if len(names) == 3 and max(moves) > 0.05:
            raise ValueError("Three legs must stay still on the bump")
        print(
            f"{len(names)} legs: flat {flat:.2f} cm; bump: a seat corner travels {min(moves):.2f} to {max(moves):.2f} cm, "
            f"a foot hangs up to {max(gaps):.2f} cm."
        )


def _plate(name: str, outline: list[Vector], way: Vector, finish: bpy.types.Material) -> bpy.types.Object:
    """Extrude a flat outline by one vector."""
    count = len(outline)
    walls = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1)), *walls]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([*outline, *(point + way for point in outline)], [], faces)
    mesh.update()
    mesh.materials.append(finish)
    plate = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(plate)
    return plate


def _leg(d: dict, name: str, paint: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Stand one folded leg under its slit, with its tab folded towards the middle and taped on the seat."""
    corner, first, second = LEGS[name]
    up = Vector((0, 0, 1))
    base = Vector((corner[0] * d["leg_offset"], corner[1] * d["leg_offset"], 0))
    high, thin = d["leg_height"], d["thin_card"]
    ways = Vector((*first, 0)), Vector((*second, 0))
    for way, inner in (ways, ways[::-1]):
        outline = [base, base + way * d["wing_foot"], base + way * d["wing_top"] + up * high, base + up * high]
        wing = _plate(f"Leg wing {name}", outline, inner * thin, paint)
        _, _, (low, top) = mesh_bounds(wing)
        check_length("Leg height", top - low, high)
    way, inner = ways
    margin = (d["wing_top"] - d["tab_width"]) / 2
    roof = high + d["card_thickness"]
    start = base + way * margin
    end = base + way * (margin + d["tab_width"])
    flap = d["tab_length"] - d["card_thickness"]
    lying = [start, end, end + inner * flap, start + inner * flap]
    _plate(f"Folded tab {name}", [point + up * roof for point in lying], up * thin, paint)
    wide = 0.45
    strip = [start - way * wide - inner * 0.35, end + way * wide - inner * 0.35]
    strip += [point + inner * (flap + 0.75) for point in reversed(strip)]
    _plate(f"Tape on the tab {name}", [point + up * (roof + thin) for point in strip], up * 0.015, tape)


def assemble() -> None:
    """Check all trial layouts and show the level stool with the loose bump beside it."""
    d = dimensions()
    seat, card, high = d["seat_side"], d["card_thickness"], d["leg_height"]
    _check_fit(d)
    _check_rocking(d)

    board = material("Honey printed card seat", (0.72, 0.43, 0.19), (20, 20, 12), 0.009)
    pale = material("Pale corrugated cardboard", (0.86, 0.66, 0.40), (17, 16, 11), 0.012)
    paint = material("Coral printed card legs", (0.80, 0.16, 0.11), (13, 11, 6), 0.006)
    ink = material("Black ink press marks", (0.008, 0.012, 0.018), (8, 8, 8), 0)
    tape = material("Masking tape paper", (0.90, 0.62, 0.16), (12, 12, 12), 0.002)
    desk = material("Matte blue-grey worktop", (0.30, 0.40, 0.46), (0.5, 15, 13), 0.004)

    top = box("Stiff square seat", (0, 0, high + card / 2), (seat, seat, card), board, 0.02)
    check_length("Seat side", top.dimensions.y, seat)
    for name in FOUR:
        _leg(d, name, paint, tape)
    # The fifth slit waits empty at the front.
    middle = -d["wing_top"] / 2
    slit = (d["slit_length"], 0.09, 0.02)
    box("Empty slit", (middle, -d["leg_offset"], high + card + 0.002), slit, ink, 0)
    for sign in (-1, 1):
        spot = (0, sign * d["dot_offset"], high + card + 0.005)
        smooth_cylinder("Dot to press", spot, 0.24, 0.02, ink, sides=32)
    for layer in range(d["shim_layers"]):
        size = (d["shim_side"], d["shim_side"], card)
        box("Loose cardboard bump", (8.6, -4.2, card * (0.5 + layer)), size, pale, 0.012)
    box("Tape on the bump", (8.6, -4.2, 2 * card + 0.01), (0.9, d["shim_side"] + 0.02, 0.02), tape, 0)
    box("Tape on the bump", (8.6, -4.2 - d["shim_side"] / 2 - 0.01, card), (0.9, 0.02, 2 * card), tape, 0)
    box("Indoor worktable", (0, 0, -1), (90, 90, 2), desk, 0)
    light((-14, -12, 19), (0, 0, 3), 5200, 13)
    light((12, -4, 13), (0, 0, 2), 1900, 11)
