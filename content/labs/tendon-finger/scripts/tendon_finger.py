"""Build the two-joint cardboard finger and check the three string routes.

Purpose: Show how changing the string's taped endpoint changes which hinges it crosses.
Scope: Read the lab's centimetre measurements from out/geometry.json and place the base, middle and tip at
    prescribed static angles. The model describes parts and clearances. Motion and hinge timing need a physical trial.
Usage: Run make model tendon-finger from the repository root or build the default lab to render the opening view.
Outputs: Leave the complete tip-routed finger on the shared Blender tabletop after measuring all three arrangements.
Failure: Raise an error before publishing the scene when a guide, card, joint or cord fails its geometry check.
Used by: The shared tabletop studio for the tendon-finger model and illustrated lab.
"""

from itertools import pairwise
from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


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
    length, width, thickness, gap = (d[key] for key in ("card_length", "card_width", "card_thickness", "joint_gap"))
    straw_length, radius, wall = (d[key] for key in ("straw_length", "straw_radius", "straw_wall"))
    cord_radius = d["string_radius"]
    # The origin points track the back face where the tape hinges touch the cardboard.
    start = Vector((-6.5, 0, 0.013))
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
            pivot = start + (length + gap / 2) * previous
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
        center = start + forward * (length / 2) + up * (thickness / 2)
        segment = box(f"Cardboard {'ABC'[index]}", center, (length, width, thickness), card, 0.022)
        segment.rotation_euler.y = -angle
        for axis, expected in enumerate((length, width, thickness)):
            corners = [vertex.co[axis] for vertex in segment.data.vertices]
            _check("Cardboard size", max(corners) - min(corners), expected)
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
            end = start + (length - 0.42) * forward + up * (thickness + cord_radius)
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
    if free_length < 5:
        raise ValueError("Leave enough string to hold on the near side of the base")
    print(
        f"Route {'ABC'[anchor_index]}: {anchor_index} joints crossed, {path_length:.2f} cm routed, "
        f"{free_length:.2f} cm free, hinge clearances {joints[0]:.3f}/{joints[1]:.3f} cm, bore clearance {clearance:.3f} cm"
    )
    return route, free_length


def assemble() -> None:
    """Verify all routes and display the tip-anchored finger ready for a pull."""
    d = dimensions()
    paper = material("Kraft cereal card", (0.69, 0.44, 0.225), (18, 18, 18), 0.018)
    straw = material("Sea-green paper straw", (0.047, 0.48, 0.44), (18, 28, 28), 0.011)
    tape = material("Golden masking tape", (0.94, 0.64, 0.24), (25, 25, 25), 0.005)
    string = material("Rust cotton string", (0.69, 0.055, 0.027), (22, 22, 22), 0.015)
    surfaces = paper, straw, tape
    for anchor, pose in enumerate(((0, 0, 0), (0, 20, 20), (0, 20, 48))):
        # Only the tip route remains visible. The test poses prescribe geometry, not observed motion.
        prior = set(bpy.data.objects)
        route, free_length = _trial(d, pose, anchor, surfaces)
        if anchor < 2:
            for item in set(bpy.data.objects) - prior:
                bpy.data.objects.remove(item, do_unlink=True)
    # Lay the free end loosely across the foreground while keeping space to pinch the straight lead.
    r = d["string_radius"]
    base_entry = route[0]
    tail = [
        base_entry + Vector((-2.2, 0, r - base_entry.z)),
        Vector((-9.4, -0.9, r)),
        Vector((-9.1, -2.0, r)),
        Vector((-7.6, -2.8, r)),
        Vector((-5.7, -2.9, r)),
    ]
    used = sum((right - left).length for left, right in pairwise([base_entry, *tail]))
    if used > free_length:
        raise ValueError("The fore-edge of the scene needs more cord than the trial supplies")
    tail.append(tail[-1] + Vector((free_length - used, 0, 0)))
    _cord([*reversed(tail), *route], r, string)
    background = material("Blue tabletop", (0.073, 0.17, 0.235), (8, 8, 8), 0.008, 0.78)
    box("Table", (0, 0, -0.5), (110, 110, 1), background, 0.1)
    target = (0, 0, 0.6)
    for position, power, size in [((-8, -8, 18), 1400, 13), ((10, 5, 14), 740, 11)]:
        light(position, target, power, size)
