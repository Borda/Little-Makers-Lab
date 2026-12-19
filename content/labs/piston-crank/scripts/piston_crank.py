"""Model a hand-turned cardboard crank, connecting rod and guided piston.

Purpose: Check the assembled layers and compare the two pin offsets in the printable activity.
Scope: Use centimetres from out/geometry.json. Sample rigid poses and measure the guide clearances
    and end positions. Fasteners use a cylindrical envelope through each punched hole. Card flex,
    friction and the slight unevenness of the folded legs under the base are outside this model.
Usage: Run make model piston-crank or make render piston-crank from the repository root.
Outputs: Populate the shared Blender studio with a single raised crank pose and log the fit results.
Failure: Reject dimensions that cannot accommodate the full slider travel or the fastener stack.
Used by: The local book builder via tools/studio.py.
"""

from math import asin, atan2, cos, dist, isclose, pi, sin, sqrt

import bpy
from geometry import flat_disc, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Smallest sideways gap between the rod and the inside of the roll, in centimetres.
MIN_BORE_GAP = 0.1
#: Shortest length of piston that stays inside the roll, so the roll keeps it straight.
MIN_ENGAGEMENT = 3.0
#: Smallest gap between the lid and the rails or the roll.
MIN_LID_GAP = 0.2
#: Space under the roll piston for the folded pin legs and their tape.
LEG_SPACE = 0.1
#: Length of cotton bud above the rod, so a hand can hold it as a handle.
MIN_HANDLE = 0.5
#: Distance kept between the drawn eye and the closed end of the slot, so the eye stays in view.
EYE_MARGIN = 0.3
#: Distance kept between the drawn eye and the open end of the roll, so each mark lands on the roll.
MOUTH_MARGIN = 0.2
#: Shortest folded leg that still holds a split pin.
MIN_LEG = 0.35


def _round_part(name, x, y, z, radius, height, finish):
    """Create a vertical cylinder for a punch, pin or round head."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=height, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    if finish:
        obj.data.materials.append(finish)
    return obj


def _ink_shape(name, x, y, z, outline, finish):
    """Lay a flat patch of marker colour on top of the cardboard."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x + u, y + v, z) for u, v in outline], [], [tuple(range(len(outline)))])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _punch(part, x, d):
    """Punch a through-hole at a local offset before moving the cardboard."""
    tool = _round_part(
        "Punch", part.location.x + x, part.location.y, part.location.z, d["hole"] / 2, 2 * d["card"], None
    )
    cut = part.modifiers.new("Pin hole", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.object = tool
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_move_to_index(modifier=cut.name, index=0)
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(tool, do_unlink=True)


def _pin(x, y, bottom, top, d, metal, tape):
    """Fold the unused leg length across the underside and cover it with tape."""
    if not d["pin_width"] < d["hole"] < 2 * d["head_radius"]:
        raise ValueError("The pin must turn in the hole without losing its head")
    shaft = top - bottom
    leg = d["pin_length"] - shaft
    if not 0.35 < leg < 1:
        raise ValueError("Pin legs must fold flat within the part")
    _round_part("Pin", x, y, (top + bottom) / 2, d["pin_width"] / 2, shaft, metal)
    head = _round_part("Brass head", x, y, top + d["head_height"] / 2, d["head_radius"], d["head_height"], metal)
    bevel = head.modifiers.new("Smooth rim", "BEVEL")
    bevel.width = 0.05
    bevel.segments = 4
    box("Spread legs", (x, y, bottom - 0.015), (0.18, 2 * leg, 0.03), metal, 0.01)
    box("Safety tape", (x, y, bottom - 0.04), (0.7, 2 * leg + 0.12, 0.02), tape, 0.005)
    return head


def _check(label, measured, expected):
    """Allow only Blender's coordinate rounding when comparing centimetres."""
    if not isclose(measured, expected, abs_tol=1e-5):
        raise ValueError(f"{label}: measured {measured} cm, expected {expected} cm")


def _tube(name: str, centre: tuple, radius: float, wall: float, length: float, surface, *, along_x: bool):
    """Model an open cardboard roll or a lid rim as a closed tube mesh.

    Args:
        name: Blender object name.
        centre: Centre of the tube in centimetres.
        radius: Outer radius.
        wall: Wall thickness.
        length: Length along the tube's axis.
        surface: Material for the tube.
        along_x: Lay the tube on its side along the base when true, stand it upright otherwise.

    Returns:
        The tube with outer, inner and both end faces.
    """
    sides = 64
    cx, cy, cz = centre
    vertices = []
    for r, u in (
        (radius, -length / 2),
        (radius, length / 2),
        (radius - wall, length / 2),
        (radius - wall, -length / 2),
    ):
        for i in range(sides):
            a, b = r * cos(2 * pi * i / sides), r * sin(2 * pi * i / sides)
            vertices.append((cx + u, cy + a, cz + b) if along_x else (cx + a, cy + b, cz + u))
    faces: list[tuple[int, int, int, int]] = []
    for loop in range(4):
        start, end = loop * sides, (loop + 1) % 4 * sides
        faces.extend((start + i, start + (i + 1) % sides, end + (i + 1) % sides, end + i) for i in range(sides))
    return mesh_object(name, vertices, faces, surface)


def _open_channel(name: str, span: tuple, radius: float, wall: float, axis: float, slot: float, surface):
    """Model the slotted part of a roll lying on its side, open along the top between two centred x positions.

    Args:
        name: Blender object name.
        span: Start and end of the channel along the base.
        radius: Outer radius of the roll.
        wall: Wall thickness.
        axis: Height of the roll's axis.
        slot: Width of the opening along the top.
        surface: Material for the card.

    Returns:
        A closed mesh with both cut edges, the outer and inner faces and both ends.
    """
    steps = 48
    loops = []
    for r in (radius, radius - wall):
        gap = asin(slot / 2 / r)
        loops.append([gap + (2 * pi - 2 * gap) * i / steps for i in range(steps + 1)])
    rows = [
        [
            (x, r * sin(a), axis + r * cos(a))
            for r, angles in zip((radius, radius - wall), loops, strict=True)
            for a in angles
        ]
        for x in span
    ]
    vertices = rows[0] + rows[1]
    count = steps + 1
    shift = 2 * count
    faces: list[tuple[int, ...]] = []
    for i in range(steps):
        for ring in (0, count):
            faces.append((ring + i, ring + i + 1, shift + ring + i + 1, shift + ring + i))
        for end in (0, shift):
            faces.append((end + i, end + count + i, end + count + i + 1, end + i + 1))
    for edge in (0, steps):
        faces.append((edge, count + edge, shift + count + edge, shift + edge))
    return mesh_object(name, vertices, faces, surface)


def _bore_reach(part, axis: float) -> float:
    """Measure the largest distance of a part's vertices from the roll's axis."""
    shape = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [shape.matrix_world @ vertex.co for vertex in shape.data.vertices]
    return max(sqrt(point.y**2 + (point.z - axis) ** 2) for point in points)


def _rod_reach(crank: tuple, joint: tuple, d: dict, mouth: float) -> float:
    """Find how far the rod outline reaches sideways to the right of the roll's mouth.

    Args:
        crank: Plan position of the crank pin from the left edge of the base.
        joint: Plan position of the piston pin.
        d: Lab dimensions in centimetres.
        mouth: Distance of the roll's open end from the left edge of the base.

    Returns:
        The largest distance from the centre line of any part of the rod inside the roll, or 0.

    Examples:
        >>> _rod_reach((9, 0), (19, 0), {"rod_inset": 1, "rod": [12, 2]}, 14)
        1.0
    """
    (cx, cy), (jx, jy) = crank, joint
    length = dist(crank, joint)
    ux, uy = (jx - cx) / length, (jy - cy) / length
    half, inset = d["rod"][1] / 2, d["rod_inset"]
    ends = ((cx - ux * inset, cy - uy * inset), (jx + ux * inset, jy + uy * inset))
    near, far = ([(ex - side * half * uy, ey + side * half * ux) for side in (-1, 1)] for ex, ey in ends)
    outline = [near[0], near[1], far[1], far[0]]
    reach = [abs(y) for x, y in outline if x >= mouth]
    for (x0, y0), (x1, y1) in zip(outline, outline[1:] + outline[:1], strict=True):
        if (x0 - mouth) * (x1 - mouth) < 0:
            reach.append(abs(y0 + (mouth - x0) * (y1 - y0) / (x1 - x0)))
    return max(reach, default=0.0)


def _check_lid(d: dict) -> tuple[float, float]:
    """Keep each lid clear of the rails, the roll, the base edges and the squares at B.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        The distance from O to the nearest rail corner and the folded leg of the pivot pin.

    Raises:
        ValueError: If a lid catches a rail or the roll, overhangs the base or is too small for B.
    """
    width, depth = d["board"]
    corner = dist((d["origin"], 0), (width - d["rail"][0], d["channel"] / 2))
    mouth = width - d["fish_from_right"] - d["roll_length"]
    for size in d["lid_diameters"]:
        radius = size / 2
        if radius + MIN_LID_GAP > min(corner, mouth - d["origin"]):
            raise ValueError("The lid catches a rail or the roll")
        if radius > min(d["origin"], depth / 2):
            raise ValueError("The lid overhangs the base")
        if max(d["offsets"]) + d["spacer"] / sqrt(2) > radius - d["lid_wall"]:
            raise ValueError("A square at B overhangs the lid rim")
    leg = d["pin_length"] - d["lid_wall"] - d["card"]
    if leg <= MIN_LEG:
        raise ValueError("The pivot pin is too short for the lid and the base")
    return corner, leg


def _roll_build(d: dict, outer: float, land: float, finishes: tuple) -> dict:
    """Build one roll, its piston and the lid crank stack, then measure the heights that set the rod level.

    Args:
        d: Lab dimensions in centimetres.
        outer: Outer diameter of the roll.
        land: Height of the top of the base.
        finishes: Card, piston, lid and cotton materials.

    Returns:
        Measured heights and counts for the pose checks and the log.

    Raises:
        ValueError: If the piston does not fit the roll or the rod cannot lie level above the lid rim.
    """
    kraft, blue, plastic, cotton = finishes
    width, t = d["board"][0], d["card"]
    exit_ = width - d["fish_from_right"]
    mouth = exit_ - d["roll_length"]
    if sqrt(outer * t - t**2) >= d["channel"] / 2:
        raise ValueError("The roll rests on the rails instead of the base")
    axis, inner = land + outer / 2, outer / 2 - d["roll_wall"]
    closed = exit_ - d["slot_stop"] - width / 2
    channel = _open_channel(
        "Toilet roll", (mouth - width / 2, closed), outer / 2, d["roll_wall"], axis, d["slot_width"], kraft
    )
    ring = _tube(
        "Toilet roll end",
        (closed + d["slot_stop"] / 2, 0, axis),
        outer / 2,
        d["roll_wall"],
        d["slot_stop"],
        kraft,
        along_x=True,
    )
    (start, _), _, (low, top) = mesh_bounds(channel)
    (_, end), _, (_, high) = mesh_bounds(ring)
    _check("Roll length", end - start, d["roll_length"])
    _check("Roll diameter", high - low, outer)
    _check("Slot opening", high - top, outer / 2 - sqrt((outer / 2) ** 2 - (d["slot_width"] / 2) ** 2))
    length, breadth = d["roll_piston"]
    if breadth >= 2 * inner:
        raise ValueError("The roll piston is wider than the roll")
    chord = sqrt(inner**2 - (breadth / 2) ** 2)
    joint = d["origin"] + d["offsets"][0] + d["rod"][0] - 2 * d["rod_inset"] - width / 2
    piston = box(
        "Roll piston",
        (joint - d["piston_inset"] + length / 2, 0, axis - chord + t / 2),
        (length, breadth, t),
        blue,
        0.012,
    )
    if _bore_reach(piston, axis) > inner + 1e-6 or inner - chord < LEG_SPACE:
        raise ValueError("The roll piston catches the roll or leaves no room for the pin legs")
    square = box("Roll spacer", (joint, 0, axis - chord + 1.5 * t), (d["spacer"], d["spacer"], t), kraft, 0.012)
    target = mesh_bounds(square)[2][1]
    if sqrt(d["spacer"] ** 2 / 2 + (target - axis) ** 2) > inner:
        raise ValueError("The square on the roll piston catches the roll")
    o = d["origin"] - width / 2
    face = flat_disc("Lid face", (o, 0, land + d["lid_wall"] / 2), max(d["lid_diameters"]) / 2, d["lid_wall"], plastic)
    rim = _tube(
        "Lid rim",
        (o, 0, land + d["lid_rim"] / 2),
        max(d["lid_diameters"]) / 2,
        d["lid_wall"],
        d["lid_rim"],
        plastic,
        along_x=False,
    )
    base = mesh_bounds(face)[2][1]
    count = round((target - base) / t)
    for level in range(count):
        top = box(
            "Lid square",
            (o + d["offsets"][0], 0, base + (level + 0.5) * t),
            (d["spacer"], d["spacer"], t),
            kraft,
            0.012,
        )
    crank_end = mesh_bounds(top)[2][1]
    bud = _round_part(
        "Cotton bud", o + d["offsets"][0], 0, land + d["bud_length"] / 2, d["bud_width"] / 2, d["bud_length"], cotton
    )
    rim_gap = min(crank_end, target) - mesh_bounds(rim)[2][1]
    handle = mesh_bounds(bud)[2][1] - max(crank_end, target) - t
    if rim_gap < MIN_BORE_GAP or handle < MIN_HANDLE:
        raise ValueError("The rod catches the lid rim or the cotton bud is too short to hold")
    return {
        "mouth": mouth,
        "exit": exit_,
        "axis": axis,
        "inner": inner,
        "floor": inner - chord,
        "target": target,
        "crank_end": crank_end,
        "count": count,
        "rim_gap": rim_gap,
        "handle": handle,
    }


def _roll_poses(d: dict, built: dict) -> dict:
    """Sample both pin holes in the roll and check grip, side gap, stroke and the eye in the slot.

    Args:
        d: Lab dimensions in centimetres.
        built: Measured heights from the roll build.

    Returns:
        For each crank radius, the piston edge limits, smallest side gap, smallest grip and eye limits.

    Raises:
        ValueError: If the piston slips out, the rod rubs the roll, the eye hides or the stroke differs.
    """
    t, span = d["card"], d["rod"][0] - 2 * d["rod_inset"]
    low, high = min(built["crank_end"], built["target"]), max(built["crank_end"], built["target"]) + t
    rise = max(abs(low - built["axis"]), abs(high - built["axis"]))
    half = sqrt(built["inner"] ** 2 - rise**2)
    window = built["exit"] - d["slot_stop"] - EYE_MARGIN
    results = {}
    for radius in d["offsets"]:
        edges, gaps, grips, eyes = [], [], [], []
        # Sample every 5 degrees, including both dead centres, to find the tightest side gap.
        for index in range(72):
            x, y = d["origin"] + radius * cos(index * pi / 36), radius * sin(index * pi / 36)
            joint = x + sqrt(span**2 - y**2)
            left = joint - d["piston_inset"]
            edges.append(left + d["roll_piston"][0])
            grips.append(min(edges[-1], built["exit"]) - max(left, built["mouth"]))
            gaps.append(half - _rod_reach((x, y), (joint, 0), d, built["mouth"]))
            eyes.append(joint + d["eye_from_pin"])
        if min(grips) < MIN_ENGAGEMENT:
            raise ValueError(f"The piston slips out of the roll: {min(grips):.2f} cm left inside")
        if min(gaps) < MIN_BORE_GAP:
            raise ValueError(f"The rod rubs the inside of the roll: gap {min(gaps):.2f} cm")
        if max(eyes) > window:
            raise ValueError("The eye hides under the closed end of the roll")
        if min(eyes) < built["mouth"] + MOUTH_MARGIN:
            raise ValueError("The eye leaves the open end of the roll, so its mark misses the roll")
        _check("Roll stroke", max(edges) - min(edges), 2 * radius)
        if (max(edges) > built["exit"]) != (radius == max(d["offsets"])):
            raise ValueError("The snout must leave the roll only with the outer hole")
        results[radius] = (min(edges), max(edges), min(gaps), min(grips), min(eyes), max(eyes))
    return results


def _roll_route(d: dict, board) -> None:
    """Check the toilet-roll cylinder and lid crank for both roll sizes, then hide them from the render."""
    finishes = (
        material("Roll card", (0.72, 0.52, 0.31), (7, 22, 12), 0.02),
        material("Roll piston card", (0.035, 0.27, 0.58), (15, 18, 18), 0.018),
        material("Lid plastic", (0.92, 0.92, 0.88), (10, 10, 10), 0.004, 0.35),
        material("Cotton", (0.98, 0.98, 0.96), (30, 30, 30), 0.01),
    )
    corner, leg = _check_lid(d)
    print(f"Lid crank: rail corner {corner:.2f} cm from O, pivot pin legs {leg:.2f} cm under the base")
    land = mesh_bounds(board)[2][1]
    for outer in d["roll_diameters"]:
        before = set(bpy.data.objects)
        built = _roll_build(d, outer, land, finishes)
        print(
            f"Roll {outer:g} cm: piston {built['floor']:.2f} cm above the roll floor, {built['count']} squares on the lid, "
            f"rod {built['crank_end'] - built['target']:+.2f} cm off level, {built['rim_gap']:.2f} cm above the rim, "
            f"handle {built['handle']:.2f} cm"
        )
        for radius, (near, far, gap, grip, eye_near, eye_far) in _roll_poses(d, built).items():
            print(
                f"  Hole {radius:g} cm: piston edge {near:.2f} to {far:.2f} cm, roll end {built['exit']:.2f} cm, "
                f"side gap {gap:.2f} cm, grip {grip:.2f} cm, eye {eye_near:.2f} to {eye_far:.2f} cm"
            )
        for part in set(bpy.data.objects) - before:
            part.hide_render = True
            part.hide_set(True)


def assemble() -> None:
    """Check both crank radii, then keep the outer setting for the illustration."""
    d = dimensions()
    kraft = material("Reclaimed carton", (0.69, 0.44, 0.21), (7, 22, 12), 0.028)
    teal = material("Teal card", (0.008, 0.32, 0.34), (22, 18, 14), 0.018)
    red = material("Poppy card", (0.88, 0.096, 0.036), (9, 20, 20), 0.018)
    blue = material("Blue card", (0.035, 0.27, 0.58), (15, 18, 18), 0.018)
    yellow = material("Marigold card", (1, 0.59, 0.02), (18, 16, 16), 0.018)
    metal = material("Brass", (0.9, 0.52, 0.12), (10, 10, 10), 0.002, 0.28)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.68
    tape = material("Paper tape", (1, 0.82, 0.41), (14, 14, 14), 0.008)
    graphite = material("Pencil", (0.13, 0.08, 0.04), (24, 24, 24), 0.002)
    width, depth = d["board"]
    t = d["card"]
    origin = d["origin"] - width / 2
    board = box("Base", (0, 0, t / 2), (width, depth, t), kraft, 0.035)
    _punch(board, origin, d)
    for start, end in ((-width / 2, origin - 0.2), (origin + 0.2, width / 2)):
        box("Centre line", ((start + end) / 2, 0, t), (end - start, 0.038, 0.006), graphite, 0)
    length, breadth = d["rail"]
    rx = (width - length) / 2
    rails = []
    for side in (-1, 1):
        outside = side * (d["channel"] / 2 + breadth)
        rails.append(box("Guide", (rx, outside - side * breadth / 2, 1.5 * t), (length, breadth, t), teal, 0.028))
        for z, sign in ((t, 1), (2 * t, -1)):
            box("Tape", (rx, outside + sign * side * 0.35, z + 0.01), (length - 0.15, 0.7, 0.02), tape, 0.008)
        box("Tape fold", (rx, outside, 1.5 * t), (length - 0.15, 0.02, t), tape, 0.006)
    lower, upper = map(mesh_bounds, rails)
    _check("Guide width", upper[1][0] - lower[1][1], d["channel"])
    land = mesh_bounds(board)
    # Leave space for the paper tape and flattened fastener legs under all moving parts.
    bottom = land[2][1] + 0.05
    crank = box("Crank", (origin, 0, bottom + t / 2), (*d["crank"], t), red, 0.035)
    for x in [0, *d["offsets"]]:
        _punch(crank, x, d)
    piston = box("Piston", (0, 0, bottom + t / 2), (*d["piston"], t), blue, 0.032)
    tip = d["piston"][0] / 2 - d["piston_inset"]
    _punch(piston, -tip, d)
    rod = box("Connecting rod", (0, 0, bottom + 2.5 * t), (*d["rod"], t), yellow, 0.026)
    span = d["rod"][0] - 2 * d["rod_inset"]
    for sign in (-1, 1):
        _punch(rod, sign * span / 2, d)
    hub = _pin(origin, 0, 0, mesh_bounds(crank)[2][1], d, metal, tape)
    clearance = mesh_bounds(rod)[2][0] - mesh_bounds(hub)[2][1]
    if clearance <= 0:
        raise ValueError("Rod catches on the fixed pin")
    sweep = dist((0, 0), d["crank"]) / 2
    if sweep >= min(origin - land[0][0], lower[0][0] - origin, depth / 2):
        raise ValueError("Crank reaches a rail or the edge of the base")
    for radius in d["offsets"]:
        if radius <= d["head_radius"] + d["spacer"] / sqrt(2):
            raise ValueError("A spacer corner may catch the fixed head")
        positions = []
        # Include both dead centres and end on a pose with all joints visible.
        for index in range(-10, 2):
            angle = index * pi / 6
            crank.rotation_euler.z = angle
            x, y = origin + radius * cos(angle), radius * sin(angle)
            joint = x + sqrt(span**2 - y**2)
            piston.location.x = joint + tip
            rod.location.xy = ((x + joint) / 2, y / 2)
            rod.rotation_euler.z = atan2(-y, joint - x)
            (left, right), (near, far), height = mesh_bounds(piston)
            if not (lower[0][0] < left < right < lower[0][1] and lower[1][1] < near < far < upper[1][0]):
                raise ValueError("Piston leaves its guide")
            positions.append(right - land[0][0])
            for local, target in ((-span / 2, (x, y)), (span / 2, (joint, 0))):
                end = rod.matrix_world @ Vector((local, 0, 0))
                _check("Rod pin alignment", dist(end.xy, target), 0)
            pin = crank.matrix_world @ Vector((radius, 0, 0))
            _check("Crank pin alignment", dist(pin.xy, (x, y)), 0)
        _check("Stroke", max(positions) - min(positions), 2 * radius)
        # Check the on-rail play target with the same edge used for the stroke measurement.
        fish = width - d["fish_from_right"]
        reaches = max(positions) >= fish
        if reaches != (radius == max(d["offsets"])):
            raise ValueError("The fish must be reached only with the outer hole")
        print(
            f"Offset {radius:g} cm: piston edge {min(positions):.2f} to {max(positions):.2f} cm, "
            f"side gap {upper[1][0] - far:.2f} cm, rod clears hub by {clearance:.2f} cm, "
            f"fish mark at {fish:.2f} cm {'reached' if reaches else 'out of reach'}"
        )
    for px, py in ((x, y), (joint, 0)):
        spacer = box("Spacer", (px, py, bottom + 1.5 * t), (d["spacer"], d["spacer"], t), kraft, 0.012)
        _punch(spacer, 0, d)
        _check("Spacer base", mesh_bounds(spacer)[2][0], height[1])
        _check("Spacer top", mesh_bounds(spacer)[2][1], mesh_bounds(rod)[2][0])
        _pin(px, py, bottom, mesh_bounds(rod)[2][1], d, metal, tape)
    _roll_route(d, board)

    # The artwork sits on the original parts and travels with the right edge of the slider.
    green = material("Leaf green pencil", (0.29, 0.66, 0.10), (26, 24, 25), 0.004)
    white = material("Cream pencil", (0.98, 0.92, 0.71), (24, 24, 24), 0.002)
    croc = (
        (-4.65, -0.75),
        (-4.65, 0.45),
        (-4.4, 1.27),
        (-3.82, 1.56),
        (-3.25, 1.55),
        (-2.72, 1.0),
        (-0.75, 1.0),
        (-0.23, 0.88),
        (-0.05, 0.55),
        (-0.05, -0.1),
        (-2.55, -0.4),
        (-0.14, -0.7),
        (-0.21, -1.27),
        (-0.68, -1.58),
        (-3.5, -1.57),
        (-4.28, -1.29),
    )
    if not all(left <= right + u <= right and near < v < far for u, v in croc):
        raise ValueError("The crocodile artwork crosses the slider edges")
    z = height[1] + 0.006
    _ink_shape("Crocodile head", right, 0, z, croc, green)
    for position in (-1.6, -0.8):
        _ink_shape("Crocodile tooth", right + position, -0.26, z + 0.008, [(-0.2, 0), (0.2, 0), (0, -0.3)], white)
    _round_part("Eye white", right - 3.55, 0.68, z + 0.008, 0.47, 0.006, white)
    _round_part("Eye pupil", right - 3.4, 0.68, z + 0.014, 0.19, 0.006, graphite)
    _round_part("Snout dot", right - 0.5, 0.42, z + 0.008, 0.15, 0.006, graphite)
    fish_x, fish_y = fish - width / 2, -(d["channel"] / 2 + 0.57)
    fish_shape = [(-0.8, 0), (-1.38, 0.4), (-2.05, 0.19), (-2.55, 0.46), (-2.55, -0.46), (-2.05, -0.19), (-1.38, -0.38)]
    if not all(
        lower[0][0] <= fish_x + u <= lower[0][1] and lower[1][0] < fish_y + v < lower[1][1] for u, v in fish_shape
    ):
        raise ValueError("The fish artwork crosses the rail edges")
    _ink_shape("Fish", fish_x, fish_y, 2 * t + 0.007, fish_shape, red)
    _round_part("Fish eye", fish_x - 1.12, fish_y + 0.08, 2 * t + 0.015, 0.09, 0.005, graphite)
    box("Fish target mark", (fish_x, fish_y - 0.26, 2 * t + 0.02), (0.13, 1.60, 0.035), graphite, 0)
    for offset in (-d["offsets"][0], d["offsets"][0]):
        mark = origin + span + d["piston"][0] - d["piston_inset"] + offset
        box("Pencil stroke mark", (mark, -fish_y, 2 * t + 0.011), (0.08, 1.13, 0.015), graphite, 0)
    desk = material("Blue painted desk", (0.10, 0.23, 0.33), (4, 33, 18), 0.01)
    box("Desk", (0, 18, -1.05), (80, 55, 2), desk, 0.14)
    box("Plywood desk edge", (0, -9.43, -1.03), (79.8, 0.14, 1.8), kraft, 0.06)
    for location, power, size in [((-16, -14, 24), 8200, 12), ((15, 18, 25), 3900, 20)]:
        light(location, Vector((0, 0, 0)), power, size)
