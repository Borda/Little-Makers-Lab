"""Illustrate the two finger positions used to touch one nose.

Purpose: Show a child where the two fingertips meet the same nose tip during the touch comparison.
Scope: Read centimetres from the staged out/geometry.json file. Use a spherical nose tip and tapered,
    round finger sections for the geometry check. Stylised face, palm and clothing put the checked parts in context.
Usage: Run make model two-noses or make render two-noses from the repository root.
Outputs: Add the clay figure, crossed fingers and lights to the shared Blender scene and log measured contact and clearance.
Failure: Contact points on the same side or finger sections with insufficient clearance stop publication.
Used by: The standalone nose illusion card's model and illustration pipeline.
"""

from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _oval(name, center, size, colour, *, tilt=0):
    """Make a smooth clay form using semiaxis lengths in centimetres."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = size
    obj.rotation_euler.x = tilt
    obj.data.materials.append(colour)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def _stroke(name, points, radius, colour):
    """Place a rounded feature stroke against the clay face."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    path = curve.splines.new("BEZIER")
    path.bezier_points.add(len(points) - 1)
    for point, co in zip(path.bezier_points, points):
        point.co = co
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(colour)


def _finger(name, sections, shade):
    """Build one continuous round finger from successive horizontal mesh sections."""
    count = 32
    vertices = [
        (x + radius * cos(i * tau / count), y + radius * sin(i * tau / count), z)
        for x, y, z, radius in sections
        for i in range(count)
    ]
    faces = [tuple(reversed(range(count)))]
    for lower in range(0, len(vertices) - count, count):
        for i in range(count):
            start = lower + i
            end = lower + (i + 1) % count
            faces.append((start, end, end + count, start + count))
    faces.append(tuple(range(len(vertices) - count, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(shade)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _surface_gap(sections, fingers):
    """Measure a conservative clearance at each equal-height mesh section."""
    gaps = []
    count = len(fingers[0].data.vertices) // len(sections[0])
    for row in range(len(sections[0])):
        left, right = [
            [vertex.co for vertex in finger.data.vertices[row * count : (row + 1) * count]] for finger in fingers
        ]
        left_center = (left[0] + left[count // 2]) / 2
        right_center = (right[0] + right[count // 2]) / 2
        # The circumscribed circles bound polygon rings and their linear interpolation.
        gap = (right_center - left_center).length - (left[0] - left_center).length - (right[0] - right_center).length
        gaps.append(gap)
    return gaps


def _touch(d, nose, finger_colours, *, crossed):
    """Build and check equal-height, opposite-side contact for one pose."""
    radius, pad, y, z, offset = (
        d[key] for key in ("nose_radius", "pad_radius", "nose_y", "nose_z", "crossing_clearance")
    )
    reach = radius + pad
    sections = []
    # The index finger lies on the thumb's side. The middle finger crosses in front of it, on the back of the hand.
    for side in (1, -1):
        tip_side = -side if crossed else side
        # The crossed shafts separate in depth before meeting at the nose tip.
        crossing_y = y - 2.2 + side * offset / 2 if crossed else y - 2.2
        sections.append(
            [
                (side * 0.79, y - 2.9, z - 7.6, 0.70),
                (side * 0.94, y - 2.5, z - 5.9, 0.69),
                (side * 0.7 if crossed else side * 1.02, crossing_y, z - 4.1, 0.67),
                (0 if crossed else side * 1.2, crossing_y, z - 3.25, 0.65),
                (tip_side * 0.79 if crossed else side * 1.32, crossing_y, z - 2.35, 0.64),
                (tip_side * 1.48, y - 0.8, z - 1.1, 0.62),
                (tip_side * reach, y - 0.40, z - 0.55, 0.63),
                (tip_side * reach, y, z, pad),
                (tip_side * reach, y + 0.015, z + 0.31, pad * 0.86),
                (tip_side * reach, y + 0.03, z + 0.52, pad * 0.58),
                (tip_side * reach, y + 0.03, z + 0.64, 0.04),
            ]
        )

    fingers = [
        _finger(name, section, shade) for name, section, shade in zip(("Index", "Middle"), sections, finger_colours)
    ]
    gaps = _surface_gap(sections, fingers)
    if min(gaps) <= 0:
        raise ValueError(f"Finger shells touch outside the trial target: {min(gaps):g} cm")
    bpy.context.view_layer.update()
    contact_points = []
    for finger in fingers:
        nose_center = nose.matrix_world.translation
        # Compare actual mesh vertices, not only the specified pad centre.
        nearest = min(
            (finger.matrix_world @ vertex.co for vertex in finger.data.vertices),
            key=lambda point: (point - nose_center).length,
        )
        direction = (nearest - nose_center).normalized()
        nose_edge = max((nose.matrix_world @ vertex.co - nose_center).dot(direction) for vertex in nose.data.vertices)
        contact_gap = (nearest - nose_center).length - nose_edge
        if not isclose(contact_gap, 0, abs_tol=0.0001):
            raise ValueError(f"{finger.name} misses the nose tip by {contact_gap:g} cm")
        contact_points.append(nearest)
    relative_x = [point.x - nose.matrix_world.translation.x for point in contact_points]
    if (relative_x[0] < 0) != crossed or relative_x[0] * relative_x[1] >= 0:
        raise ValueError("The contact sides must exchange only for the crossed pose")
    print(
        f"{'Crossed' if crossed else 'Side-by-side'} contact: {(contact_points[1] - contact_points[0]).length:g} cm between pads, {min(gaps):g} cm minimum section clearance"
    )
    return fingers


def assemble() -> None:
    """Set up a clay demonstration of the two fingers meeting the tip of one nose."""
    d = dimensions()
    skin = material("Terracotta clay", (0.63, 0.32, 0.19), (9, 9, 9), 0.011)
    pad_shade = material("Warm clay", (0.74, 0.42, 0.25), (9, 9, 9), 0.011)
    # The two finger colours match the drawings, so a child can tell which finger lies on top.
    index = material("Blue clay", (0.08, 0.27, 0.60), (9, 9, 9), 0.011)
    middle = material("Orange clay", (0.90, 0.33, 0.04), (9, 9, 9), 0.011)
    cheek = material("Rose clay", (0.64, 0.23, 0.15), (9, 9, 9), 0.008)
    hair = material("Dark plum clay", (0.16, 0.09, 0.13), (11, 11, 11), 0.012)
    cloth = material("Petrol blue jersey", (0.04, 0.32, 0.43), (16, 16, 16), 0.025)
    backdrop = material("Light flax backdrop", (0.67, 0.74, 0.68), (12, 12, 12), 0.006)
    _oval("Head", (0, 0.8, 14), (6.2, 3.6, 6.7), skin)
    _oval("Hair cap", (0, 1.35, 17.9), (6.28, 3.8, 3.55), hair)
    _oval("Swept fringe", (-1.6, -1.5, 18.5), (4.38, 1.58, 1.32), hair, tilt=0.18)
    for side in (-1, 1):
        _oval("Ear", (side * 6.05, 0.05, 13.95), (0.86, 0.8, 1.24), skin)
        _oval("Cheek", (side * 3.55, -1.88, 13.7), (0.96, 0.44, 0.53), cheek)
        _stroke(
            "Closed eyelid",
            [(side * 1.5, -2.40, 15.62), (side * 2.45, -2.45, 15.37), (side * 3.55, -2.01, 15.58)],
            0.08,
            hair,
        )
    y, z, radius = (d[key] for key in ("nose_y", "nose_z", "nose_radius"))
    _oval("Nose bridge", (0, y + 0.9, z + 0.65), (0.74, 0.92, 1.52), skin, tilt=0.34)
    nose = _oval("Single nose tip", (0, y, z), (radius, radius, radius), cheek)
    _stroke("Smile", [(-1.3, -2.45, 11.6), (0, -2.67, 11.25), (1.3, -2.45, 11.6)], 0.075, hair)
    _oval("Neck", (0, 0.85, 7.7), (2.4, 2.55, 2.9), skin)
    _oval("Shoulders", (0, 1.6, 5.05), (9.5, 3.4, 3.2), cloth)
    _oval("Sleeve cuff", (-0.32, y - 3.9, z - 10.1), (2.2, 1.65, 1.0), cloth)
    _oval("Palm", (-0.20, y - 3, z - 8.6), (2.0, 1.09, 1.8), skin)
    _oval("Resting thumb", (1.52, y - 3.16, z - 8.25), (0.80, 0.75, 1.24), pad_shade, tilt=-0.16)
    for finger in _touch(d, nose, (index, middle), crossed=False):
        bpy.data.objects.remove(finger, do_unlink=True)
    _touch(d, nose, (index, middle), crossed=True)
    box("Backdrop", (0, 13, 14), (140, 2, 120), backdrop, 0)
    light((-16, -24, 31), (0, -1, 13), 12500, 21)
    light((17, -14, 17), (0, -1, 13), 5200, 18)
