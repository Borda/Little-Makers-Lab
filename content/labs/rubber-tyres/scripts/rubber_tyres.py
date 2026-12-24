"""Show a pair of lid wheels at the top of a tabletop-size traction ramp.

Purpose: Check the size and position of both lids, removable treads and two lines on the ramp.
Scope: Dimensions in centimetres describe a smooth incline, plastic lids and two rubber strips.
    The meshes represent rigid shapes and the wheelset is shown only in its starting pose.
Usage: Run make model rubber-tyres from the root, or make lab rubber-tyres to render the opening.
Outputs: Add the two-wheeled test model, ramp and floor to the current scene. Print contact,
    edge clearance and the predicted rotation without slipping for each wheel configuration.
Failure: Raise ValueError if the wheels or bands cannot fit at the marked start and finish.
Used by: tools/studio.py for standalone and collected editions.
"""

from math import asin, cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ring(name, center, inner, outer, breadth, finish):
    """Make a ring with flat sides for an open lid or its rubber band."""
    vertices = []
    count = 128
    for radius, y in ((inner, -breadth / 2), (outer, -breadth / 2), (outer, breadth / 2), (inner, breadth / 2)):
        vertices.extend((radius * cos(tau * i / count), y, radius * sin(tau * i / count)) for i in range(count))
    faces = []
    for layer in range(4):
        lower, upper = layer * count, ((layer + 1) % 4) * count
        faces.extend((lower + i, upper + i, upper + (i + 1) % count, lower + (i + 1) % count) for i in range(count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(finish)
    ring = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(ring)
    ring.location = center
    return ring


def _check_fit(wheels, deck, slope, start_x, width, radius, length, observation):
    """Check that the outer rims contact the deck with room for both readings."""
    bpy.context.view_layer.update()
    normal = Vector((sin(slope), 0, cos(slope)))
    downhill = Vector((cos(slope), 0, -sin(slope)))
    points = [wheel.matrix_world @ vertex.co for wheel in wheels for vertex in wheel.data.vertices]
    contact = min((point - deck).dot(normal) for point in points)
    if abs(contact) > 0.002:
        raise ValueError(f"Rim lifts from or sinks into the board by {contact:g} cm")
    far = max(abs(point.y) for point in points)
    projections = [(point - deck).dot(downhill) + start_x for point in points]
    if min(projections) < 0 or max(projections) + observation > length or far >= width / 2:
        raise ValueError("Both lid wheels must fit on the board through the observation line")
    if not isclose(max(projections) - min(projections), 2 * radius, abs_tol=0.003):
        raise ValueError("Measured turning diameter differs from the intended rim")
    print(
        f"Radius {radius:.2f} cm: contact residual {contact:.4f} cm, {width / 2 - far:.2f} cm edge clearance, "
        f"{observation / radius * 180 / pi:.1f}° over {observation:g} cm without sliding"
    )


def assemble() -> None:
    """Build the ramp and compare rigid bare wheels against their banded rims."""
    d = dimensions()
    length, width, thick = d["board"]
    radius, depth = d["radius"], d["lid_depth"]
    start, observation, rise = d["start"], d["observation"], d["rise"]
    tread_width, tread_thickness = d["tread_width"], d["tread_thickness"]
    if not (0 < rise < length and 0 < tread_width < depth and tread_thickness > 0):
        raise ValueError("The slope and band must fit the board and lid dimensions")
    slope = asin(rise / length)
    downhill = Vector((cos(slope), 0, -sin(slope)))
    normal = Vector((sin(slope), 0, cos(slope)))
    board_center = Vector((0, 0, rise / 2 + thick * cos(slope) / 2))
    top = board_center - downhill * length / 2 + normal * thick / 2
    deck = top + downhill * start
    wood = material("Birch board", (0.79, 0.60, 0.35), (0.15, 21, 21), 0.012)
    card = material("Book pages", (0.83, 0.77, 0.62), (8, 8, 50), 0.012)
    book = material("Blue book cloth", (0.044, 0.13, 0.27), (12, 12, 11), 0.009)
    plastic = material("Plastic lid", (0.60, 0.79, 0.90), (12, 12, 12), 0.006, 0.38)
    rubber = material("Orange rubber", (0.92, 0.24, 0.045), (10, 10, 10), 0.005)
    marker = material("Red marker", (0.62, 0.06, 0.03), (12, 12, 12), 0.004)
    stripe = material("Marker line", (0.04, 0.25, 0.36), (14, 14, 14), 0.003)
    ramp = box("Board", board_center, (length, width, thick), wood, 0.06)
    ramp.rotation_euler.y = slope
    for index in range(4):
        z = (index + 0.5) * rise / 4
        x = top.x - thick * sin(slope) - 4.3
        box("Book pages", (x, 0, z), (8.3, 10.1, rise / 4 - 0.25), card, 0.06)
        for side in (-1, 1):
            box("Book cover", (x, 0, z + side * (rise / 8 - 0.07)), (8.6, 10.5, 0.14), book, 0.04)

    for offset in (0, observation):
        line = box("Track mark", deck + downhill * offset + normal * 0.012, (0.13, width, 0.02), stripe, 0.006)
        line.rotation_euler.y = slope

    lids = []
    bands = []
    for sign in (-1, 1):
        across = Vector((0, sign * depth / 2, 0))
        lids.append(_ring("Lid rim", deck + normal * radius + across, radius - 0.19, radius, depth, plastic))
        bands.append(
            _ring(
                "Rubber band",
                deck + normal * radius + across,
                radius,
                radius + tread_thickness,
                tread_width,
                rubber,
            )
        )
    _check_fit(lids, deck, slope, start, width, radius, length, observation)
    for wheel in (*lids, *bands):
        wheel.location += normal * tread_thickness
    _check_fit(bands, deck, slope, start, width, radius + tread_thickness, length, observation)
    center = deck + normal * (radius + tread_thickness)
    # The closed faces meet in the middle; the open sides face the viewer and the far side.
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=128, radius=radius - 0.075, depth=0.16, location=center, rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.name = "Joined closed lid faces"
    bpy.context.object.data.materials.append(plastic)
    box("Arrow stem", center + Vector((0, -0.085, 0.72)), (0.24, 0.025, 1.44), marker, 0.007)
    for angle in (-pi / 4, pi / 4):
        half = box(
            "Arrow point",
            center + Vector((0.27 if angle < 0 else -0.27, -0.09, 1.39)),
            (0.23, 0.025, 0.81),
            marker,
            0.012,
        )
        half.rotation_euler.y = angle
    towel = material("Cotton towel", (0.80, 0.30, 0.24), (22, 27, 22), 0.06)
    for z, x in ((0.22, 11.2), (0.66, 11.3), (1.10, 11.2)):
        box("Folded towel", (x, 0, z), (7.2, 11.6, 0.44), towel, 0.21)
    surface = material("Slate floor", (0.42, 0.50, 0.52), (5, 5, 5), 0.02)
    box("Floor", (0, 0, -0.9), (130, 130, 1.8), surface, 0.1)
    light((-16, -24, 26), (0, 0, 5), 5400, 16)
    light((17, 15, 23), (0, 0, 5), 3400, 16)
