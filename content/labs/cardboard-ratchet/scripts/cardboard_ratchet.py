"""Build the tabletop card ratchet and check the engagement geometry, plus the optional cap ratchet.

Purpose: Check the card wheel, its split pin and the strip placed beside a tooth. For the optional cap
    ratchet, check the toothpick teeth on a bottle cap, the toothpick pawl on a second cap and the stop pin.
Scope: Read nominal centimetre dimensions and represent the wheel and strip in the same plane.
    The cap ratchet is checked in plan. Teeth and pawl are straight rods of toothpick width, both caps turn
    on their pins and the elastic only holds the pawl against the stop.
    Flex and holding force in real card, tape grip and elastic tension depend on the material and are
    outside the static model.
Usage: Run make model cardboard-ratchet from the repository root.
Outputs: Add the geometry, material and lights to the opening scene and print tooth and fit measurements.
    The cap ratchet stands beside the card, hidden from renders, and its checks are printed too.
Failure: Raise ValueError if the dimensions leave no contact, travel clearance or room on the base.
Used by: tools/studio.py during geometry verification and illustrated lab builds.
"""

from math import asin, atan2, cos, degrees, isclose, pi, radians, sin, sqrt

import bpy
from geometry import mesh_bounds, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# The hidden cap ratchet stands this far along x from the card, so the two builds never overlap.
CAP_SHIFT = 20
# Smallest gap in centimetres between parts that must pass each other.
MARGIN = 0.15
# Smallest gap in centimetres between a toothpick and the split pin head on its cap.
PIN_CLEAR = 0.05
# Each tooth and the pawl must lie on their cap for at least this length, so tape can hold them.
MIN_TAPED = 1.0
# The split pin legs must reach this far below the base to fold flat.
MIN_FOLD = 0.5
# Wheel and pawl angle steps in degrees for the sweep checks.
STEP = 0.1
# The resting pawl must stay clear of every tooth for at least this wheel angle in degrees between clicks.
MIN_REST = 2


def _rotate(point: Vector, centre: Vector, angle: float) -> Vector:
    """Turn a plan point anticlockwise about a centre, seen from above, by an angle in radians."""
    x, y = point - centre
    return centre + Vector((x * cos(angle) - y * sin(angle), x * sin(angle) + y * cos(angle)))


def _closest(p1: Vector, q1: Vector, p2: Vector, q2: Vector) -> tuple[float, float]:
    """Return the shortest distance between two plan segments and where it falls on the second, from 0 to 1."""
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, b, c, f = d1.dot(d1), d2.dot(d2), d1.dot(d2), d1.dot(r), d2.dot(r)
    denom = a * e - b * b
    s = min(max((b * f - c * e) / denom, 0.0), 1.0) if denom > 1e-12 else 0.0
    t = (b * s + f) / e
    if t < 0:
        t, s = 0.0, min(max(-c / a, 0.0), 1.0)
    elif t > 1:
        t, s = 1.0, min(max((b - c) / a, 0.0), 1.0)
    return (p1 + d1 * s - p2 - d2 * t).length, t


def _point_gap(point: Vector, start: Vector, end: Vector) -> float:
    """Return the distance from a plan point to a segment."""
    run = end - start
    t = min(max((point - start).dot(run) / run.dot(run), 0.0), 1.0)
    return (start + run * t - point).length


def _teeth(d: dict, turn: float) -> list[tuple[Vector, Vector]]:
    """Place each toothpick tooth from its pointed inner end to its blunt outer end, relative to the wheel pin.

    Each tooth starts where a tangent touches the small circle round the pin and runs anticlockwise along
    it, so every outer end leans the same way. The wheel turn is in radians, anticlockwise seen from above.
    """
    circle, length = d["tooth_circle"], d["toothpick"][0] / 2
    teeth = []
    for tooth in range(d["teeth"]):
        angle = turn + tooth * 2 * pi / d["teeth"]
        inner = Vector((circle * cos(angle), circle * sin(angle)))
        teeth.append((inner, inner + Vector((-sin(angle), cos(angle))) * length))
    return teeth


def _pawl(d: dict, lift: float = 0.0) -> tuple[Vector, Vector]:
    """Return the pawl's blunt tip and its tail relative to the wheel pin, swung outward by the lift in radians."""
    tip = Vector((0, -d["pawl_radius"]))
    tail = tip + Vector((d["pawl_length"], 0))
    pivot = Vector(d["pawl_cap_centre"]) - Vector(d["wheel_centre"])
    return _rotate(tip, pivot, lift), _rotate(tail, pivot, lift)


def _touch(d: dict, turn: float, tip: Vector, tail: Vector) -> tuple[int, float] | None:
    """Return the tooth touching the pawl and the contact distance from the pawl tip, or None if none touches."""
    hits = []
    for index, (inner, outer) in enumerate(_teeth(d, radians(turn))):
        gap, along = _closest(inner, outer, tip, tail)
        if gap < d["toothpick"][1]:
            hits.append((along * d["pawl_length"], index))
    if not hits:
        return None
    along, index = min(hits)
    return index, along


def _engagement(d: dict) -> tuple[float, float, tuple[float, int, float], tuple[float, int, float]]:
    """Sweep one tooth pitch against the resting pawl from a free angle in both directions.

    Returns:
        The free wheel angle in degrees, the touching arc in degrees, then the first contact when the wheel
        turns anticlockwise and when it turns clockwise. Each contact gives the wheel angle in degrees, the
        tooth index and the distance from the pawl tip in centimetres.
    """
    tip, tail = _pawl(d)
    steps = round(360 / d["teeth"] / STEP)
    touching = [_touch(d, i * STEP, tip, tail) for i in range(steps)]
    free = [i for i, hit in enumerate(touching) if hit is None]
    if not free or len(free) == steps:
        raise ValueError("Each tooth must reach the resting pawl, and the pawl must drop back between teeth")
    order = [(free[0] + i) % steps for i in range(steps)]
    anticlockwise = next((i * STEP, *touching[i]) for i in order if touching[i])
    clockwise = next((i * STEP, *touching[i]) for i in reversed(order) if touching[i])
    return free[0] * STEP, (steps - len(free)) * STEP, anticlockwise, clockwise


def _lift(d: dict) -> float:
    """Find the smallest outward swing of the pawl in degrees that lets every tooth tip pass under its side."""
    width = d["toothpick"][1]
    reach = d["toothpick"][0] / 2
    tip_radius = sqrt(d["tooth_circle"] ** 2 + reach**2)
    for step in range(1, 451):
        tip, tail = _pawl(d, radians(step * STEP))
        if _point_gap(Vector((0, 0)), tip, tail) >= tip_radius + width:
            steps = round(360 / d["teeth"] / STEP)
            if any(_touch(d, i * STEP, tip, tail) for i in range(steps)):
                raise ValueError("A tooth still touches the swung pawl")
            return step * STEP
    raise ValueError("The pawl cannot swing far enough to let the teeth pass")


def _check_teeth(d: dict) -> float:
    """Check the teeth on the wheel cap and return the radius their blunt ends reach."""
    width, length = d["toothpick"][1], d["toothpick"][0] / 2
    circle, cap = d["tooth_circle"], d["cap_diameter"] / 2
    tip_radius = sqrt(circle**2 + length**2)
    taped = sqrt(cap**2 - circle**2) if circle < cap else 0
    teeth = _teeth(d, 0)
    neighbour = min(_closest(*teeth[i], *teeth[(i + 1) % len(teeth)])[0] for i in range(len(teeth))) - width
    if circle - width / 2 - d["pin_head_diameter"] / 2 < PIN_CLEAR:
        raise ValueError("Keep every tooth clear of the split pin head on the wheel cap")
    if taped < MIN_TAPED or length - taped <= 0:
        raise ValueError("Each tooth must lie on the cap for tape and stick out past its rim")
    if neighbour <= 0:
        raise ValueError("Neighbouring teeth must not overlap on the cap")
    if not circle + width / 2 < d["pawl_radius"] < tip_radius - width / 2:
        raise ValueError("The resting pawl tip must sit inside the reach of the teeth")
    print(
        f"Cap ratchet: {d['teeth']} toothpick teeth {length:g} cm long, tips at radius {tip_radius:.3f} cm, "
        f"{taped:.3f} cm on the cap, {length - taped:.3f} cm past its rim, "
        f"{neighbour:.3f} cm between neighbours, {circle - width / 2 - d['pin_head_diameter'] / 2:.3f} cm from the pin head, lean {degrees(asin(circle / d['pawl_radius'])):.1f}° at the pawl"
    )
    return tip_radius


def _check_pawl(d: dict, tip_radius: float) -> None:
    """Check the pawl on its cap, the stop pin and the clearances round the turning teeth."""
    width, cap, pin = d["toothpick"][1], d["cap_diameter"] / 2, d["brad_diameter"] / 2
    tip, tail = _pawl(d)
    pivot = Vector(d["pawl_cap_centre"]) - Vector(d["wheel_centre"])
    stop = Vector(d["stop_centre"]) - Vector(d["wheel_centre"])
    offset = tip.y - pivot.y
    chord = sqrt(cap**2 - offset**2) if offset < cap else 0
    taped = min(tail.x, pivot.x + chord) - max(tip.x, pivot.x - chord)
    sweep = tip_radius + width / 2
    gaps = {
        "pawl cap to teeth": pivot.length - cap - sweep,
        "stop to teeth": stop.length - pin - sweep,
        "stop to pawl cap": (stop - pivot).length - cap - pin,
    }
    if offset - width / 2 - d["pin_head_diameter"] / 2 < PIN_CLEAR:
        raise ValueError("Lay the pawl beside the pin head, on the side away from the wheel")
    if taped < MIN_TAPED or tail.x > pivot.x + chord:
        raise ValueError("The pawl tail must lie on its cap for tape")
    if not isclose(_point_gap(stop, tip, tail), width / 2 + pin, abs_tol=0.001) or stop.y < tip.y:
        raise ValueError("The stop pin must touch the pawl on the wheel side")
    if min(gaps.values()) < MARGIN:
        raise ValueError(f"Leave room round the turning teeth: {gaps}")
    for leg in (d["pin_leg_length"] - d["cap_height"] - d["base"][2], d["pin_leg_length"] - d["base"][2]):
        if leg < MIN_FOLD:
            raise ValueError("The split pin legs must fold under the base and the stop must stand above it")
    print(
        f"Cap ratchet pawl: tip {d['pawl_radius']} cm from the wheel pin, {d['pawl_length']} cm long, "
        f"{taped:.3f} cm on its cap, {offset - width / 2 - d['pin_head_diameter'] / 2:.3f} cm from its pin head; "
        + ", ".join(f"{name} {gap:.3f} cm" for name, gap in gaps.items())
    )


def _check_action(d: dict) -> float:
    """Check that one direction meets the pawl tip, the other its side, and how far the pawl must swing."""
    free, arc, locking, sliding = _engagement(d)
    pitch = 360 / d["teeth"]
    if pitch - arc < MIN_REST:
        raise ValueError("The pawl needs time to drop back between two teeth")
    if locking[2] > 1e-6 or sliding[2] <= d["toothpick"][1]:
        raise ValueError("Turning anticlockwise must meet the pawl tip, turning clockwise its side")
    pivot = Vector(d["pawl_cap_centre"]) - Vector(d["wheel_centre"])
    tip, _ = _pawl(d)
    inner, outer = _teeth(d, radians(locking[0]))[locking[1]]
    run = (outer - inner).normalized()
    push = Vector((-run.y, run.x)) if -run.y > 0 else Vector((run.y, -run.x))
    if pivot.y >= tip.y or push.y < 0:
        raise ValueError("The pawl cap and the tooth lean must both turn a push into a tighter catch")
    lift = _lift(d)
    stop = Vector(d["stop_centre"]) - Vector(d["wheel_centre"])
    foot = tip + Vector((stop.x - tip.x, 0))
    stretch = (_rotate(foot, pivot, radians(lift)) - foot).length
    print(
        f"Cap ratchet action: teeth touch the resting pawl for {arc:.1f}° of each {pitch:g}°; anticlockwise "
        f"meets the pawl tip, pushing {degrees(atan2(push.y, push.x)):.1f}° towards the wheel; clockwise meets "
        f"its side {sliding[2]:.2f} cm from the tip; the pawl swings {lift:.1f}° to let a tooth pass, "
        f"stretching the elastic {stretch:.2f} cm at the stop"
    )
    return free


def _rod(name: str, start: Vector, end: Vector, z: float, d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Lay a toothpick between two plan points with its axis at the given height."""
    run = end - start
    centre = (start + end) / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=12,
        radius=d["toothpick"][1] / 2,
        depth=run.length,
        location=(centre.x, centre.y, z),
        rotation=(0, pi / 2, atan2(run.y, run.x)),
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    return part


def _works(d: dict) -> bool:
    """Report whether a set of cap ratchet dimensions still catches one way, slides the other and clears the stop."""
    width, reach = d["toothpick"][1], d["toothpick"][0] / 2
    sweep = sqrt(d["tooth_circle"] ** 2 + reach**2) + width / 2
    stop = (Vector(d["stop_centre"]) - Vector(d["wheel_centre"])).length - d["brad_diameter"] / 2
    pivot = (Vector(d["pawl_cap_centre"]) - Vector(d["wheel_centre"])).length - d["cap_diameter"] / 2
    if min(stop, pivot) - sweep < MARGIN or sweep - width <= d["pawl_radius"]:
        return False
    try:
        _, arc, locking, sliding = _engagement(d)
    except ValueError:
        return False
    return 360 / d["teeth"] - arc >= MIN_REST and locking[2] <= 1e-6 < width < sliding[2]


def _fit_limits(d: dict) -> None:
    """Print the toothpick lengths and cap heights the same layout accepts, for families with other parts."""
    lengths = [n / 20 for n in range(100, 161) if _works({**d, "toothpick": [n / 20, d["toothpick"][1]]})]
    if not lengths or d["toothpick"][0] not in lengths:
        raise ValueError("The design toothpick length must lie inside the working range")
    tallest = d["pin_leg_length"] - d["base"][2] - MIN_FOLD
    print(
        f"Cap ratchet fit: toothpicks {min(lengths):g}–{max(lengths):g} cm long work in the same layout "
        f"(checked 5–8 cm); {d['pin_leg_length']} cm split pins fold under caps up to {tallest:.1f} cm tall"
    )


def _cap_ratchet(d: dict) -> None:
    """Check the optional cap ratchet, build it beside the card at a free wheel angle and hide it from renders."""
    tip_radius = _check_teeth(d)
    _check_pawl(d, tip_radius)
    turn = _check_action(d)
    _fit_limits(d)
    board_length, board_width, board = d["base"]
    height, width = d["cap_height"], d["toothpick"][1]
    shift = Vector((CAP_SHIFT, 0))
    wheel = Vector(d["wheel_centre"]) + shift
    pivot = Vector(d["pawl_cap_centre"]) + shift
    stop = Vector(d["stop_centre"]) + shift
    plastic = material("Bottle cap", (0.12, 0.55, 0.32), (20, 20, 24), 0.002)
    wood = material("Toothpick", (0.86, 0.70, 0.45), (40, 6, 6), 0.002)
    metal = material("Stop pin", (0.81, 0.77, 0.65), (8, 8, 9), 0.002)
    kraft = material("Cap ratchet backing", (0.50, 0.30, 0.15), (22, 23, 24), 0.005)
    parts = [box("Cap ratchet base", (CAP_SHIFT, 0, board / 2), d["base"], kraft, 0.06)]
    for name, centre in (("Wheel cap", wheel), ("Pawl cap", pivot)):
        parts.append(
            smooth_cylinder(name, (*centre, board + height / 2), d["cap_diameter"] / 2, height, plastic, sides=48)
        )
    axis = board + height + width / 2
    for index, (inner, outer) in enumerate(_teeth(d, radians(turn))):
        parts.append(_rod(f"Toothpick tooth {index + 1}", wheel + inner, wheel + outer, axis, d, wood))
    tip, tail = _pawl(d)
    parts.append(_rod("Toothpick pawl", wheel + tip, wheel + tail, axis, d, wood))
    standing = d["pin_leg_length"] - board
    parts.append(
        smooth_cylinder(
            "Stop pin legs", (*stop, board + standing / 2), d["brad_diameter"] / 2, standing, metal, sides=16
        )
    )
    bpy.context.view_layer.update()
    limits = [mesh_bounds(part) for part in parts[1:]]
    x_edge, y_edge = (CAP_SHIFT - board_length / 2, CAP_SHIFT + board_length / 2), board_width / 2
    if any(x0 < x_edge[0] or x1 > x_edge[1] or y0 < -y_edge or y1 > y_edge for (x0, x1), (y0, y1), _ in limits):
        raise ValueError("Every cap ratchet part must stay on the base")
    bands = {(round(z0, 4), round(z1, 4)) for (_, _, (z0, z1)) in limits[2:-1]}
    if len(bands) != 1:
        raise ValueError("The teeth and the pawl must lie at the same height on matching caps")
    for part in parts:
        part.hide_render = True
        part.hide_set(True)
    (z0, z1), legs = bands.pop(), board + standing
    print(f"Cap ratchet heights: teeth and pawl {z0:.2f}–{z1:.2f} cm above the table, stop pin top {legs:.2f} cm")


def assemble() -> None:
    """Place eight radial tooth faces and seat the pawl beside the bottom one."""
    d = dimensions()
    cx, cy = d["wheel_centre"]
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    board_length, board_width, board_depth = d["base"]
    strip_length, strip_width, strip_depth = d["strip"]
    thickness = d["wheel_thickness"]
    hole, pin = d["hole_diameter"] / 2, d["brad_diameter"] / 2
    tooth_count = d["teeth"]
    strip_top = cy - (outer + inner) / 2
    board = material("Kraft backing", (0.50, 0.30, 0.15), (22, 23, 24), 0.005)
    gear = material("Blue card", (0.09, 0.48, 0.63), (22, 22, 24), 0.004)
    pawl = material("Red sprung card", (0.77, 0.20, 0.095), (20, 20, 26), 0.004)
    tape = material("Cream tape", (0.94, 0.73, 0.32), (18, 19, 22), 0.002)
    metal = material("Split pin", (0.81, 0.77, 0.65), (8, 8, 9), 0.002)
    floor = material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007)
    box("Base", (0, 0, board_depth / 2), d["base"], board, 0.06)

    # Each outer point drops radially to the root, followed by a straight rising ramp.
    rim: list[tuple[float, float]] = []
    bore: list[tuple[float, float]] = []
    for tooth in range(tooth_count):
        angle = -pi / 2 + tooth * 2 * pi / tooth_count
        rim.extend((cx + r * cos(angle), cy + r * sin(angle)) for r in (outer, inner))
        bore.extend((cx + hole * cos(angle + offset), cy + hole * sin(angle + offset)) for offset in (-0.004, 0.004))
    count = len(rim)
    vertices = [(x, y, z) for z in (board_depth, board_depth + thickness) for x, y in rim + bore]
    faces: list[tuple[int, int, int, int]] = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            (
                (i, j, j + 2 * count, i + 2 * count),
                (i + count, i + 3 * count, j + 3 * count, j + count),
                (i, i + count, j + count, j),
                (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
            )
        )
    mesh = bpy.data.meshes.new("Bored sawtooth disc")
    mesh.from_pydata(vertices, [], faces)
    wheel = bpy.data.objects.new("Cardboard wheel", mesh)
    bpy.context.collection.objects.link(wheel)
    wheel.data.materials.append(gear)

    strip = box(
        "Spring strip",
        (cx + strip_length / 2, strip_top - strip_width / 2, board_depth + strip_depth / 2),
        d["strip"],
        pawl,
        0,
    )
    box(
        "Tape over strip anchor",
        (cx + strip_length - 0.55, strip.location.y, board_depth + strip_depth),
        (1.1, 1.65, 0.045),
        tape,
        0.012,
    )
    bpy.ops.mesh.primitive_cylinder_add(
        radius=pin, depth=board_depth + thickness, location=(cx, cy, (board_depth + thickness) / 2)
    )
    bpy.context.object.name = "Split pin shaft"
    bpy.context.object.data.materials.append(metal)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=d["pin_head_diameter"] / 2, depth=0.085, location=(cx, cy, board_depth + thickness + 0.06)
    )
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(metal)

    bpy.context.view_layer.update()
    strip_vertices = [strip.matrix_world @ vertex.co for vertex in strip.data.vertices]
    tip_x = min(vertex.x for vertex in strip_vertices)
    tip_y = max(vertex.y for vertex in strip_vertices)
    engagement = tip_y - mesh.vertices[0].co.y
    bore_clearance = hole * cos(pi / tooth_count) - pin
    if (
        not isclose(tip_x, mesh.vertices[0].co.x, abs_tol=0.0001)
        or not 0 < engagement < outer - inner
        or bore_clearance <= 0
        or abs(cx) + outer >= board_length / 2
        or abs(cy) + outer >= board_width / 2
        or cx + strip_length >= board_length / 2
        or cy - outer - strip_width <= -board_width / 2
    ):
        raise ValueError("Keep the strip tip on the radial tooth face and leave room for the turning wheel")
    print(
        f"{tooth_count} teeth; radial face {outer - inner:.2f} cm; engagement {engagement:.2f} cm; bore clearance {bore_clearance:.3f} cm"
    )
    box("Worktop", (0, 0, -0.5), (70, 70, 1), floor, 0)
    light((-8, -14, 22), (0, 0, 0), 4700, 13)
    light((11, 12, 14), (0, 0, 0), 2500, 11)
    _cap_ratchet(d)
