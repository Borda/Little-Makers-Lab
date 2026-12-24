"""Check how the feet of the small cardboard stool meet the table and the bump.

Purpose: Measure the seat, cubes and bump and distinguish a three-point contact plane from a rocking square.
    Also measure the optional taller stool that stands on four whole toilet rolls on the same table.
Scope: Dimensions are in centimetres. The analysis treats the middle of each foot as a point and compares
    support heights. The tilted check uses real cube meshes that touch the table and the bump. It stays hidden
    from the opening render, which shows the level stool with the loose bump beside it.
    The roll stool is checked for the narrowest and widest roll and hidden from the opening render.
    Card compression, tape stretch, hand force and slipping are outside this geometry check.
Usage: Run make model uneven-stool or make render uneven-stool from the repository root.
Outputs: Create the level four-legged stool and the loose bump in Blender and print contact measurements.
    Report the roll positions, edge gaps, bump margin, clearances and seat tilt of the roll stool.
Failure: Raise ValueError when the model would place a block outside its seat or the trials lack distinct contacts.
    Raise ValueError when a roll leaves its seat or bump, a card square reaches a foot on the table,
    or a press mark leaves the three-legged footprint.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from dataclasses import dataclass
from math import asin, atan, degrees, hypot, isclose

import bpy
from geometry import check_length, mesh_bounds, smooth_cylinder
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

#: Press marks on the seat, in centimetres from its centre. Both stools use the same two marks.
#: They lie on the middle line from front to back, on opposite sides of either diagonal, so the stool may be turned.
PRESS_MARKS = ((0, -1.5), (0, 1.5))
#: Smallest card rim left round a roll on its square, so a slightly misplaced square still lifts the whole foot.
MIN_SQUARE_RIM = 0.5
#: Smallest gap between a card square and a roll that must stand on the floor beside it.
MIN_FOOT_CLEARANCE = 1.0
#: Smallest gap between two neighbouring rolls on the seat, so tape fits between them.
MIN_ROLL_GAP = 1.0


@dataclass(frozen=True)
class RollLayout:
    """Measured plan of the toilet-roll stool for one roll diameter.

    Attributes:
        diameter: Outer roll diameter in centimetres.
        offset: Distance from the seat centre to each corner roll centre along both axes.
        roll_gap: Gap between neighbouring corner rolls.
        square_rim: Card margin round a roll standing on the bump or the packing square.
        foot_clearance: Smallest gap between either card square and a roll on the floor.
        square_gap: Gap between the bump and the packing square on the floor.
        tilt: Seat tilt in degrees when the four-legged stool rests on the bump.
    """

    diameter: float
    offset: float
    roll_gap: float
    square_rim: float
    foot_clearance: float
    square_gap: float
    tilt: float


def _square_gap(centre: tuple, side: float, foot: tuple, radius: float) -> float:
    """Return the plan gap between a card square and a round foot.

    Args:
        centre: Centre of the square in centimetres.
        side: Side of the square.
        foot: Centre of the foot.
        radius: Radius of the foot.

    Returns:
        Shortest distance from the square's edge to the foot's edge. A negative value means they overlap.

    Examples:
        >>> _square_gap((0, 0), 6, (6, 0), 2.5)
        0.5
    """
    dx = max(abs(foot[0] - centre[0]) - side / 2, 0)
    dy = max(abs(foot[1] - centre[1]) - side / 2, 0)
    return hypot(dx, dy) - radius


def _inside_triangle(point: tuple, corners: tuple) -> bool:
    """Check that a press mark lies strictly inside the triangle of three foot centres.

    Args:
        point: Press mark in centimetres.
        corners: Three foot centres.

    Returns:
        True when the mark is on the same side of all three edges.

    Examples:
        >>> _inside_triangle((0, 0), ((-3, 3), (3, 3), (0, -3)))
        True
    """
    signs = []
    for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1], strict=True):
        signs.append((bx - ax) * (point[1] - ay) - (by - ay) * (point[0] - ax))
    return all(s > 0 for s in signs) or all(s < 0 for s in signs)


def _roll_layout(d: dict, diameter: float) -> RollLayout:
    """Place the rolls, the bump and the packing square for one roll diameter and check their fit.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outer roll diameter.

    Returns:
        The measured plan of the roll stool.

    Raises:
        ValueError: If rolls crowd each other or the seat, a square misses its roll or reaches a foot on the floor,
            or a press mark leaves the three-legged footprint.

    Examples:
        >>> keys = {"roll_seat_side": 14, "roll_edge_gap": 1, "roll_square_side": 6}
        >>> _roll_layout({**keys, "shim_layers": 2, "card_thickness": 0.3, "roll_length": 10}, 5).offset
        3.5
    """
    side, radius = d["roll_square_side"], diameter / 2
    a = d["roll_seat_side"] / 2 - d["roll_edge_gap"] - radius
    rise = d["shim_layers"] * d["card_thickness"]
    rear_left, rear_right, front_right, front_left, front_middle = (-a, a), (a, a), (a, -a), (-a, -a), (0, -a)
    # The bump lifts the back left roll. The packing square goes under the front left roll in the last challenge.
    clearances = [_square_gap(rear_left, side, foot, radius) for foot in (rear_right, front_left, front_middle)]
    clearances += [_square_gap(front_left, side, foot, radius) for foot in (rear_right, front_right)]
    layout = RollLayout(
        diameter,
        a,
        2 * a - diameter,
        (side - diameter) / 2,
        min(clearances),
        2 * a - side,
        degrees(atan(rise / (2 * a))),
    )
    if layout.roll_gap < MIN_ROLL_GAP or a <= radius:
        raise ValueError(f"Rolls {diameter:g} cm across crowd each other on the seat")
    if layout.square_rim < MIN_SQUARE_RIM or layout.foot_clearance < MIN_FOOT_CLEARANCE or layout.square_gap <= 0:
        raise ValueError(f"Card squares do not fit round rolls {diameter:g} cm across")
    if not 0 < rise < d["roll_length"]:
        raise ValueError("The bump must stay lower than the rolls")
    tripod = (rear_left, rear_right, front_middle)
    if not all(_inside_triangle(mark, tripod) for mark in PRESS_MARKS):
        raise ValueError("Both press marks must stay inside the three-legged roll stool")
    return layout


def _check_rocking(d: dict, a: float) -> None:
    """Confirm that the bump lifts one roll of four, the packing square levels it, and three rolls always touch.

    Args:
        d: Lab dimensions in centimetres.
        a: Distance from the seat centre to each corner roll centre along both axes.

    Raises:
        ValueError: If the four feet already share a plane on the bump, stay off a plane with the packing square,
            or the three feet are collinear.

    Examples:
        >>> _check_rocking({"shim_layers": 2, "card_thickness": 0.3}, 3.5)  # doctest: +SKIP
    """
    rise = d["shim_layers"] * d["card_thickness"]
    rear_left, rear_right = Vector((-a, a, rise)), Vector((a, a, 0))
    front_right, front_middle = Vector((a, -a, 0)), Vector((0, -a, 0))

    def off_plane(front_left: Vector) -> float:
        """Height of the front left foot above the plane through the other three feet."""
        normal = (rear_right - rear_left).cross(front_right - rear_left)
        return (front_left - rear_left).dot(normal) / normal.z

    if isclose(off_plane(Vector((-a, -a, 0))), 0, abs_tol=1e-6):
        raise ValueError("The bump must lift one of the four rolls")
    if not isclose(off_plane(Vector((-a, -a, rise))), 0, abs_tol=1e-6):
        raise ValueError("A packing square as thick as the bump must level all four rolls")
    if isclose((rear_right - rear_left).cross(front_middle - rear_left).z, 0, abs_tol=1e-6):
        raise ValueError("The three rolls must not stand in a line")


def _build_roll_stool(d: dict, layout: RollLayout, finishes: tuple) -> float:
    """Stand the four-legged roll stool level on the table, measure it and hide it from renders.

    Args:
        d: Lab dimensions in centimetres.
        layout: Checked plan for one roll diameter.
        finishes: Materials for the rolls, the seat and the card squares.

    Returns:
        Measured height of the seat top above the table.

    Raises:
        ValueError: If a measured edge gap, square rim or stool height differs from the plan.

    Examples:
        >>> height = _build_roll_stool(d, _roll_layout(d, 5), (roll, board, kraft))  # doctest: +SKIP
    """
    roll, board, kraft = finishes
    card, length, side = d["card_thickness"], d["roll_length"], d["roll_square_side"]
    a, radius = layout.offset, layout.diameter / 2
    seat = box("Roll stool seat", (0, 0, length + card / 2), (d["roll_seat_side"],) * 2 + (card,), board, 0)
    (sx0, sx1), (sy0, sy1), (_, seat_top) = mesh_bounds(seat)
    parts, edge_gaps = [seat], []
    for x, y in ((-a, a), (a, a), (a, -a), (-a, -a)):
        leg = smooth_cylinder("Toilet-roll leg", (x, y, length / 2), radius, length, roll, sides=48)
        (rx0, rx1), (ry0, ry1), (bottom, _) = mesh_bounds(leg)
        check_length("Roll foot on the table", bottom, 0)
        edge_gaps.append(min(rx0 - sx0, sx1 - rx1, ry0 - sy0, sy1 - ry1))
        parts.append(leg)
    check_length("Roll edge gap", min(edge_gaps), d["roll_edge_gap"])
    # The bump squares share the back left roll's plan position. Only their rim round the roll is measured here;
    # the tilted resting pose on the bump is checked in plan by _check_rocking.
    for layer in range(d["shim_layers"]):
        square = box("Roll stool bump", (-a, a, card * (0.5 + layer)), (side, side, card), kraft, 0)
        (bx0, bx1), (by0, by1), _ = mesh_bounds(square)
        check_length("Bump rim round the roll", min(-a - radius - bx0, bx1 - (-a + radius)), layout.square_rim)
        check_length("Bump rim round the roll", min(a - radius - by0, by1 - (a + radius)), layout.square_rim)
        parts.append(square)
    for part in parts:
        part.hide_render = True
        part.hide_set(True)
    return seat_top


def _roll_stools(d: dict, board: bpy.types.Material, kraft: bpy.types.Material) -> None:
    """Check the optional toilet-roll stool for the narrowest and widest roll.

    Args:
        d: Lab dimensions in centimetres.
        board: Seat material.
        kraft: Material for the card squares.

    Raises:
        ValueError: If any roll diameter fails a fit, rocking or height check.

    Examples:
        >>> _roll_stools(dimensions(), board, kraft)  # doctest: +SKIP
    """
    roll = material("Toilet-roll core", (0.62, 0.45, 0.28), (16, 14, 10), 0.01)
    for diameter in d["roll_diameters"]:
        layout = _roll_layout(d, diameter)
        _check_rocking(d, layout.offset)
        height = _build_roll_stool(d, layout, (roll, board, kraft))
        check_length("Roll stool height", height, d["roll_length"] + d["card_thickness"])
        print(
            f"Roll {diameter:g} cm: centres ±{layout.offset:g} cm, roll gap {layout.roll_gap:g} cm, "
            f"square rim {layout.square_rim:g} cm, foot clearance {layout.foot_clearance:.2f} cm, "
            f"squares {layout.square_gap:g} cm apart, seat height {height:g} cm, tilt on bump {layout.tilt:.1f}°."
        )


def _check_tilted(d: dict, finish: bpy.types.Material) -> None:
    """Rest the four-legged stool on the bump, confirm two feet on the table and hide this trial pose.

    Args:
        d: Lab dimensions in centimetres.
        finish: Material for the hidden parts.

    Raises:
        ValueError: If a cube misses the table or the top of the bump.

    Examples:
        >>> _check_tilted(dimensions(), board)  # doctest: +SKIP
    """
    foot, offset, card = d["foot_side"], d["corner_offset"], d["card_thickness"]
    rise = d["shim_layers"] * card
    angle = asin(rise / (2 * offset))
    rotation = Matrix.Rotation(angle, 3, "Y")
    lift = Vector((0, 0, -(rotation @ Vector((offset + foot / 2, 0, 0))).z))
    for x, y in ((-offset, offset), (offset, offset), (offset, -offset), (-offset, -offset)):
        leg = box("Tilted cube leg", rotation @ Vector((x, y, foot / 2)) + lift, (foot,) * 3, finish, 0)
        leg.rotation_euler = rotation.to_euler()
        underside = min((leg.rotation_euler.to_matrix() @ Vector(v) + leg.location).z for v in leg.bound_box)
        # The back left cube stands on the bump. The front left cube stays the same height above the table.
        expected = rise if x < 0 else 0
        if not isclose(underside, expected, abs_tol=0.00001):
            raise ValueError(f"Cube at {x, y} has underside {underside:g} cm, expected {expected:g} cm")
        leg.hide_render = True
        leg.hide_set(True)


def assemble() -> None:
    """Check all trial layouts and show the level stool with the loose bump beside it."""
    d = dimensions()
    seat, card = d["seat_side"], d["card_thickness"]
    foot, offset, shim = d["foot_side"], d["corner_offset"], d["shim_side"]
    rise = d["shim_layers"] * card
    if not 0 < foot < shim < 2 * offset - foot / 2 or offset + foot / 2 >= seat / 2:
        raise ValueError("The feet need room on the seat and the bump must clear the next foot")
    if not 0 < rise < foot:
        raise ValueError("The bump must remain below the stool seat")

    # The fourth contact has twice the bump height difference across the high diagonal's midpoint.
    rear_left = Vector((-offset, offset, rise))
    rear_right = Vector((offset, offset, 0))
    front_right = Vector((offset, -offset, 0))
    front_middle = Vector((0, -offset, 0))
    front_left = Vector((-offset, -offset, 0))
    high_midpoint = (rear_left + front_right) / 2
    low_midpoint = (rear_right + front_left) / 2
    normal = (rear_right - rear_left).cross(front_middle - rear_left)
    if isclose(normal.z, 0) or high_midpoint.z <= low_midpoint.z:
        raise ValueError("The tripod needs three non-collinear feet and the square needs a high diagonal")
    # At both marked press points, the line of force remains within the tripod.
    tripod = tuple((p.x, p.y) for p in (rear_left, rear_right, front_middle))
    if not all(_inside_triangle(mark, tripod) for mark in PRESS_MARKS):
        raise ValueError("Press points must stay inside the tripod")
    # The seat rocks only when the marks lie on opposite sides of the raised diagonal, whichever corner is raised.
    (x1, y1), (x2, y2) = PRESS_MARKS
    if (x1 + y1) * (x2 + y2) >= 0 or (x1 - y1) * (x2 - y2) >= 0:
        raise ValueError("The press points must lie on opposite sides of both diagonals")
    print(f"Flat: 4 level feet. Bump: {rise:g} cm; opposing midpoints differ by {high_midpoint.z:g} cm.")
    print(f"Tripod: all 3 feet define a plane; contact triangle area {abs(normal.z) / 2:g} cm².")
    print(
        f"Press marks {abs(y1 - seat / -2) * 10:g} mm from the edges, {abs(x1 + y1) / 2**0.5:.2f} cm from the diagonal."
    )
    print(f"Bump to the nearest foot on the table: {2 * offset - foot / 2 - shim / 2:g} cm.")

    board = material("Corrugated cardboard seat", (0.62, 0.36, 0.17), (20, 20, 12), 0.009)
    pale = material("Pale corrugated cardboard", (0.86, 0.66, 0.40), (17, 16, 11), 0.012)
    paint = material("Coral painted wood cubes", (0.80, 0.16, 0.11), (13, 11, 6), 0.006)
    ink = material("Black ink press marks", (0.008, 0.012, 0.018), (8, 8, 8), 0)
    tape = material("Masking tape paper", (0.90, 0.62, 0.16), (12, 12, 12), 0.002)
    desk = material("Matte blue-grey worktop", (0.30, 0.40, 0.46), (0.5, 15, 13), 0.004)

    top = box("Stiff square seat", (0, 0, foot + card / 2), (seat, seat, card), board, 0.02)
    if not isclose(top.dimensions.y, seat, abs_tol=0.00001):
        raise ValueError("The seat does not match the specified width")
    for x, y in ((-offset, offset), (offset, offset), (offset, -offset), (-offset, -offset)):
        box("Equal cube leg", (x, y, foot / 2), (foot, foot, foot), paint, 0.05)
        # Tape runs down the front and back of each cube and turns onto the underside of the seat.
        for side in (-1, 1):
            face = y + side * foot / 2
            box("Tape on the cube", (x, face + side * 0.01, foot * 0.62), (0.7, 0.02, foot * 0.74), tape, 0)
            box("Tape on the seat", (x, face + side * 0.4, foot - 0.01), (0.7, 0.8, 0.02), tape, 0)
    for x, y in PRESS_MARKS:
        smooth_cylinder("Dot to press", (x, y, foot + card + 0.005), 0.22, 0.02, ink, sides=32)
    for layer in range(d["shim_layers"]):
        box("Loose cardboard bump", (6.2, -7.2, card * (0.5 + layer)), (shim, shim, card), pale, 0.012)
    box("Indoor worktable", (0, 0, -1), (80, 80, 2), desk, 0)
    light((-12, -9, 17), (0, 0, 1), 4200, 13)
    light((10, 4, 12), (0, 0, 1), 1250, 11)
    _check_tilted(d, board)
    _roll_stools(d, board, pale)
