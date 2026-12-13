"""Stage a cardboard train on a right-angle track and measure corner clearance.

Purpose: Check how far a coupling must span before the inner corners of the two carriages touch.
Scope: Read centimetres from out/geometry.json and place matching rectangular boxes on two perpendicular
    lines. Hold one end a fixed distance from the turn and vary the other end along its axis.
Usage: Run make model bending-train or make lab bending-train from the repository root.
Outputs: Add the engine and carriage, paper angle, tape tabs and longest string loop to a shared studio scene.
Failure: Raise ValueError if the nominal footprints lose their common crossing region, the couplings do not
    include distinct outcomes, or the longest span and the assembled connection disagree.
Used by: tools/studio.py during local model checks and illustrated opening builds.
"""

from math import cos, hypot, isclose, pi, sin, sqrt, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _loop(start, end, radius, finish):
    """Build a closed two-strand string loop stretched between the tape tabs."""
    chord = end - start
    lateral = Vector((-chord.y, chord.x, 0)).normalized() * 0.15
    # Taper the spread to zero at each tape tab and keep both strands between the joining faces.
    steps = 32
    points = [
        start.lerp(end, step / steps) + side * lateral * sin(pi * step / steps)
        for side, samples in ((1, range(steps + 1)), (-1, range(steps - 1, 0, -1)))
        for step in samples
    ]
    if any(point.x < start.x or point.y > end.y for point in points):
        raise ValueError("The drawn loop must exit both tape tabs without crossing a box face")
    curve = bpy.data.curves.new("Twine path", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    spline.use_cyclic_u = True
    loop = bpy.data.objects.new("Closed coupling loop", curve)
    bpy.context.collection.objects.link(loop)
    curve.materials.append(finish)


def _dress_train(d, engine, carriage):
    """Fit the folded cab roof and hollow chimney, then add marker details to the boxes."""
    _, width, height = d["box_size"]
    _, cab_width, cab_height = d["cab_size"]
    roof = height / 2
    navy = material("Dark blue marker", (0.023, 0.052, 0.08), (26, 22, 23), 0.002)
    glass = material("Sky blue marker", (0.12, 0.36, 0.46), (26, 22, 23), 0.002)
    warm = material("Ochre felt tip", (0.87, 0.49, 0.09), (26, 22, 23), 0.002)
    cab_board = material("Natural cardboard cab", (0.70, 0.42, 0.24), (17, 18, 30), 0.015)
    dark_card = material("Deep teal paper", (0.032, 0.12, 0.14), (23, 24, 21), 0.01)
    tape = material("Paper tape on cab", (0.90, 0.77, 0.47), (18, 18, 23), 0.006)

    cab_x = d["cab_offset"]
    cab = box("Small box cab", (cab_x, 0, roof + cab_height / 2), d["cab_size"], cab_board, 0.055)
    cab.parent = engine
    cap_length = d["cab_roof_length"]
    cap_thickness = d["cab_roof_thickness"]
    fold = d["cab_roof_fold"]
    cab_top = roof + cab_height
    cap_top = box(
        "Card roof top", (cab_x, 0, cab_top + cap_thickness / 2), (cap_length, cab_width, cap_thickness), dark_card, 0
    )
    cap_top.parent = engine
    cap_parts = [cap_top]
    for side in (-1, 1):
        # Fold the tinted strip down against the two long sides of the cab.
        fold_y = side * (cab_width + cap_thickness) / 2
        edge = box(
            "Folded roof edge", (cab_x, fold_y, cab_top - fold / 2), (cap_length, cap_thickness, fold), dark_card, 0
        )
        edge.parent = engine
        cap_parts.append(edge)
        cab_window = box(
            "Drawn cab window", (cab_x, side * cab_width / 2, roof + 1.65), (1.36, 0.014, 1.16), glass, 0.006
        )
        cab_window.parent = engine
        tab = box("Tape tab for cab", (cab_x, side * cab_width / 2, roof + 0.22), (0.72, 0.035, 0.43), tape, 0.009)
        tab.parent = engine
        for x in (-2.60, -0.75, 1.15):
            window = box("Drawn carriage window", (x, side * width / 2, 0.48), (1.26, 0.012, 0.87), glass, 0.005)
            window.parent = carriage
        for body in (engine, carriage):
            for x in (-2.30, 0.95):
                # The discs represent flat marker strokes. Their ends stay well away from the contact corners.
                for radius, ink, inset in ((0.60, navy, 0.004), (0.31, warm, 0.009)):
                    bpy.ops.mesh.primitive_cylinder_add(
                        vertices=64,
                        radius=radius,
                        depth=0.005,
                        location=(x, side * (width / 2 + inset), -0.70),
                        rotation=(pi / 2, 0, 0),
                    )
                    mark = bpy.context.object
                    mark.name = "Marker wheel"
                    mark.data.materials.append(ink)
                    mark.parent = body
        # A thin ink stripe distinguishes the passenger carriage even from a low viewpoint.
        stripe = box("Carriage waist stripe", (-0.63, side * width / 2, -0.005), (5.14, 0.01, 0.13), warm, 0.004)
        stripe.parent = carriage

    # Model the folded paper wall, with a visible open rim and a slightly flared leading edge.
    radius = d["chimney_radius"]
    chimney_height = d["chimney_height"]
    chimney_x = d["chimney_offset"]
    segments = 48
    rings = [
        (radius, roof),
        (radius * 1.12, roof + chimney_height),
        (radius * 1.07, roof + chimney_height),
        (radius - 0.03, roof),
    ]
    vertices = [
        (chimney_x + r * cos(i * tau / segments), r * sin(i * tau / segments), z)
        for r, z in rings
        for i in range(segments)
    ]
    faces = [
        (
            ring * segments + i,
            ring * segments + (i + 1) % segments,
            ((ring + 1) % len(rings)) * segments + (i + 1) % segments,
            ((ring + 1) % len(rings)) * segments + i,
        )
        for ring in range(len(rings))
        for i in range(segments)
    ]
    mesh = bpy.data.meshes.new("Rolled paper tube")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    chimney = bpy.data.objects.new("Open paper chimney", mesh)
    bpy.context.collection.objects.link(chimney)
    chimney.data.materials.append(dark_card)
    chimney.parent = engine
    for polygon in chimney.data.polygons:
        polygon.use_smooth = polygon.index // segments in (0, 2)
    seam = box("Tape on chimney seam", (chimney_x - 0.007, -radius, roof + 0.11), (0.51, 0.14, 0.22), tape, 0.013)
    seam.parent = engine

    # The raised additions sit on the roof, with no overhang into the area where the two corners meet.
    cab_vertices = [cab.location + vertex.co for vertex in cab.data.vertices]
    cap_vertices = [part.location + vertex.co for part in cap_parts for vertex in part.data.vertices]
    perimeter = cab_vertices + cap_vertices + [vertex.co for vertex in mesh.vertices]
    length = d["box_size"][0]
    if any(abs(v.x) > length / 2 or abs(v.y) > width / 2 or v.z < roof - 0.0001 for v in perimeter):
        raise ValueError("Cab and paper chimney must sit entirely inside the engine's footprint")
    cab_edge = min(v.x for v in cab_vertices)
    if max(v.x for v in cap_vertices) - min(v.x for v in cap_vertices) < d["cab_size"][0]:
        raise ValueError("The folded cap must cover the entire cab roof")
    if min(v.z for v in cap_vertices) < cab_top - fold - 0.0001:
        raise ValueError("The roof fold must meet the side of the cab at its top edge")
    chimney_edge = max(v.co.x for v in mesh.vertices)
    if chimney_edge >= cab_edge:
        raise ValueError("Cab and paper chimney must leave separate attachment areas")
    print(
        f"Cab and chimney fit over the {length:g} × {width:g} cm engine with {cab_edge - chimney_edge:.2f} cm between them."
    )
    print(
        f"Folded card roof covers the cab with {width / 2 - max(abs(v.y) for v in cap_vertices):.2f} cm to either engine side."
    )


def assemble() -> None:
    """Check all spans and display the setup with the long coupling fitted."""
    d = dimensions()
    length, width, height = d["box_size"]
    fixed_end = d["fixed_end"]
    cream = material("Natural cardboard carriage", (0.73, 0.51, 0.30), (18, 19, 24), 0.015)
    kraft = material("Natural cardboard engine", (0.60, 0.32, 0.16), (20, 23, 18), 0.012)
    card = material("Off-white worksheet", (0.89, 0.88, 0.81), (25, 25, 20), 0.005)
    marker = material("Blue pencil", (0.035, 0.17, 0.32), (21, 20, 20), 0.003)
    string = material("Red cotton twine", (0.73, 0.055, 0.045), (40, 40, 40), 0.022)
    tape = material("Cream masking tape", (0.97, 0.79, 0.43), (16, 16, 17), 0.006)
    desktop = material("Dove blue painted desktop", (0.30, 0.43, 0.48), (0.07, 2.8, 0.9), 0.025, roughness=0.58)
    paper_z = d["paper"][2]
    box("Table", (0, 0, -0.5), (110, 110, 1), desktop, 0)
    box("A4 paper", (-3, 5.2, paper_z / 2), d["paper"], card, 0)
    z = paper_z + 0.004
    box("Horizontal track", (-6.5, 0, z), (13, 0.13, 0.008), marker, 0)
    box("Perpendicular track", (0, 7.5, z), (0.13, 15, 0.008), marker, 0)
    box("Fixed end mark", (-fixed_end, 0, z + 0.001), (0.12, 5.0, 0.008), marker, 0)
    box("Right-angle symbol horizontal", (-0.55, 1.1, z), (1.1, 0.08, 0.008), marker, 0)
    box("Right-angle symbol vertical", (-1.1, 0.55, z), (0.08, 1.1, 0.008), marker, 0)

    mid_height = paper_z + height / 2
    fixed = box("Fixed engine", (-fixed_end - length / 2, 0, mid_height), d["box_size"], kraft, 0.04)
    moving = box("Sliding carriage", (0, length / 2, mid_height), d["box_size"], cream, 0.04)
    moving.rotation_euler.z = pi / 2
    bpy.context.view_layer.update()
    fixed_vertices = [fixed.matrix_world @ vertex.co for vertex in fixed.data.vertices]
    box_edge = max(vertex.y for vertex in fixed_vertices)
    if not isclose(box_edge, width / 2, abs_tol=0.0001):
        raise ValueError("Measured box width differs from the stated footprint")
    measured_fixed_end = -max(vertex.x for vertex in fixed_vertices)
    slide_vertices = [moving.matrix_world @ vertex.co for vertex in moving.data.vertices]
    if min(vertex.x for vertex in slide_vertices) >= -measured_fixed_end:
        raise ValueError("Both boxes must cross the inner corner when moved together")
    minimum = hypot(measured_fixed_end, box_edge)
    gaps = []
    end_y = 0.0
    for span in d["couplings"]:
        if span < measured_fixed_end:
            raise ValueError("Each selected span must reach the other leg in the idealised centreline geometry")
        end_y = sqrt(span**2 - measured_fixed_end**2)
        moving.location.y = end_y + length / 2
        bpy.context.view_layer.update()
        moving_edge = min((moving.matrix_world @ vertex.co).y for vertex in moving.data.vertices)
        gap = moving_edge - box_edge
        gaps.append(gap)
        print(f"{span:g} cm loop: signed gap {gap:+.2f} cm along sliding direction.")
    if not min(gaps) < 0 < gaps[-1] or not isclose(hypot(fixed_end, end_y), d["couplings"][-1], abs_tol=0.0001):
        raise ValueError("The longest coupling must clear the corners and the comparison must include a contact case")
    print(f"Corner contact at {minimum:.2f} cm required coupling span.")

    # Keep narrow loop strands visible around the chord without obscuring the attachment points.
    start = Vector((-fixed_end, 0, mid_height))
    finish = Vector((0, end_y, mid_height))
    _loop(start, finish, d["string_radius"], string)
    box("Tape at fixed end", (start.x + 0.008, 0, mid_height), (0.018, 0.95, 1.15), tape, 0.008)
    box("Tape at sliding end", (0, finish.y - 0.008, mid_height), (0.95, 0.018, 1.15), tape, 0.008)
    _dress_train(d, fixed, moving)
    roof_z = paper_z + height + 0.006
    box("Carriage carton fold", (0, moving.location.y, roof_z), (0.06, length - 0.08, 0.014), tape, 0.006)
    light((-13, -10, 23), (-2, 4, 0), 4800, 13)
    light((16, 15, 21), (-2, 4, 0), 3400, 19)
