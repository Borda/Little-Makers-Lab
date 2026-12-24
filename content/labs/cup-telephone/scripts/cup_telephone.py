"""Build two paper telephone cups joined by a cotton cord.

Purpose: Show the contact between the cup bottoms, cord and paper-clip anchors in a compact tabletop view.
    Also measure the optional can telephone: two taped food cans with nail holes on a cord of the same length.
Scope: Dimensions are in centimetres. The opening uses the full cord coiled on the table. Straight and sagging
    trial spans are measured separately. These geometry checks place the parts and do not estimate speech clarity.
    The can telephone is checked for the smallest and largest assumed can and hidden from the opening render.
Usage: Run make model cup-telephone or make render cup-telephone from the repository root.
Outputs: Add the cups, cord, anchors, table and lighting to the shared studio scene.
    Report the can hole, clip clearance, rim tape cover, tape pieces and the nail length above the seam ring.
Failure: Reject a cord that cannot pass through the holes, anchors that cannot rest against the bases and cord
    geometry that disagrees with the trial dimensions.
    Reject a can whose clip cannot straddle the burr, whose rim tape is too narrow or whose nail is too short.
Used by: The model and render workflow for the cup telephone lab.
"""

from itertools import pairwise
from math import atan2, ceil, cos, isclose, pi, sin

import bpy
from geometry import check_length, mesh_extent, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Radius of the paper-clip steel wire, the same as in the cup anchors.
CLIP_RADIUS = 0.055
#: Thickness of the folded rim tape, drawn as one layer on each side of the can wall.
TAPE_THICKNESS = 0.01
#: Smallest tape cover on each side of the can rim, so the folded tape hides the whole cut edge.
MIN_TAPE_COVER = 0.5
#: Shortest part of the nail left above the base seam, so the hammer meets the nail head and not the can.
MIN_NAIL_ABOVE_SEAM = 1.0
#: Thickness of the wooden board that carries the upturned can while an adult pierces it.
BOARD_THICKNESS = 2.0


def _wire(name, points, radius, finish):
    """Make a round strand following the checked centreline."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    trace = curve.splines.new("POLY")
    trace.points.add(len(points) - 1)
    for point, position in zip(trace.points, points):
        point.co = (*position, 1)
    strand = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(strand)
    strand.data.materials.append(finish)
    return trace.calc_length()


def _cup(d, base, direction, finish, steel):
    """Revolve the cup shell and fit the clip inside the central hole."""
    radial = Vector((-direction.y, direction.x, 0))
    radial.normalize()
    up = direction.cross(radial).normalized()
    base_radius, rim_radius, height = (d[key] for key in ("base_radius", "rim_radius", "cup_height"))
    wall, floor, hole = (d[key] for key in ("paper", "base", "hole_radius"))
    profile = [
        (hole, 0),
        (base_radius, 0),
        (rim_radius, height),
        (rim_radius + 0.06, height + 0.06),
        (rim_radius, height + 0.13),
        (rim_radius - 0.10, height + 0.08),
        (rim_radius - wall, height - 0.14),
        (base_radius - wall, floor),
        (hole, floor),
    ]
    segment_count = 64
    angles = [2 * pi * index / segment_count for index in range(segment_count)]
    vertices = [
        base + level * direction + radius * (cos(angle) * radial + sin(angle) * up)
        for radius, level in profile
        for angle in angles
    ]
    faces = []
    for ring in range(len(profile)):
        inner = ring * segment_count
        outer = (ring + 1) % len(profile) * segment_count
        for step in range(segment_count):
            following = (step + 1) % segment_count
            faces.append((inner + step, outer + step, outer + following, inner + following))
    mesh = bpy.data.meshes.new("Paper cup shell")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Paper cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True

    # A laid-flat clip crosses the paper opening and leaves room inside the bottom.
    clip_radius = 0.055
    clip_points = [
        base
        + (floor + clip_radius) * direction
        + d["clip_width"] / 2 * cos(angle) * radial
        + d["clip_length"] / 2 * sin(angle) * up
        for angle in [index * pi / 40 for index in range(83)]
    ]
    _wire("Paper clip", clip_points, clip_radius, steel)
    measured_hole = min((vertex.co - base).length for vertex in mesh.vertices)
    if not d["cord_radius"] < measured_hole < d["clip_width"] / 2:
        raise ValueError(f"Cord and clip do not fit measured hole radius {measured_hole:g} cm")
    clip_extent = max((point - base - (floor + clip_radius) * direction).length for point in clip_points)
    if clip_extent + clip_radius >= base_radius - wall:
        raise ValueError("Paper clip protrudes past the cup bottom")
    return base + (floor + clip_radius) * direction


def _basis(direction: Vector) -> tuple[Vector, Vector]:
    """Return two unit vectors across an axis that may point in any direction.

    Args:
        direction: Unit vector along the can axis, from the base towards the open end.

    Returns:
        Two perpendicular unit vectors at right angles to the axis.

    Examples:
        >>> radial, up = _basis(Vector((0, 0, -1)))  # doctest: +SKIP
    """
    radial = direction.orthogonal().normalized()
    return radial, direction.cross(radial).normalized()


def _revolve(name: str, profile: list, base: Vector, direction: Vector, finish: bpy.types.Material) -> bpy.types.Object:
    """Turn a closed outline of radius and level pairs about the axis through the base.

    Args:
        name: Blender object name.
        profile: Closed outline as (radius, level) pairs in centimetres, level measured along the axis.
        base: Centre of the outer base panel, where the cord leaves the can.
        direction: Unit vector along the axis, from the base towards the open end.
        finish: Surface material.

    Returns:
        The revolved mesh object in world coordinates.

    Examples:
        >>> shell = _revolve("Can", [(0.15, 0), (3, 0), (3, 9), (0.15, 9)], base, axis, tin)  # doctest: +SKIP
    """
    radial, up = _basis(direction)
    sides = 64
    angles = [2 * pi * index / sides for index in range(sides)]
    vertices = [
        base + level * direction + radius * (cos(angle) * radial + sin(angle) * up)
        for radius, level in profile
        for angle in angles
    ]
    faces: list[tuple[int, int, int, int]] = []
    for ring in range(len(profile)):
        inner, outer = ring * sides, (ring + 1) % len(profile) * sides
        faces.extend((inner + s, outer + s, outer + (s + 1) % sides, inner + (s + 1) % sides) for s in range(sides))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _can_profile(d: dict, diameter: float) -> list[tuple[float, float]]:
    """Outline half a food can wall with a recessed base panel and the burr left by the nail.

    The nail goes in from outside, so the torn edge of the hole stands up inside the can under the clip.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outside diameter of the can.

    Returns:
        Closed outline as (radius, level) pairs. Level 0 is the outer base panel.

    Examples:
        >>> outline = _can_profile(d, 7.3)  # doctest: +SKIP
    """
    radius, sheet, hole = diameter / 2, d["can_sheet"], d["nail_radius"]
    panel = radius - d["base_seam"]
    recess, top = d["base_recess"], d["can_height"] - d["base_recess"]
    lip, rise = d["burr"]
    return [
        (hole, 0),
        (panel, 0),
        (panel, -recess),
        (radius, -recess),
        (radius, top),
        (radius - sheet, top),
        (radius - sheet, sheet),
        (hole + lip, sheet),
        (hole, sheet + rise),
    ]


def _rim_tape(d: dict, diameter: float) -> tuple[list[tuple[float, float]], float, int]:
    """Fold the tape over the rim and count the short pieces that cover it all round.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outside diameter of the can.

    Returns:
        The tape outline, its cover on each side of the rim and the number of pieces.

    Raises:
        ValueError: If the folded tape leaves less than the minimum cover on either side of the cut edge.

    Examples:
        >>> outline, cover, pieces = _rim_tape(d, 7.3)  # doctest: +SKIP
    """
    width, piece = d["rim_tape"]
    radius, sheet = diameter / 2, d["can_sheet"]
    top = d["can_height"] - d["base_recess"]
    cover = (width - sheet) / 2
    if cover < MIN_TAPE_COVER:
        raise ValueError(f"Rim tape covers {cover:g} cm on each side, at least {MIN_TAPE_COVER} cm is needed")
    pieces = ceil(pi * diameter / (piece - d["tape_overlap"]))
    outside, inside = radius + TAPE_THICKNESS, radius - sheet - TAPE_THICKNESS
    outline = [
        (radius, top - cover),
        (outside, top - cover),
        (outside, top + TAPE_THICKNESS),
        (inside, top + TAPE_THICKNESS),
        (inside, top - cover),
        (radius - sheet, top - cover),
        (radius - sheet, top),
        (radius, top),
    ]
    return outline, cover, pieces


def _check_can_anchor(d: dict, diameter: float, shell: bpy.types.Object, base: Vector, direction: Vector) -> float:
    """Check the measured nail hole and the clip lying flat across it.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outside diameter of the can.
        shell: The can mesh in world coordinates.
        base: Centre of the outer base panel.
        direction: Unit vector along the can axis.

    Returns:
        Clearance between the end of the clip and the edge of the flat base panel.

    Raises:
        ValueError: If the cord cannot pass the hole, the clip cannot straddle the burr or it leaves the base panel.

    Examples:
        >>> spare = _check_can_anchor(d, 7.3, shell, base, axis)  # doctest: +SKIP
    """
    offsets = [vertex.co - base for vertex in shell.data.vertices]
    hole = min((offset - offset.dot(direction) * direction).length for offset in offsets)
    if not d["cord_radius"] < hole < d["clip_width"] / 2:
        raise ValueError(f"Cord and clip do not fit the measured nail hole radius {hole:g} cm")
    if d["nail_radius"] + d["burr"][0] >= d["clip_width"] / 2 - CLIP_RADIUS:
        raise ValueError("The clip wires must lie outside the burr round the nail hole")
    spare = diameter / 2 - d["base_seam"] - (d["clip_length"] / 2 + CLIP_RADIUS)
    if spare <= 0:
        raise ValueError("The clip must lie flat inside the base panel")
    return spare


def _can(d: dict, diameter: float, base: Vector, direction: Vector, finishes: tuple) -> tuple[Vector, float]:
    """Build one taped can with its clip and return the point where the cord ties on.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outside diameter of the can.
        base: Centre of the outer base panel.
        direction: Unit vector along the can axis, from the base towards the open end.
        finishes: Materials for the can, the tape and the clip.

    Returns:
        The clip centre inside the can, which anchors the cord, and the clip clearance inside the base panel.

    Examples:
        >>> anchor, spare = _can(d, 7.3, base, axis, (tin, tape, steel))  # doctest: +SKIP
    """
    tin, tape, steel = finishes
    shell = _revolve("Food can", _can_profile(d, diameter), base, direction, tin)
    outline, _, _ = _rim_tape(d, diameter)
    _revolve("Rim tape", outline, base, direction, tape)
    spare = _check_can_anchor(d, diameter, shell, base, direction)
    radial, up = _basis(direction)
    centre = base + (d["can_sheet"] + CLIP_RADIUS) * direction
    clip = [
        centre + d["clip_width"] / 2 * cos(angle) * radial + d["clip_length"] / 2 * sin(angle) * up
        for angle in [index * pi / 40 for index in range(83)]
    ]
    _wire("Can clip", clip, CLIP_RADIUS, steel)
    return centre, spare


def _check_piercing(d: dict, diameter: float, origin: Vector, finishes: tuple) -> float:
    """Stand the can upside down on a wooden board and check the nail against the base seam.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outside diameter of the can.
        origin: Centre of the board's underside.
        finishes: Materials for the can and the board.

    Returns:
        Length of nail left above the seam ring when its point rests on the base panel.

    Raises:
        ValueError: If the rim does not rest on the board or the nail head would sit too low for the hammer.

    Examples:
        >>> standing = _check_piercing(d, 7.3, Vector((0, 60, 0)), (tin, wood))  # doctest: +SKIP
    """
    tin, wood = finishes
    board_top = origin.z + BOARD_THICKNESS
    side = diameter + 6
    box(
        "Piercing board", (origin.x, origin.y, origin.z + BOARD_THICKNESS / 2), (side, side, BOARD_THICKNESS), wood, 0.2
    )
    base = Vector((origin.x, origin.y, board_top + d["can_height"] - d["base_recess"]))
    shell = _revolve("Upturned can", _can_profile(d, diameter), base, Vector((0, 0, -1)), tin)
    low, high = mesh_extent(shell, 2)
    check_length("Upturned can rim above the board", low - board_top, 0)
    check_length("Upturned can height", high - low, d["can_height"])
    standing = d["nail_length"] - (high - base.z)
    if standing < MIN_NAIL_ABOVE_SEAM:
        raise ValueError(f"The nail stands {standing:g} cm above the seam, at least {MIN_NAIL_ABOVE_SEAM} cm is needed")
    return standing


def _can_phones(d: dict, steel: bpy.types.Material, cotton: bpy.types.Material) -> None:
    """Check the can telephone for the smallest and largest can, then hide it from the render.

    Each can pair hangs on a straight cord of the same free length as the cup telephone.

    Args:
        d: Lab dimensions in centimetres.
        steel: Material for the paper clips.
        cotton: Material for the cord.

    Raises:
        ValueError: If a can or its cord fails any fit check.

    Examples:
        >>> _can_phones(d, steel, cotton)  # doctest: +SKIP
    """
    tin = material("Tinplate can", (0.62, 0.63, 0.64), (30, 30, 30), 0.002, 0.25)
    tape = material("Yellow tape", (0.95, 0.75, 0.10), (12, 12, 12), 0.004)
    wood = material("Beech board", (0.62, 0.42, 0.24), (8, 40, 8), 0.012)
    before = set(bpy.data.objects)
    length = d["length"]
    for index, diameter in enumerate(d["can_diameters"]):
        y = 40 + 20 * index
        bases = [Vector((-length / 2, y, 5)), Vector((length / 2, y, 5))]
        directions = [Vector((-1, 0, 0)), Vector((1, 0, 0))]
        fitted = [_can(d, diameter, b, v, (tin, tape, steel)) for b, v in zip(bases, directions, strict=True)]
        anchors, spare = [anchor for anchor, _ in fitted], fitted[0][1]
        span = (bases[1] - bases[0]).length
        check_length("Can telephone free cord", span, length)
        corded = _wire("Can cord", [anchors[0], *bases, anchors[1]], d["cord_radius"], cotton)
        expected = span + 2 * (d["can_sheet"] + CLIP_RADIUS)
        # Blender measures curves in single precision, so allow the same 0.002 cm as the cup cord.
        if not isclose(corded, expected, abs_tol=0.002):
            raise ValueError(f"Can telephone cord: {corded:.3f} cm, expected {expected:.3f} cm")
        hole = d["nail_radius"]
        _, cover, pieces = _rim_tape(d, diameter)
        standing = _check_piercing(d, diameter, Vector((0, y, 0)), (tin, wood))
        print(
            f"Can telephone, {diameter:g} cm can: {span:g} cm free cord as in the cup telephone, "
            f"{20 * hole:.1f} mm nail hole for a {20 * d['cord_radius']:.1f} mm cord, "
            f"clip {spare:.2f} cm inside the base panel and clear of the {d['burr'][0]:g} cm burr, "
            f"rim tape {cover:.2f} cm on each side in {pieces} pieces of {d['rim_tape'][1]:g} cm, "
            f"nail {standing:.1f} cm above the seam ring"
        )
    for part in set(bpy.data.objects) - before:
        part.hide_render = True
        part.hide_set(True)


def assemble() -> None:
    """Check all spans, then stage the actual cord with both complete cups."""
    d = dimensions()
    length, slack = d["length"], d["slack_span"]
    if not 0 < slack < length:
        raise ValueError("A sagging cord needs a shorter span than the taut cord")

    blue = material("Ocean-blue paper", (0.036, 0.43, 0.66), (8, 8, 10), 0.003)
    orange = material("Apricot paper", (0.91, 0.30, 0.11), (8, 8, 10), 0.003)
    cotton = material("Indigo cotton", (0.12, 0.07, 0.26), (10, 10, 25), 0.012)
    steel = material("Clip steel", (0.50, 0.52, 0.55), (21, 21, 21), 0.002, 0.27)
    # A cup on its side rests on its base edge and its rolled rim, so the axis leans down towards the base.
    lean = atan2(d["rim_radius"] + 0.06 - d["base_radius"], d["cup_height"] + 0.06)
    directions = [
        Vector((side * 0.81, -0.59, 0)).normalized() * cos(lean) + Vector((0, 0, sin(lean))) for side in (-1, 1)
    ]
    bases = [Vector((x, 0, d["base_radius"] * cos(lean))) for x in (-11, 11)]
    anchors = [
        _cup(d, base, direction, finish, steel) for base, direction, finish in zip(bases, directions, (orange, blue))
    ]

    # Use the same free length in both trial layouts. A sampled parabola represents sag only.
    taut = (Vector((length, 0, 0)) - Vector((0, 0, 0))).length
    sag_min, sag_max = 0.0, length / 2
    for _ in range(28):
        sag = (sag_min + sag_max) / 2
        trial = [Vector((slack * t, 0, -4 * sag * t * (1 - t))) for t in (i / 80 for i in range(81))]
        measured = sum((right - left).length for left, right in pairwise(trial))
        if measured < length:
            sag_min = sag
        else:
            sag_max = sag
    if not isclose(measured, taut, abs_tol=0.001):
        raise ValueError(f"Sagging cord: {measured:.3f} cm, expected {taut:.3f} cm")

    # Stage a readable coil between the cups, with measured leads to both bases.
    inner, outer = 1.0, 9.0
    for _ in range(28):
        radius = (inner + outer) / 2
        coil = [
            Vector((loop * cos(angle) + 0.5 * sin(0.31 * angle), 0.94 * loop * sin(angle) - 0.5, 0.13 + 0.0024 * index))
            for index in range(361)
            for angle in (pi - 11 * pi * index / 360,)
            for loop in (radius * (1 + 0.11 * sin(0.63 * angle) + 0.05 * sin(2.3 * angle)),)
        ]
        free_cord = [bases[0], *coil, bases[1]]
        coiled = sum((right - left).length for left, right in pairwise(free_cord))
        if coiled < length:
            inner = radius
        else:
            outer = radius
    coiled = _wire("Cotton cord", [anchors[0], *free_cord, anchors[1]], d["cord_radius"], cotton)
    expected = length + sum((anchor - base).length for anchor, base in zip(anchors, bases))
    if not isclose(coiled, expected, abs_tol=0.002):
        raise ValueError(f"Finished cord: {coiled:.3f} cm, expected {expected:.3f} cm")
    print(
        f"Cup fit verified: {taut:g} cm taut span, sagging span {slack:g} cm with {sag:.1f} cm drop, matching returned taut trial."
    )
    _can_phones(d, steel, cotton)

    surface = material("Warm ivory tabletop", (0.74, 0.65, 0.47), (12, 12, 12), 0.011)
    box("Table", (0, 0, -1), (250, 140, 2), surface, 0.18)
    light((-20, -8, 33), (0, 0, 2), 17500, 25)
    light((17, 12, 27), (0, 0, 2), 10500, 24)
