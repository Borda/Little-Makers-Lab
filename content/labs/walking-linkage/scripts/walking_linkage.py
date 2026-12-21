"""Check both paths of a cardboard leg pinned to a disc and rocker.

Purpose: Fit the four-bar linkage through a full crank turn at both rocker lengths.
Scope: Dimensions are centimetres. Rigid card and ideal pins define the checks.
The drill marks and card layers represent the assembly, without simulating
friction, flex or a real pencil's response against the paper.
Usage: Run make model walking-linkage or make render walking-linkage at the repository root.
Outputs: Add the start position with the shorter strip, the graph-paper board,
the loose spare strip and studio lighting to the scene.
Failure: Raise ValueError if either linkage cannot close below the fixed pivots,
parts clash or the marking hole is obstructed.
Used by: The shared Blender studio for this lab's fit check and opening image.
"""

from math import atan2, cos, radians, sin, sqrt

from geometry import flat_disc, mesh_object, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def _position(a: Vector, d: Vector, lengths: tuple, phase: float) -> tuple[Vector, Vector, Vector, Vector]:
    """Solve the lower intersection and locate the toe in the resulting link frame."""
    crank, coupler, rocker, offset = lengths
    b = a + crank * Vector((cos(phase), sin(phase)))
    bd = d - b
    span = bd.length
    if not abs(coupler - rocker) < span < coupler + rocker:
        raise ValueError("Both circles must cross throughout the turn")
    direction = bd.normalized()
    down = Vector((direction.y, -direction.x))
    along = (span**2 + coupler**2 - rocker**2) / (2 * span)
    c = b + along * direction + sqrt(coupler**2 - along**2) * down
    u = (c - b).normalized()
    v = Vector((u.y, -u.x))
    return b, c, (b + c) / 2 + offset * v, v


def _point_gap(point: Vector, start: Vector, stop: Vector) -> float:
    """Measure a point's distance to the finite rocker centre line."""
    direction = (stop - start).normalized()
    distance = min(max((point - start).dot(direction), 0), (stop - start).length)
    return (point - start - distance * direction).length


def assemble() -> None:
    """Check all phases and stage the shorter variant at its first mark."""
    data = dimensions()
    a, d = (Vector(data[k]) for k in ("crank_origin", "rocker_origin"))
    width, length, base_depth = data["base"]
    crank, disc, coupler, offset = (
        data[key] for key in ("crank_radius", "disc_radius", "coupler_length", "foot_offset")
    )
    short, long = data["rocker_lengths"]
    half_width = data["rocker_width"] / 2
    card, washer, pin = (data[key] for key in ("card", "washer", "joint_radius"))
    if not pin < crank < disc - pin or washer <= 0 or half_width <= pin:
        raise ValueError("The crank and rocker need room for their pins and spacers")

    for rocker in (short, long):
        feet = []
        clearance = float("inf")
        for angle in range(361):
            b, c, foot, _ = _position(a, d, (crank, coupler, rocker, offset), radians(angle))
            u = (c - d).normalized()
            ends = (d - u, c + u)
            gap = _point_gap(a, *ends) - disc - half_width
            toe_gap = min((foot - a).length - disc, _point_gap(foot, *ends) - half_width)
            if gap <= 0 or toe_gap <= pin or not 1 < foot.x < width - 1 or not 1 < foot.y < length - 1:
                raise ValueError(f"{rocker:g} cm rocker or marking hole blocked at {angle} degrees")
            clearance = min(clearance, toe_gap)
            feet.append(foot.x)
        measured = feet[::45]
        print(
            f"Rocker {rocker:g} cm: full turn, toe clearance {clearance:.2f} cm, leftmost mark {min(measured):.2f} cm, step width {max(measured) - min(measured):.2f} cm"
        )

    board = material("Kraft backing", (0.50, 0.29, 0.13), (11, 12, 12), 0.018)
    grid = material("Squared paper", (0.92, 0.91, 0.83), (8, 8, 8), 0.006)
    line = material("Blue grid", (0.21, 0.48, 0.58), (8, 8, 8), 0)
    blue = material("Blue crank disc", (0.03, 0.30, 0.59), (10, 10, 10), 0.01)
    orange = material("Orange rocker", (0.88, 0.32, 0.06), (10, 10, 10), 0.012)
    green = material("Green leg", (0.12, 0.59, 0.34), (11, 11, 11), 0.012)
    brass = material("Brass split pins", (0.74, 0.52, 0.18), (8, 8, 8), 0.005, 0.28)
    black = material("Dark ink", (0.018, 0.025, 0.032), (8, 8, 8), 0)
    table = material("Pale work surface", (0.55, 0.66, 0.73), (11, 11, 11), 0.01)
    box("Tabletop", (12, 8, -base_depth - 0.6), (86, 66, 1.2), table, 0)
    box("Cardboard backing", (width / 2, length / 2, -base_depth / 2), data["base"], board, 0.022)
    box("Squared paper", (width / 2, length / 2, 0.008), (width - 0.10, length - 0.10, 0.01), grid, 0)
    for x in range(1, int(width)):
        plan_stroke("Grid", (x, 0.2), (x, length - 0.2), 0.02, line, 0.022)
    for y in range(1, int(length)):
        plan_stroke("Grid", (0.2, y), (width - 0.2, y), 0.02, line, 0.022)

    b, c, foot, v = _position(a, d, (crank, coupler, short, offset), 0)
    u = (c - b).normalized()
    flat_disc("Crank disc", (*a, washer + card / 2), disc, card, blue)
    for angle in range(0, 360, 45):
        phase = radians(angle)
        radial = Vector((cos(phase), sin(phase)))
        plan_stroke("Base tick", a + radial * (disc + 0.08), a + radial * (disc + 0.42), 0.022, black, 0.055)
    # The leg hides the rim in line with AB. Use opposite marks perpendicular to AB.
    for sign in (-1, 1):
        start = (a.x, a.y + sign * (disc - 0.64))
        end = (a.x, a.y + sign * (disc - 0.08))
        plan_stroke("Crank index", start, end, washer + card + 0.01, grid, 0.095)

    axis = c - d
    strip = box("Short strip", (*((c + d) / 2), washer + card / 2), (short + 2, 2 * half_width, card), orange, 0.025)
    strip.rotation_euler.z = atan2(axis.y, axis.x)
    box("Long strip", (width / 2, 1, card / 2 + 0.02), (long + 2, 2 * half_width, card), orange, 0.025)
    for x in (width / 2 - long / 2, width / 2 + long / 2):
        flat_disc("Spare pin mark", (x, 1, card + 0.025), pin, 0.012, black)

    outline = [b - u - v, c + u - v, c + u + v, foot + u + v, foot - u + v, b - u + v]
    leg_height = 2 * washer + card
    vertices = [(*point, z) for z in (leg_height, leg_height + card) for point in outline]
    faces = [tuple(reversed(range(6))), tuple(range(6, 12))]
    faces.extend((i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6))
    mesh_object("Leg", vertices, faces, green)
    for point in (a, d, b, c):
        z = 0 if point in (a, d) else washer + card
        flat_disc("Card spacer", (*point, z + washer / 2), pin * 1.65, washer, board)
        flat_disc("Pin head", (*point, z + washer + card + 0.035), pin, 0.07, brass)
    flat_disc("Toe hole mark", (*foot, leg_height + card + 0.008), pin * 0.8, 0.012, black)

    for position, power in [((0, -11, 25), 4400), ((30, 20, 29), 4200)]:
        light(position, (12, 8, 0), power, 18)
