"""Build the two card strips and check where the wrist can draw.

Purpose: Give the family a scale view of the split pin, the fixed upper arm and the rotating forearm.
    Also check the optional arm with toilet-roll halves taped dome up on both strips.
Scope: Dimensions in centimetres come from the lab's prepared geometry. Measure the holes cut through
    the three layers and check three static positions on landscape A4. The split pin has an ideal round
    stem with folded tabs. Ignore the slight curl in the paper over the tape and the flex of the card.
    Each half roll is an ideal circular arch pressed onto its strip edges, checked for the narrowest and
    widest roll and hidden from the opening render.
Usage: Run make model elbow-joint or make render elbow-joint from the project root.
Outputs: Populate the Blender scene for the diagonal position and print the measurements for all three.
    Report the arch of each half roll, the tape left over and the angle at which the forearm meets the upper arm.
Failure: Raise ValueError for missing holes, a poor fit or a trace outside the sheet before export.
    Raise ValueError if a half roll misses its strip, covers the pin or wrist hole, runs short of tape or stops
    the forearm before it points straight up.
Used by: The shared studio for the illustrated lab and chapter openings.
"""

from itertools import pairwise
from math import cos, hypot, pi, radians, sin

import bpy
from geometry import check_length, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Radius of the pencil drawn by ``_pencil``. The forearm shell must leave the wrist hole free for it.
PENCIL_RADIUS = 0.38
#: Least gap between the pencil and the forearm shell, so a slightly tilted pencil still clears it.
MIN_PENCIL_GAP = 0.5
#: Least gap between the upper-arm shell and the corner of B behind the pin as B turns, allowing for placing by eye.
MIN_TAIL_GAP = 0.5
#: Thickness of one layer of tape.
TAPE_THICKNESS = 0.01
#: Straight pieces used to follow each arch.
ARCH_STEPS = 32


def _arch(chord: float, arc: float) -> tuple[float, float]:
    """Find the circular arch a half roll forms when its cut edges are pressed onto both strip edges.

    Args:
        chord: Distance between the middles of the two cut edges.
        arc: Length of the half roll's wall measured round its middle.

    Returns:
        Radius of the middle of the wall and the half angle of the arch from its crest, in radians.

    Raises:
        ValueError: If the half roll is too narrow to reach both strip edges.

    Examples:
        >>> radius, half = _arch(3.9, pi * 1.95)
        >>> round(radius, 3), round(half, 4)
        (1.95, 1.5708)
        >>> radius, half = _arch(3.9, pi * 2.45)
        >>> round(radius, 3), round(half, 3)
        (2.047, 1.88)
    """
    if arc < chord * pi / 2 - 1e-9:
        raise ValueError("Use a roll at least as wide as the strip so its halves reach both edges")
    low, high = pi / 2, pi - 1e-9
    for _ in range(80):
        half = (low + high) / 2
        # An arch of radius chord / (2 sin half) spans the chord with a length of 2 half times that radius.
        if half * chord / sin(half) < arc:
            low = half
        else:
            high = half
    half = (low + high) / 2
    return chord / (2 * sin(half)), half


def _arch_points(radius: float, half: float, offset: float, reach: float | None = None) -> list[tuple[float, float]]:
    """Follow an arch from one cut edge to the other at a distance from the middle of its wall.

    Args:
        radius: Radius of the middle of the wall.
        half: Half angle of the arch from its crest, in radians.
        offset: Distance outward from the middle of the wall. Negative values lie inside.
        reach: Half angle to stop at. The default runs to the cut edges.

    Returns:
        Points across the strip and above the line through the edges, from one side to the other.

    Examples:
        >>> [(round(y, 3), round(z, 3)) for y, z in _arch_points(1.95, pi / 2, 0.05)[:: ARCH_STEPS // 2]]
        [(-2.0, 0.0), (0.0, 2.0), (2.0, 0.0)]
    """
    stop = half if reach is None else reach
    angles = (-stop + 2 * stop * i / ARCH_STEPS for i in range(ARCH_STEPS + 1))
    return [((radius + offset) * sin(a), (radius + offset) * cos(a) - radius * cos(half)) for a in angles]


def _path_length(path: list[tuple[float, float]]) -> float:
    """Measure a path of straight pieces, such as a tape band seen from the end of the strip.

    Args:
        path: Points across the strip and above it, in order.

    Returns:
        Total length of the path in centimetres.

    Examples:
        >>> _path_length([(0, 0), (3, 4), (3, 6)])
        7.0
    """
    return sum(hypot(y2 - y1, z2 - z1) for (y1, z1), (y2, z2) in pairwise(path))


def _rectangle(left: float, bottom: float, right: float, top: float) -> list[tuple[float, float]]:
    """Return the corners of an outline in the paper plane, anticlockwise from the lower left.

    Examples:
        >>> _rectangle(0, 0, 2, 1)
        [(0, 0), (2, 0), (2, 1), (0, 1)]
    """
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def _turn(outline: list[tuple[float, float]], angle: float) -> list[tuple[float, float]]:
    """Turn an outline in the paper plane about the pin by an angle in radians, anticlockwise.

    Examples:
        >>> [(round(x, 3), round(y, 3)) for x, y in _turn([(1, 0), (0, 1)], pi / 2)]
        [(0.0, 1.0), (-1.0, 0.0)]
    """
    c, s = cos(angle), sin(angle)
    return [(c * x - s * y, s * x + c * y) for x, y in outline]


def _overlap(first: list[tuple[float, float]], second: list[tuple[float, float]]) -> bool:
    """Tell whether two convex outlines in the paper plane overlap by more than a touch.

    Args:
        first: Corners of one outline in order.
        second: Corners of the other outline in order.

    Returns:
        True when no straight line can separate the two outlines.

    Examples:
        >>> square = _rectangle(0, 0, 1, 1)
        >>> _overlap(square, _rectangle(0.5, 0.5, 2, 2)), _overlap(square, _rectangle(1, 0, 2, 1))
        (True, False)
    """
    for shape in (first, second):
        for (x1, y1), (x2, y2) in zip(shape, shape[1:] + shape[:1], strict=True):
            nx, ny = y2 - y1, x1 - x2
            a = [nx * x + ny * y for x, y in first]
            b = [nx * x + ny * y for x, y in second]
            if max(a) <= min(b) + 1e-9 or max(b) <= min(a) + 1e-9:
                return False
    return True


def _prism(name: str, outline: list, span: tuple[float, float], surface: bpy.types.Material) -> bpy.types.Object:
    """Extrude a closed outline, given across and above a strip, along the strip between two positions."""
    count = len(outline)
    vertices = [(x, y, z) for x in span for y, z in outline]
    faces = [tuple(range(count - 1, -1, -1)), tuple(range(count, 2 * count))]
    faces += [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, vertices, faces, surface)


def _ribbon(name: str, path: list, centre: float, width: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Model a tape band of the given width that follows a path across and above a strip."""
    count = len(path)
    vertices = [(centre + side * width / 2, y, z) for side in (-1, 1) for y, z in path]
    faces = [(i, i + 1, count + i + 1, count + i) for i in range(count - 1)]
    return mesh_object(name, vertices, faces, surface)


def _shell(d: dict, diameter: float, span: tuple[float, float], surface: bpy.types.Material) -> tuple:
    """Press one half roll dome up onto a strip and return it with the path of a tape band over its crest.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outer diameter of the roll.
        span: Positions of both ends along the strip.
        surface: Material for the roll.

    Returns:
        The shell with the strip top at height zero, and the tape path between its widest points.
    """
    wall = d["roll_wall"]
    radius, half = _arch(d["width"] - wall, pi * (diameter - wall) / 2)
    outer, inner = _arch_points(radius, half, wall / 2), _arch_points(radius, half, -wall / 2)
    lift = -min(z for _, z in outer + inner)
    shell = _prism("Half roll", [(y, z + lift) for y, z in outer + inner[::-1]], span, surface)
    over = _arch_points(radius, half, wall / 2 + TAPE_THICKNESS / 2, min(half, pi / 2))
    return shell, [(y, z + lift) for y, z in over]


def _upper_arm(d: dict, diameter: float, finishes: tuple) -> tuple[list, float]:
    """Tape the longer half roll flush with the free end of A, with two bands over its crest onto the sheet.

    Returns:
        The shell and bands, and the tape left flat on the sheet on each side.
    """
    roll, tape = finishes
    start = d["inset"] - d["length"]
    span = (start, start + d["shell_lengths"][0])
    length, band = d["band_tape"]
    shell, over = _shell(d, diameter, span, roll)
    floor = TAPE_THICKNESS / 2 - d["card_thickness"]
    (left, _), (right, _) = over[0], over[-1]
    middle = [(left, floor), *over, (right, floor)]
    tab = (length - _path_length(middle)) / 2
    path = [(left - tab, floor), *middle, (right + tab, floor)]
    parts = [shell]
    for centre in (span[0] + d["band_inset"], span[1] - d["band_inset"]):
        parts.append(_ribbon("Tape over upper arm", path, centre, band, tape))
    for part in parts:
        part.location.z = d["sheet_thickness"] + d["card_thickness"]
    return parts, tab


def _forearm(d: dict, diameter: float, finishes: tuple) -> tuple[list, float]:
    """Centre the shorter half roll between the pin and the wrist hole and wrap two tape bands round it and B.

    Returns:
        The shell and bands, and the overlap of each band under B.
    """
    roll, tape = finishes
    middle, lower = d["length"] / 2 - d["inset"], d["shell_lengths"][1]
    span = (middle - lower / 2, middle + lower / 2)
    length, band = d["band_tape"]
    shell, over = _shell(d, diameter, span, roll)
    floor = -d["card_thickness"] - TAPE_THICKNESS / 2
    (left, _), (right, _) = over[0], over[-1]
    loop = [*over, (right, floor), (left, floor), over[0]]
    parts = [shell]
    for centre in (span[0] + d["band_inset"], span[1] - d["band_inset"]):
        parts.append(_ribbon("Tape round forearm", loop, centre, band, tape))
    for part in parts:
        part.location.z = d["sheet_thickness"] + 2 * d["card_thickness"]
    return parts, length - _path_length(loop)


def _footprint(parts: list, above: float) -> list[tuple[float, float]]:
    """Outline the paper-plane area covered by every vertex of the parts higher than a given height."""
    points = [p for part in parts for p in _vertices(part) if p.z > above]
    return _rectangle(
        min(p.x for p in points), min(p.y for p in points), max(p.x for p in points), max(p.y for p in points)
    )


def _bend_limit(upper: list, forearm: list) -> int:
    """Turn B a degree at a time from the right and return the first angle at which it reaches the upper arm.

    Args:
        upper: Outline of the upper-arm shell and its bands in the paper plane.
        forearm: Outlines of B and of its shell with B pointing right.

    Returns:
        The first whole angle in degrees at which an outline of B overlaps the upper arm.

    Raises:
        ValueError: If B can fold back along A without meeting the upper arm.

    Examples:
        >>> _bend_limit(_rectangle(-9, -2, -3, 2), [_rectangle(-2, -2, 10, 2)])
        113
    """
    for angle in range(181):
        if any(_overlap(upper, _turn(area, radians(angle))) for area in forearm):
            return angle
    raise ValueError("The forearm must meet the upper arm before it folds back along A")


def _roll_arm(d: dict, diameter: float, forearm: bpy.types.Object, finishes: tuple) -> None:
    """Fit both half rolls of one diameter, find where the forearm stops and hide the parts from the render."""
    sheet, card, inset, width = d["sheet_thickness"], d["card_thickness"], d["inset"], d["width"]
    reach = d["length"] - 2 * inset
    upper, tab = _upper_arm(d, diameter, finishes)
    lower, overlap = _forearm(d, diameter, finishes)
    if min(tab, overlap) < d["tape_tab"]:
        raise ValueError("Leave enough tape on the sheet beside A and overlapping itself under B")
    upper_area = _footprint(upper, sheet + card / 2)
    lower_area = _footprint(lower, sheet + 1.5 * card)
    if upper_area[0][0] < inset - d["length"]:
        raise ValueError("Keep the upper-arm shell and its bands on A")
    tail = -upper_area[1][0] - hypot(inset, width / 2)
    pencil = reach - PENCIL_RADIUS - lower_area[1][0]
    if tail < MIN_TAIL_GAP or pencil < MIN_PENCIL_GAP or lower_area[0][0] < d["head_radius"]:
        raise ValueError("Keep both shells clear of the pin, the swing of B behind it and the pencil")
    offset = d["length"] / 2 - inset
    strip = _rectangle(
        min(v.co.x for v in forearm.data.vertices) + offset,
        min(v.co.y for v in forearm.data.vertices),
        max(v.co.x for v in forearm.data.vertices) + offset,
        max(v.co.y for v in forearm.data.vertices),
    )
    limit = _bend_limit(upper_area, [strip, lower_area])
    if limit <= max(d["angles_deg"]):
        raise ValueError("The shells must leave B free to turn from right to straight up")
    top = max(p.z for p in _vertices(upper[0])) - sheet
    beyond = max(p.y for p in _vertices(upper[0])) - width / 2
    for part in lower:
        part.rotation_euler.z = forearm.rotation_euler.z
    for part in upper + lower:
        part.hide_render = True
        part.hide_set(True)
    stop = radians(limit)
    print(
        f"Roll {diameter:g} cm: arch top {top:.3f} cm above the sheet, {beyond:.3f} cm past each strip edge; "
        f"tape {tab:.2f} cm on the sheet beside A, {overlap:.2f} cm overlap under B; "
        f"gaps {tail:.2f} cm to the swing behind the pin, {pencil:.2f} cm to the pencil; "
        f"B meets the upper arm at {limit} degrees, wrist ({reach * cos(stop):.3f}, {reach * sin(stop):.3f}) cm"
    )


def _roll_arms(d: dict, forearm: bpy.types.Object) -> None:
    """Check the optional toilet-roll arm for the narrowest and widest roll."""
    if d["roll_length"] < max(d["shell_lengths"]):
        raise ValueError("Each half roll must be at least as long as the shell cut from it")
    roll = material("Toilet roll", (0.62, 0.42, 0.24), (14, 14, 14), 0.006)
    tape = material("Yellow tape", (1, 0.7, 0.05), (20, 20, 20), 0.003)
    for diameter in d["roll_diameters"]:
        _roll_arm(d, diameter, forearm, (roll, tape))


def _punch(part, x, radius):
    """Cut through the unrotated layer so the hole follows the strip when it turns."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=1, location=(x, 0, part.location.z))
    cutter = bpy.context.object
    cut = part.modifiers.new("Pencil hole", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _vertices(part):
    """Return all mesh vertices after placement in the scene."""
    bpy.context.view_layer.update()
    return [part.matrix_world @ v.co for v in part.data.vertices]


def _hole(points, near, radius, bottom, top):
    """Locate both rims of a through hole and measure its centre in the paper plane."""
    rim = [p for p in points if (p.xy - near).length < 2 * radius]
    if len(rim) < 128:
        raise ValueError("Both circular rims must survive the cut")
    centre = sum((p.xy for p in rim), Vector((0, 0))) / len(rim)
    check_length("Hole position", (centre - near).length, 0)
    check_length("Lower face", min(p.z for p in rim), bottom)
    check_length("Upper face", max(p.z for p in rim), top)
    for p in rim:
        check_length("Hole radius", (p.xy - centre).length, radius)
    return centre


def _fastener(d, stack):
    """Fit the shank through the layers and check that tape covers both open tabs."""
    stem, hole, head = d["pin_radius"], d["hole_radius"], d["head_radius"]
    length = d["pin_length"] - stack
    if not 0 < stem < hole < head < d["inset"] or not head < length < d["tape_length"] / 2:
        raise ValueError("Allow a turning gap, a head wider than the hole and tape beyond both tabs")
    brass = material("Brass", (0.95, 0.48, 0.045), (9, 9, 9), 0.002, 0.24)
    brass.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.68
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=stem, depth=stack, location=(0, 0, stack / 2))
    shaft = bpy.context.object
    shaft.data.materials.append(brass)
    points = _vertices(shaft)
    check_length("Shank reaches underside", min(p.z for p in points), 0)
    check_length("Shank reaches top", max(p.z for p in points), stack)
    check_length("Shank clearance", hole - max(p.xy.length for p in points), hole - stem)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=head, location=(0, 0, stack + 0.09))
    cap = bpy.context.object
    cap.scale.z = 0.09 / head
    cap.data.materials.append(brass)
    bpy.ops.object.shade_smooth()
    check_length("Head contact", min(p.z for p in _vertices(cap)), stack)
    tape = material("Masking tape", (1, 0.7, 0.05), (20, 20, 20), 0.003)
    cover = box("Tape under sheet", (0, 0, -0.035), (d["tape_length"], 1.5, 0.01), tape, 0)
    for side in (-1, 1):
        tab = box("Bent tab", (side * length / 2, 0, -0.015), (length, 2 * stem, 0.03), brass, 0)
        reach = max(side * p.x for p in _vertices(tab))
        if reach >= max(side * p.x for p in _vertices(cover)):
            raise ValueError("A pin end extends beyond its protective tape")
        check_length("Pin length", reach + stack, d["pin_length"])
    print(
        f"Pin: stack {stack:g} cm, radial gap {hole - stem:g} cm, tape beyond tabs {d['tape_length'] / 2 - length:g} cm"
    )


def _pencil(z, ink):
    """Rest a short sharpened pencil beside the assembly for scale."""
    paint = material("Red lacquer", (0.78, 0.033, 0.012), (1, 5, 5), 0.002, 0.36)
    wood = material("Cedar", (0.85, 0.53, 0.26), (16, 16, 0.6), 0.006)
    for start, end, r1, r2, finish, sides in [
        (-1.5, -1.15, 0, 0.08, ink, 32),
        (-1.15, 0, 0.08, 0.38, wood, 32),
        (0, 8.6, 0.38, 0.38, paint, 6),
        (8.6, 8.8, 0.38, 0.38, ink, 6),
        (8.8, 9.3, 0.38, 0.38, paint, 6),
    ]:
        bpy.ops.mesh.primitive_cone_add(
            vertices=sides,
            radius1=r1,
            radius2=r2,
            depth=end - start,
            location=((start + end) / 2, -4.4, z + 0.38),
            rotation=(0, pi / 2, 0),
        )
        bpy.context.object.data.materials.append(finish)


def assemble() -> None:
    """Check all three bends around one pin and retain the diagonal pose for the camera."""
    d = dimensions()
    length, width, inset = d["length"], d["width"], d["inset"]
    offset, reach = length / 2 - inset, length - 2 * inset
    sheet, card, radius = d["sheet_thickness"], d["card_thickness"], d["hole_radius"]
    if d["angles_deg"] != [0, 45, 90] or not 0 < radius < inset == width / 2 < length / 2:
        raise ValueError("Centre the holes in the end squares and use the three directions on the card")
    paper = material("Ivory paper", (0.87, 0.87, 0.81), (32, 32, 32), 0.003)
    teal = material("Teal card", (0.012, 0.31, 0.33), (17, 17, 17), 0.009)
    ochre = material("Orange card", (0.96, 0.33, 0.035), (20, 20, 20), 0.009)
    ink = material("Graphite", (0.014, 0.02, 0.038), (22, 22, 22), 0.001)
    desk = material("Blue desk", (0.035, 0.13, 0.26), (2, 17, 10), 0.009)
    box("Table", (0, 0, -0.54), (64, 64, 1), desk, 0)
    page = box("Landscape A4", (0, 0, sheet / 2), (*d["sheet"], sheet), paper, 0)
    arm = box("Upper arm", (-offset, 0, sheet + card / 2), (length, width, card), teal, 0)
    forearm = box("Forearm", (offset, 0, sheet + 1.5 * card), (length, width, card), ochre, 0)
    for layer in (page, arm, forearm):
        _punch(layer, 0, radius)
    _punch(forearm, reach, radius)
    edges = _vertices(page)
    pivot = _hole(edges, Vector((0, 0)), radius, 0, sheet)
    upper = _vertices(arm)
    _hole(upper, pivot, radius, sheet, sheet + card)
    check_length("Upper arm inset", max(p.x for p in upper), inset)
    check_length("Upper arm length", max(p.x for p in upper) - min(p.x for p in upper), length)
    _fastener(d, sheet + 2 * card)
    right, diagonal, up = d["angles_deg"]
    for angle in (right, up, diagonal):
        turn = radians(angle)
        direction = Vector((cos(turn), sin(turn)))
        forearm.rotation_euler.z = turn
        forearm.location.xy = offset * direction
        points = _vertices(forearm)
        elbow = _hole(points, pivot, radius, sheet + card, sheet + 2 * card)
        wrist = _hole(points, reach * direction, radius, sheet + card, sheet + 2 * card)
        distance = (wrist - elbow).length
        check_length("Elbow to wrist", distance, reach)
        check_length("Wrist inset", max(p.xy.dot(direction) for p in points) - distance, inset)
        for axis in (0, 1):
            if max(abs(p[axis]) for p in points + upper) > max(p[axis] for p in edges):
                raise ValueError("Keep both strips on the sheet")
        print(f"B at {angle} degrees: wrist ({wrist.x:.3f}, {wrist.y:.3f}) cm, reach {distance:.3f} cm")
    for strip, letter in ((arm, "A"), (forearm, "B")):
        bpy.ops.object.text_add(location=strip.location + Vector((0, 0, card / 2 + 0.001)))
        label = bpy.context.object
        label.rotation_euler.z = strip.rotation_euler.z
        label.data.body = letter
        label.data.size = 2.2
        label.data.align_x = label.data.align_y = "CENTER"
        label.data.materials.append(ink)
    _roll_arms(d, forearm)
    _pencil(sheet, ink)
    light((-8, -8, 16), Vector((0, 0, 0)), 3300, 9)
    light((10, 4, 10), Vector((0, 0, 0)), 1350, 10)
