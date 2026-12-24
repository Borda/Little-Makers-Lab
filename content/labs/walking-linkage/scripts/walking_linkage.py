"""Check both paths of a cardboard leg pinned to a disc and rocker.

Purpose: Fit the four-bar linkage through a full crank turn in every hole of the strip.
Scope: Dimensions are centimetres. Rigid card and ideal pins define the checks.
The holes and card layers represent the assembly, without simulating
friction, flex or a real pencil's response against the paper.
Usage: Run make model walking-linkage or make render walking-linkage at the repository root.
Outputs: Add the start position in hole 7 with number 1 at the arrow, the squared
paper on its base and studio lighting to the scene.
Failure: Raise ValueError if a linkage cannot close below the fixed pivots,
parts clash, the toe hole is obstructed or the leg hides a number.
Used by: The shared Blender studio for this lab's fit check and opening image.
"""

from math import atan2, cos, degrees, pi, radians, sin, sqrt

import bpy
from geometry import flat_disc, mesh_object, plan_stroke, smooth_cylinder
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
    """Measure a point's distance to a finite centre line."""
    direction = (stop - start).normalized()
    distance = min(max((point - start).dot(direction), 0), (stop - start).length)
    return (point - start - distance * direction).length


def _leg_gap(point: Vector, corners: tuple) -> float:
    """Measure a point's distance to the triangle of the three leg holes, which is zero inside it."""
    sides = [(corners[i], corners[(i + 1) % 3]) for i in range(3)]
    turns = [(b - a).x * (point - a).y - (b - a).y * (point - a).x for a, b in sides]
    if min(turns) >= 0 or max(turns) <= 0:
        return 0
    return min(_point_gap(point, a, b) for a, b in sides)


def _check_hole(data: dict, rocker: float) -> None:
    """Turn the crank once with the leg in one hole of the strip and report where the toe goes."""
    a, d = (Vector(data[k]) for k in ("crank_origin", "rocker_origin"))
    width, length, _ = data["base"]
    links = (data["crank_radius"], data["coupler_length"], rocker, data["foot_offset"])
    disc, half_width, toe = data["disc_radius"], data["rocker_width"] / 2, data["toe_radius"]
    angle = radians(data["pointer_angle"])
    # The number at the arrow fills the rim, so sample its inner edge and the outer rim.
    window = [a + r * Vector((cos(angle), sin(angle))) for r in (disc - 0.8, disc)]
    marks, tilts, clearance, view = [], [], float("inf"), float("inf")
    for step in range(361):
        b, c, foot, _ = _position(a, d, links, radians(step))
        u = (c - d).normalized()
        tail = d + (data["rocker_reach"] - half_width) * u
        gap = _point_gap(a, d, tail) - disc - half_width
        toe_gap = min((foot - a).length - disc, _point_gap(foot, d, tail) - half_width) - toe
        if gap <= 0 or toe_gap <= 0 or not 1 < foot.x < width - 1 or not 1 < foot.y < length - 1:
            raise ValueError(f"Hole {rocker:g} or the toe hole is blocked at {step} degrees")
        clearance = min(clearance, toe_gap)
        if step % 45 == 0 and step < 360:
            view = min(view, *(_leg_gap(point, (b, c, foot)) - data["leg_radius"] for point in window))
            marks.append(foot)
            tilts.append(degrees(atan2(b.y - c.y, c.x - b.x)))
    if view <= 0:
        raise ValueError(f"The leg hides a number at the arrow with hole {rocker:g}")
    xs = [mark.x for mark in marks]
    print(
        f"Hole {rocker:g}: full turn, free edge around the toe hole {clearance:.2f} cm, nearest dot {min(xs):.2f} cm "
        f"from the paper edge, path width {max(xs) - min(xs):.2f} cm, mean tilt {sum(tilts) / 8:.1f} degrees, "
        f"number clear of the leg by {view:.2f} cm"
    )


def _leg_outline(b: Vector, c: Vector, foot: Vector, radius: float) -> list[Vector]:
    """Round the three corners of the leg about its holes."""
    outline = []
    corners = (b, c, foot)
    for i, corner in enumerate(corners):
        before, after = corner - corners[i - 1], corners[(i + 1) % 3] - corner
        # The corners run clockwise in plan, so the outside lies to the left of each side.
        start, stop = (atan2(side.x, -side.y) for side in (before, after))
        sweep = (start - stop) % (2 * pi)
        outline += [
            corner + radius * Vector((cos(start - sweep * k / 12), sin(start - sweep * k / 12))) for k in range(13)
        ]
    return outline


def _add_board(data: dict, paper, ink, arrow) -> None:
    """Lay the squared paper on corrugated card on a table and draw the arrow."""
    width, length, depth = data["base"]
    a = Vector(data["crank_origin"])
    table = material("Pale table", (0.55, 0.66, 0.73), (11, 11, 11), 0.01)
    board = material("Kraft corrugated card", (0.50, 0.29, 0.13), (11, 12, 12), 0.018)
    box("Tabletop", (10, 7, -depth - 0.6), (86, 66, 1.2), table, 0)
    box("Corrugated base", (width / 2, length / 2, -depth / 2), data["base"], board, 0.022)
    box("Squared paper", (width / 2, length / 2, 0.008), (width - 0.02, length - 0.02, 0.01), paper, 0)
    for x in range(1, int(width)):
        plan_stroke("Grid", (x, 0.1), (x, length - 0.1), 0.02, ink, 0.022)
    for y in range(1, int(length)):
        plan_stroke("Grid", (0.1, y), (width - 0.1, y), 0.02, ink, 0.022)
    turn = radians(data["pointer_angle"])
    out, side = Vector((cos(turn), sin(turn))), Vector((-sin(turn), cos(turn)))
    tip = a + (data["disc_radius"] + 0.15) * out
    plan_stroke("Arrow shaft", tip, tip + 1.4 * out, 0.03, arrow, 0.13)
    for sign in (-1, 1):
        plan_stroke("Arrow head", tip, tip + 0.5 * out + sign * 0.4 * side, 0.03, arrow, 0.13)


def _add_numbers(centre: Vector, data: dict, z: float, ink) -> None:
    """Print the eight numbers on the disc so that number 1 stands upright at the arrow."""
    for i in range(8):
        turn = radians(data["pointer_angle"] - 45 * i)
        place = centre + (data["disc_radius"] - 0.6) * Vector((cos(turn), sin(turn)))
        bpy.ops.object.text_add(location=(*place, z), rotation=(0, 0, radians(-45 * i)))
        label = bpy.context.object
        label.name = f"Number {i + 1}"
        label.data.body = str(i + 1)
        label.data.size = 1.0
        label.data.offset = 0.02
        label.data.align_x, label.data.align_y = "CENTER", "CENTER"
        label.data.materials.append(ink)


def _add_pin(name: str, point: Vector, z: float, data: dict, brass, along: Vector | None = None) -> None:
    """Show a pin from above, as a head or as two opened legs."""
    if along is None:
        smooth_cylinder(name, (*point, z + 0.05), data["pin_head"], 0.1, brass, sides=48)
        return
    for sign in (-1, 1):
        plan_stroke(name, point, point + sign * 1.3 * along, z + 0.03, brass, 0.36).scale.z = 4
    smooth_cylinder(name, (*point, z + 0.05), 0.27, 0.09, brass, sides=32)


def assemble() -> None:
    """Check every hole of the strip through a full turn, then stage hole 7 at number 1."""
    data = dimensions()
    a, d = (Vector(data[k]) for k in ("crank_origin", "rocker_origin"))
    crank, disc, half_width = data["crank_radius"], data["disc_radius"], data["rocker_width"] / 2
    card, (side, gap), pin = data["card"], data["spacer"], data["joint_radius"]
    if crank - side / sqrt(2) <= data["pin_head"] or not pin < crank < disc - pin:
        raise ValueError("The head of pin A needs room beside the square on pin B")
    if data["rocker_reach"] - half_width < max(data["rocker_holes"]) or half_width <= pin:
        raise ValueError("The strip needs card around every hole")
    for rocker in data["rocker_holes"]:
        _check_hole(data, rocker)

    paper = material("Squared paper", (0.92, 0.91, 0.83), (8, 8, 8), 0.006)
    ink = material("Blue ink lines", (0.45, 0.64, 0.72), (8, 8, 8), 0)
    red = material("Red pencil", (0.72, 0.10, 0.06), (8, 8, 8), 0)
    blue = material("Blue card", (0.13, 0.40, 0.68), (10, 10, 10), 0.01)
    orange = material("Orange card", (0.88, 0.36, 0.08), (10, 10, 10), 0.012)
    green = material("Green card", (0.16, 0.58, 0.36), (11, 11, 11), 0.012)
    spots = material("Dark green paint", (0.07, 0.36, 0.21), (11, 11, 11), 0)
    kraft = material("Kraft corrugated card", (0.50, 0.29, 0.13), (11, 12, 12), 0.018)
    brass = material("Brass", (0.74, 0.52, 0.18), (8, 8, 8), 0.005, 0.28)
    black = material("Dark ink", (0.018, 0.025, 0.032), (8, 8, 8), 0)
    _add_board(data, paper, ink, red)

    b, c, foot, v = _position(a, d, (crank, data["coupler_length"], data["rocker_holes"][0], data["foot_offset"]), 0)
    u = (c - b).normalized()
    low, high = gap + card, 2 * (gap + card)
    flat_disc("Crank disc", (*a, gap + card / 2), disc, card, blue)
    _add_numbers(a, data, low + 0.005, black)
    along = (c - d).normalized()
    reach = data["rocker_reach"]
    middle = d + (reach - half_width) / 2 * along
    strip = box("Strip", (*middle, gap + card / 2), (reach + half_width, 2 * half_width, card), orange, 0.025)
    strip.rotation_euler.z = atan2(along.y, along.x)
    for hole in data["rocker_holes"][1:]:
        flat_disc("Free hole", (*(d + hole * along), low + 0.005), pin, 0.012, black)

    outline = _leg_outline(b, c, foot, data["leg_radius"])
    count = len(outline)
    vertices = [(*point, z) for z in (high - card, high) for point in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    mesh_object("Leg", vertices, faces, green)
    for x, y, size in ((3.2, 0.4, 0.32), (4.6, -0.3, 0.22), (6, 0.8, 0.36), (7.4, 0, 0.26), (4.4, 1.6, 0.24)):
        flat_disc("Painted spot", (*(b + x * u + y * v), high + 0.004), size, 0.008, spots)
    flat_disc("Toe hole", (*foot, high + 0.005), data["toe_radius"], 0.012, black)
    for name, point, z in (("A", a, 0), ("D", d, 0), ("B", b, low), ("C", c, low)):
        square = box(f"Square {name}", (*point, z + gap / 2), (side, side, gap), kraft, 0.01)
        square.rotation_euler.z = 0 if name in "AD" else atan2(u.y, u.x)
    _add_pin("Pin A", a, low, data, brass)
    _add_pin("Pin D", d, low, data, brass)
    _add_pin("Pin B", b, high, data, brass, u)
    _add_pin("Pin C", c, high, data, brass, u)

    for position, power in [((0, -11, 25), 4400), ((30, 20, 29), 4200)]:
        light(position, (10, 7, 0), power, 18)
