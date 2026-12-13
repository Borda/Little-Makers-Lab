"""Check how far two marked plastic wheels can roll on a paper track.

Purpose: Model a common start and confirm that one complete rim length fits the marked line for both wheels.
Scope: Read centimetres from out/geometry.json. Use the outer cylindrical surfaces of two lids with tape
    on the closed faces. Only the rolling edges matter here. The hidden cavities and real friction are omitted.
Usage: Run make model wheel-size or make render wheel-size from the project root.
Outputs: Add the prepared track, ruler and marked wheels to the Blender scene. Report the two rim lengths
    and the spare track in centimetres before parking the smaller lid.
Failure: Raise ValueError if the marks, contact points or available lengths fail the dimensional checks.
Used by: tools/studio.py during local model and illustrated book builds.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _check_roll(wheel, mark, line, sheet, diameter):
    """Measure one circuit along the mesh edges on the front of the upright lid."""
    bpy.context.view_layer.update()
    mesh = wheel.data
    points = [wheel.matrix_world @ vertex.co for vertex in mesh.vertices]
    face = min(p.y for p in points)
    # The cylinder also has a rear ring and axial edges. Count only the ring facing the child.
    length = 0.0
    for edge in mesh.edges:
        a, b = (points[i] for i in edge.vertices)
        if max(a.y, b.y) < face + 0.0001:
            length += (b - a).length

    start = line.location.x - line.dimensions.x / 2
    deck = sheet.location.z + sheet.dimensions.z / 2
    if not isclose(length, pi * diameter, abs_tol=0.001) or length > line.dimensions.x:
        raise ValueError(f"The measured rim of {length:g} cm must match one turn and fit the track")
    contact = min(points, key=lambda p: p.z)
    if not isclose(contact.z, deck, abs_tol=0.0001) or not isclose(contact.x, start, abs_tol=0.0001):
        raise ValueError("Stand the wheel on the paper over the start of the line")
    if not isclose(wheel.location.y, line.location.y, abs_tol=0.0001):
        raise ValueError("Centre the rolling edge on the line")
    if not isclose(mark.location.x, start, abs_tol=0.0001):
        raise ValueError("Point the mark down at the start")
    for vertex in mark.data.vertices:
        p = mark.matrix_world @ vertex.co
        if (p - wheel.location).xz.length > diameter / 2 or p.z > wheel.location.z + 0.0001:
            raise ValueError("Keep the tape below the centre and off the rolling edge")
    if not isclose(mark.location.y + mark.dimensions.y / 2, face, abs_tol=0.0001):
        raise ValueError("The tape must touch the front face")
    print(f"Wheel {diameter:g} cm, one turn {length:.3f} cm, track left {line.dimensions.x - length:.3f} cm")


def assemble() -> None:
    """Check the illustrated lids and optional bottle caps on the same track."""
    d = dimensions()
    small, large = d["diameters"]
    cap_small, cap_large = d["cap_diameters"]
    width, depth, thickness = d["sheet"]
    track, y = d["track"], d["track_y"]
    if (
        not 5 <= small < large <= 8
        or not 2.5 <= cap_small < cap_large <= 8
        or not 0 < track <= min(width, d["ruler"][0])
        or abs(y) + max(d["depth"], d["cap_depth"]) / 2 >= depth / 2
    ):
        raise ValueError("Use two different lids and a straight track within the sheet and ruler")
    paper = material("Paper", (0.95, 0.91, 0.82), (16, 16, 16), 0.003)
    ink = material("Graphite", (0.02, 0.03, 0.05), (7, 7, 7), 0.001)
    tape = material("Yellow tape", (1, 0.69, 0.008), (6, 6, 6), 0.003)
    sheet = box("A4", (0, 0, -thickness / 2), d["sheet"], paper, 0)
    line = box("Track", (0, y, 0), (track, 0.08, 0.001), ink, 0)
    for x in (-track / 2, track / 2):
        box("End mark", (x, y, 0), (0.08, 2.8, 0.001), ink, 0)

    orange, blue = (0.96, 0.083, 0.015), (0.009, 0.065, 0.36)
    for diameter, height, tint, illustrated in (
        (cap_small, d["cap_depth"], orange, False),
        (cap_large, d["cap_depth"], blue, False),
        (small, d["depth"], orange, True),
        (large, d["depth"], blue, True),
    ):
        radius = diameter / 2
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=256, radius=radius, depth=height, location=(-track / 2, y, radius), rotation=(pi / 2, 0, 0)
        )
        wheel = bpy.context.object
        wheel.name = f"Wheel {diameter} cm"
        wheel.data.materials.append(material("Plastic", tint, (8, 8, 8), 0.001, 0.28))
        bevel = wheel.modifiers.new("Rounded lip", "BEVEL")
        bevel.width = 0.08
        bevel.segments = 5
        # The corners of the strip stop short of the rounded lip.
        span = radius - 0.2
        gauge = d["tape_thickness"]
        mark = box(
            "Turn marker",
            (-track / 2, y - (height + gauge) / 2, radius - span / 2),
            (d["tape_width"], gauge, span),
            tape,
            0,
        )
        _check_roll(wheel, mark, line, sheet, diameter)
        if not illustrated:
            bpy.data.objects.remove(wheel, do_unlink=True)
            bpy.data.objects.remove(mark, do_unlink=True)
            continue
        if diameter == small:
            x, parked_y = d["parked"]
            if abs(x) + radius > width / 2 or abs(parked_y) + radius > depth / 2 or parked_y + radius >= y - height / 2:
                raise ValueError("Keep the spare wheel on the sheet and clear of the track")
            wheel.rotation_euler.x = 0
            wheel.location = (x, parked_y, height / 2)
            mark.rotation_euler.x = -pi / 2
            mark.location = (x, parked_y - span / 2, height + gauge / 2)

    wood = material("Maple", (0.9, 0.54, 0.23), (0.18, 12, 12), 0.01)
    length, breadth, high = d["ruler"]
    edge = y + 2
    box("Ruler", (0, edge + breadth / 2, high / 2), d["ruler"], wood, 0.04)
    for i in range(2 * length + 1):
        tick = 1.25 if i % 10 == 0 else 0.85 if i % 2 == 0 else 0.5
        box("Graduation", ((i - length) / 2, edge + tick / 2, high), (0.045, tick, 0.003), ink, 0)
    surface = material("Table", (0.055, 0.42, 0.42), (5, 5, 5), 0.007)
    box("Table", (0, 0, -1 - thickness), (100, 100, 2), surface, 0.1)
    light((-20, -18, 28), (0, 0, 0), 6200, 18)
    light((18, 8, 18), (0, 0, 0), 3000, 14)
