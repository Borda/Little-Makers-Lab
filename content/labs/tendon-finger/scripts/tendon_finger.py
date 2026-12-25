"""Build the giant cardboard finger with a handle and two joints and check the three string routes.

Purpose: Show how changing the string's taped endpoint changes which hinges it crosses.
Scope: Read the lab's centimetre measurements from out/geometry.json and place the handle piece, middle and tip at
    prescribed static angles. The model describes parts and clearances. Motion and hinge timing need a physical trial.
Usage: Run make model tendon-finger from the repository root or build the default lab to render the opening view.
Outputs: Leave the straight tip-routed finger on the shared Blender tabletop after measuring all three arrangements.
    Also measure the optional four-bone finger of pasta tubes at both printed gap widths, then hide it from the render so the opening still shows the card finger.
Failure: Raise an error before publishing the scene when a guide, card, joint or cord fails its geometry check.
Used by: The shared tabletop studio for the tendon-finger model and illustrated lab.
"""

import sys
from itertools import pairwise
from math import atan, cos, degrees, isclose, pi, radians, sin
from pathlib import Path

import bpy
from geometry import mesh_extent, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

# Blender runs this file by path, so its folder is not searched for modules.
sys.path.insert(0, str(Path(__file__).parent))

from finger_outline import fist, lengths, outline, prints

#: Letters printed on the bones of the optional pasta finger, from the held base to the tip.
BONES = "ABCD"
#: Shortest tape overlap on each bone beside a gap, in centimetres.
MIN_TAPE_GRIP = 0.5
#: Free string the child needs to pinch on the near side of the base, in centimetres.
MIN_FREE_STRING = 5


def _tube(center, angle, length, radius, wall, surface):
    """Make an open straw with a thin wall and measurable bore."""
    count = 32
    rings = [(-length / 2, radius), (length / 2, radius), (length / 2, radius - wall), (-length / 2, radius - wall)]
    vertices = [
        (x, r * cos(2 * pi * index / count), r * sin(2 * pi * index / count))
        for x, r in rings
        for index in range(count)
    ]
    faces = [
        (
            ring * count + index,
            ring * count + (index + 1) % count,
            (ring + 1) % 4 * count + (index + 1) % count,
            (ring + 1) % 4 * count + index,
        )
        for ring in range(4)
        for index in range(count)
    ]
    mesh = bpy.data.meshes.new("Open straw")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    guide = bpy.data.objects.new("Straw guide", mesh)
    bpy.context.collection.objects.link(guide)
    guide.location = center
    guide.rotation_euler.y = -angle
    guide.data.materials.append(surface)
    for face in mesh.polygons:
        face.use_smooth = face.index // count in (0, 2)
    return guide


def _plate(name, shape, start, angle, layers, surfaces):
    """Stack the glued card layers of one piece from its back face and return them."""
    thickness, count = layers
    parts = []
    for layer in range(count):
        low, high = layer * thickness, (layer + 1) * thickness
        size = len(shape)
        vertices = [(x, y, z) for z in (low, high) for x, y in shape]
        sides = [(i, (i + 1) % size, size + (i + 1) % size, size + i) for i in range(size)]
        part = mesh_object(
            f"{name} layer {layer + 1}",
            vertices,
            [tuple(reversed(range(size))), tuple(range(size, 2 * size)), *sides],
            surfaces,
        )
        part.location = start
        part.rotation_euler.y = -angle
        bevel = part.modifiers.new("Soft edges", "BEVEL")
        bevel.width = 0.012
        bevel.segments = 2
        parts.append(part)
    return parts


def _hinge(pivot, left, right, tape):
    """Wrap a single strip of tape from one underside to the next."""
    strip = bpy.data.meshes.new("Tape hinge")
    spine = [pivot - 0.9 * left, pivot, pivot + 0.9 * right]
    vertices = [point + Vector((0, offset, -0.003)) for point in spine for offset in (-1.25, 1.25)]
    strip.from_pydata(vertices, [], [(0, 1, 3, 2), (2, 3, 5, 4)])
    strip.update()
    hinge = bpy.data.objects.new("Tape hinge", strip)
    bpy.context.collection.objects.link(hinge)
    hinge.data.materials.append(tape)


def _cord(path, radius, surface):
    """Give the routed string a round cross-section, leaving the straw interiors visible."""
    curve = bpy.data.curves.new("Cotton string", type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 5
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, position in zip(spline.points, path):
        point.co = (*position, 1)
    cord = bpy.data.objects.new("String", curve)
    bpy.context.collection.objects.link(cord)
    cord.data.materials.append(surface)
    return cord


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _trial(d, pose, anchor_index, surfaces):
    """Check a complete finger while moving the tape anchor across zero, one or two joints."""
    card, straw, tape = surfaces
    length, width, gap = (d[key] for key in ("card_length", "card_width", "joint_gap"))
    thickness = d["layers"] * d["card_thickness"]
    pieces = lengths(d)
    if d["sheet"] != [sum(pieces), d["layers"] * d["handle"][1]]:
        raise ValueError("The folded sheet must give the whole finger before it is cut into pieces")
    straw_length, radius, wall = (d[key] for key in ("straw_length", "straw_radius", "straw_wall"))
    cord_radius = d["string_radius"]
    # The origin points track the back face where the tape hinges touch the cardboard.
    start = Vector((-(sum(pieces) + 2 * gap) / 2, 0, 0.013))
    handle = start.copy()
    route = []
    joints = []
    clearance = radius - wall - cord_radius
    if not (0 < wall < radius and clearance > 0 and 0 < straw_length < length - 1):
        raise ValueError("The cord and guide must fit the board and leave space for the anchor tape")
    angles = [radians(degrees) for degrees in pose]
    for index, angle in enumerate(angles):
        forward = Vector((cos(angle), 0, sin(angle)))
        up = Vector((-sin(angle), 0, cos(angle)))
        if index:
            previous_angle = angles[index - 1]
            previous = Vector((cos(previous_angle), 0, sin(previous_angle)))
            previous_up = Vector((-sin(previous_angle), 0, cos(previous_angle)))
            pivot = start + (pieces[index - 1] + gap / 2) * previous
            _hinge(pivot, previous, forward, tape)
            start = pivot + (gap / 2) * forward
            bisector = (previous + forward).normalized()
            # Measure the closest front corners along the plane between the tilted cards.
            previous_edge = pivot - (gap / 2) * previous + previous_up * thickness
            next_edge = start + up * thickness
            separation = (next_edge - previous_edge).dot(bisector)
            if separation <= 0 or (previous_edge - pivot).dot(bisector) >= 0 or (next_edge - pivot).dot(bisector) <= 0:
                raise ValueError("Cardboard collides at the hinge")
            joints.append(separation)
        # The straw lies in the middle of the finger part, which is the far end of each piece.
        center = start + forward * (pieces[index] - length / 2) + up * (thickness / 2)
        plates = _plate(
            f"Cardboard {'ABC'[index]}", outline(d, index), start, angle, (d["card_thickness"], d["layers"]), card
        )
        corners = [vertex.co for plate in plates for vertex in plate.data.vertices]
        for axis, expected in enumerate((pieces[index], width if index else d["handle"][1], thickness)):
            spread = [corner[axis] for corner in corners]
            _check("Cardboard size", max(spread) - min(spread), expected)
        if index < 2:
            tube_center = center + up * (thickness / 2 + radius)
            guide = _tube(tube_center, angle, straw_length, radius, wall, straw)
            _check(
                "Straw contact",
                (guide.location - center).dot(up) + min(v.co.z for v in guide.data.vertices),
                thickness / 2,
            )
            _check("Straw length", 2 * max(v.co.x for v in guide.data.vertices), straw_length)
            inner_radius = min(Vector((v.co.y, v.co.z)).length for v in guide.data.vertices)
            _check("Straw bore radius", inner_radius, radius - wall)
            band = box("Straw tape", tube_center + up * (radius + 0.004), (0.46, 1.22, 0.018), tape, 0.006)
            band.rotation_euler.y = -angle
            for side in (-1, 1):
                end = tube_center + Vector((0, side * 0.61, 0))
                tab = box("Straw tape edge", end, (0.46, 0.018, 2 * radius), tape, 0.006)
                tab.rotation_euler.y = -angle
            if index <= anchor_index:
                route.extend(guide.location + side * (straw_length / 2) * forward for side in (-1, 1))
        if index == anchor_index:
            end = start + (pieces[index] - d["string_end"][index]) * forward + up * (thickness + cord_radius)
            route.append(end)
            patch = box("String anchor tape", end + up * cord_radius, (0.64, 1.08, 0.025), tape, 0.008)
            patch.rotation_euler.y = -angle
    if len(route) != 2 * min(anchor_index + 1, 2) + 1:
        raise ValueError("The string must pass through each guide up to the taped endpoint")
    if not pose[1]:
        _check("Straight base joint gap", joints[0], gap)
    if pose[1] == pose[2]:
        _check("Straight tip joint gap", joints[1], gap)
    path_length = sum((right - left).length for left, right in pairwise(route))
    free_length = d["string_length"] - path_length
    beyond = free_length - (route[0] - handle).length
    if beyond < MIN_FREE_STRING:
        raise ValueError("Leave enough string to hold beyond the handle")
    print(
        f"Route {'ABC'[anchor_index]}: {anchor_index} joints crossed, {path_length:.2f} cm routed, "
        f"{free_length:.2f} cm free, {beyond:.2f} cm beyond the handle, hinge clearances {joints[0]:.3f}/{joints[1]:.3f} cm, bore clearance {clearance:.3f} cm"
    )
    return route, free_length


def _bone_poses(length: float, gap: float, angles: list[float], origin: Vector) -> list[tuple[Vector, Vector, Vector]]:
    """Place each bone's back line so every hinge sits on the taped underside, halfway across its gap."""
    poses: list[tuple[Vector, Vector, Vector]] = []
    for angle in angles:
        forward = Vector((cos(angle), 0, sin(angle)))
        up = Vector((-sin(angle), 0, cos(angle)))
        if poses:
            previous_start, previous_forward, _ = poses[-1]
            start = previous_start + (length + gap / 2) * previous_forward + (gap / 2) * forward
        else:
            start = origin.copy()
        poses.append((start, forward, up))
    return poses


def _palm_rims(poses: list[tuple[Vector, Vector, Vector]], length: float, diameter: float) -> list[float]:
    """Measure the distance between the palm-side rims of neighbouring bones at each joint."""
    return [
        ((start + diameter * up) - (previous + length * forward + diameter * previous_up)).length
        for (previous, forward, previous_up), (start, _, up) in pairwise(poses)
    ]


def _point_to_segment(point: Vector, start: Vector, end: Vector) -> float:
    """Return the shortest distance from a point to a straight bone axis."""
    span = end - start
    share = min(1.0, max(0.0, (point - start).dot(span) / span.length_squared))
    return (point - (start + share * span)).length


def _axis_distance(first: tuple[Vector, Vector], second: tuple[Vector, Vector]) -> float:
    """Return the shortest distance between two bone axes in the bending plane, or zero when they cross."""
    (p, q), (r, s) = first, second

    def turn(origin: Vector, a: Vector, b: Vector) -> float:
        return (a - origin).cross(b - origin).y

    if turn(p, q, r) * turn(p, q, s) < 0 and turn(r, s, p) * turn(r, s, q) < 0:
        return 0.0
    return min(
        _point_to_segment(p, r, s), _point_to_segment(q, r, s), _point_to_segment(r, p, q), _point_to_segment(s, p, q)
    )


def _bone_route(
    poses: list[tuple[Vector, Vector, Vector]], tube: list[float], anchor: float, cord_radius: float
) -> list[Vector]:
    """Run the tendon through every bore, over the tip and back along the top of the last bone."""
    length, diameter, _ = tube
    route = []
    for start, forward, up in poses:
        route += [start + diameter / 2 * up, start + length * forward + diameter / 2 * up]
    start, forward, up = poses[-1]
    tip = start + length * forward + (diameter + cord_radius) * up
    return [*route, tip, tip - anchor * forward]


def _bone_finger(d: dict, tube: list[float], cord_radius: float, gap: float, origin: Vector, surfaces: tuple) -> tuple:
    """Build one straight bone finger with taped gaps and a threaded tendon, then measure its parts."""
    bone, tape, string = surfaces
    length, diameter, wall = tube
    grip = (d["gap_tape"] - gap) / 2
    if grip < MIN_TAPE_GRIP or 2 * grip > length:
        raise ValueError("Each gap tape must grip both bones without reaching the next gap")
    if diameter / 2 - wall - cord_radius <= 0:
        raise ValueError("The tendon must slide through the bone's bore")
    prior = set(bpy.data.objects)
    poses = _bone_poses(length, gap, [0.0] * d["bone_count"], origin)
    tubes = [
        _tube(start + length / 2 * forward + diameter / 2 * up, 0, length, diameter / 2, wall, bone)
        for start, forward, up in poses
    ]
    for start, forward, _ in poses[1:]:
        box("Gap tape", start - gap / 2 * forward - Vector((0, 0, 0.009)), (d["gap_tape"], 1.2, 0.018), tape, 0.006)
    bpy.context.view_layer.update()
    for part in tubes:
        _check("Bone length", mesh_extent(part, 0)[1] - mesh_extent(part, 0)[0], length)
        _check("Bone diameter", mesh_extent(part, 2)[1] - mesh_extent(part, 2)[0], diameter)
        _check(
            "Bone bore radius", min(Vector((v.co.y, v.co.z)).length for v in part.data.vertices), diameter / 2 - wall
        )
    for left, right in pairwise(tubes):
        _check("Bone gap", mesh_extent(right, 0)[0] - mesh_extent(left, 0)[1], gap)
    route = _bone_route(poses, tube, d["anchor_tape"], cord_radius)
    box(
        "Tip anchor tape",
        route[-1] + Vector((d["anchor_tape"] / 2, 0, cord_radius)),
        (d["anchor_tape"] + 0.4, 1.2, 0.018),
        tape,
        0.006,
    )
    _cord(route, cord_radius, string)
    free = d["bone_string"] - sum((b - a).length for a, b in pairwise(route))
    if free < MIN_FREE_STRING:
        raise ValueError("Leave enough tendon to hold on the near side of the base bone")
    return set(bpy.data.objects) - prior, free, grip, diameter / 2 - wall - cord_radius


def _closing(d: dict, tube: list[float], gap: float, cord_radius: float) -> tuple[float, float, float, float]:
    """Close every joint until the palm-side rims meet and measure the pull and the remaining clearances."""
    length, diameter, _ = tube
    angle = 2 * atan(gap / (2 * diameter))
    count, origin = d["bone_count"], Vector((0, 0, 0))
    closed = _bone_poses(length, gap, [k * angle for k in range(count)], origin)
    nearly = _bone_poses(length, gap, [k * 0.98 * angle for k in range(count)], origin)
    if max(_palm_rims(closed, length, diameter)) > 0.0001 or min(_palm_rims(nearly, length, diameter)) < 0.001:
        raise ValueError("The palm-side rims must first meet at the closing angle")
    straight = _bone_poses(length, gap, [0.0] * count, origin)
    pull = sum(
        sum((b - a).length for a, b in pairwise(_bone_route(poses, tube, d["anchor_tape"], cord_radius))) * sign
        for poses, sign in ((straight, 1), (closed, -1))
    )
    axes = [(start + diameter / 2 * up, start + length * forward + diameter / 2 * up) for start, forward, up in closed]
    spacing = min(_axis_distance(axes[i], axes[j]) for i in range(count) for j in range(i + 2, count)) - diameter
    lowest = min(end.z - diameter / 2 * abs(up.z) for (start, _, up), axis in zip(closed, axes) for end in axis)
    return degrees(angle), pull, spacing, lowest


def _bone_fingers(d: dict, tape: bpy.types.Material, string: bpy.types.Material) -> None:
    """Measure the pasta finger at both gap widths and keep it out of the opening render."""
    pasta = material("Dry rigatoni", (0.86, 0.62, 0.27), (20, 20, 20), 0.012)
    tube, cord_radius = d["pasta_tube"], d["string_radius"]
    if d["bone_count"] != len(BONES):
        raise ValueError("The printable page labels exactly four bones, A to D")
    for row, gap in enumerate(d["bone_gaps"]):
        origin = Vector((-9, 12 + 5 * row, 0))
        parts, free, grip, bore = _bone_finger(d, tube, cord_radius, gap, origin, (pasta, tape, string))
        angle, pull, spacing, lowest = _closing(d, tube, gap, cord_radius)
        if spacing <= 0 or lowest < -0.00002:
            raise ValueError("The closed pasta finger must clear its own bones and the table")
        for part in parts:
            part.hide_render = True
            part.hide_set(True)
        count = d["bone_count"]
        print(
            f"Pasta finger, {gap} cm gaps: {count * tube[0] + (count - 1) * gap:.2f} cm long, "
            f"bore clearance {bore:.3f} cm, tape grip {grip:.2f} cm, {free:.2f} cm tendon free, "
            f"joints close at {angle:.1f} degrees each, {(count - 1) * angle:.1f} in all, {pull:.2f} cm pulled in, "
            f"closest non-neighbour bones {spacing:.2f} cm apart, lowest point {lowest:.2f} cm"
        )


def _pencil(d, ink):
    """Mark the straight finger with its letters, the fingerprint on the tip and the curled hand on the handle."""
    surface = 0.013 + d["layers"] * d["card_thickness"]
    left = -(sum(lengths(d)) + 2 * d["joint_gap"]) / 2
    hand = fist()
    if max(y for line in hand for _, y in line) > -4 * d["string_radius"]:
        raise ValueError("The drawn hand must stay clear of the string along the middle of the handle")
    for line in hand:
        _cord([(left + x, y, surface) for x, y in line], 0.05, ink)
    tip = left + sum(lengths(d)[:2]) + 2 * d["joint_gap"]
    for line in prints(d):
        _cord([(tip + x, y, surface) for x, y in line], 0.035, ink)
    for index, letter in enumerate("ABC"):
        start = left + sum(lengths(d)[: index + 1]) + index * d["joint_gap"] - d["card_length"]
        bpy.ops.object.text_add(location=(start + 0.15, 0.4, surface + 0.002))
        mark = bpy.context.object
        mark.name = f"Pencil letter {letter}"
        mark.data.body = letter
        mark.data.size = 1.25
        mark.data.extrude = 0.002
        mark.data.offset = 0.02
        mark.data.materials.append(ink)


def assemble() -> None:
    """Verify all routes and display the tip-anchored finger ready for a pull."""
    d = dimensions()
    paper = material("Kraft cereal card", (0.69, 0.44, 0.225), (18, 18, 18), 0.018)
    straw = material("Sea-green paper straw", (0.047, 0.48, 0.44), (18, 28, 28), 0.011)
    tape = material("Golden masking tape", (0.94, 0.64, 0.24), (25, 25, 25), 0.005)
    string = material("Rust cotton string", (0.69, 0.055, 0.027), (22, 22, 22), 0.015)
    surfaces = paper, straw, tape
    for anchor, pose, shown in (
        (0, (0, 0, 0), False),
        (1, (0, 20, 20), False),
        (2, (0, 20, 48), False),
        (2, (0, 0, 0), True),
    ):
        # Only the straight tip route remains visible. The test poses prescribe geometry, not observed motion.
        prior = set(bpy.data.objects)
        route, free_length = _trial(d, pose, anchor, surfaces)
        if not shown:
            for item in set(bpy.data.objects) - prior:
                bpy.data.objects.remove(item, do_unlink=True)
    _pencil(d, material("Pencil line", (0.022, 0.045, 0.07), (20, 20, 20), 0.004))
    # Lead the free end over the handle and lay it on the table beside it.
    r = d["string_radius"]
    base_entry = route[0]
    left = -(sum(lengths(d)) + 2 * d["joint_gap"]) / 2
    resting = 0.013 + d["layers"] * d["card_thickness"] + r
    tail = [
        base_entry + Vector((-1.4, 0, resting - base_entry.z)),
        Vector((left - 0.2, 0, resting)),
        Vector((left - 1.6, -0.2, r)),
        Vector((left - 2.8, -1.4, r)),
        Vector((left - 2.8, -3.2, r)),
        Vector((left - 1.8, -4.6, r)),
        Vector((left - 0.2, -4.7, r)),
    ]
    # Cut each corner twice so the loose string lies in a soft curve.
    for _ in range(2):
        cuts = [left.lerp(right, share) for left, right in pairwise(tail) for share in (0.25, 0.75)]
        tail = [tail[0], *cuts, tail[-1]]
    used = sum((right - left).length for left, right in pairwise([base_entry, *tail]))
    if used > free_length:
        raise ValueError("The loop beside the handle needs more cord than the trial supplies")
    tail.append(tail[-1] + Vector((1, 0, 0)) * (free_length - used))
    _cord([*reversed(tail), *route], r, string)
    _bone_fingers(d, tape, string)
    background = material("Blue tabletop", (0.073, 0.17, 0.235), (8, 8, 8), 0.008, 0.78)
    box("Table", (0, 0, -0.5), (110, 110, 1), background, 0.1)
    target = (0, -0.5, 0.3)
    for position, power, size in [((-8, -8, 18), 1400, 13), ((10, 5, 14), 740, 11)]:
        light(position, target, power, size)
