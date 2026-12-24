"""Stage a cardboard train on a right-angle track and measure corner clearance.

Purpose: Check how far a coupling must span before the inner corners of the two carriages touch.
    Also measure the optional carriages cut from toilet rolls and compare them with the boxes at the same gap.
Scope: Read centimetres from out/geometry.json and place matching rectangular boxes on two perpendicular
    lines. Hold one end a fixed distance from the turn and vary the other end along its axis.
    The roll carriages are checked for the narrowest and widest roll and hidden from the opening render.
Usage: Run make model bending-train or make lab bending-train from the repository root.
Outputs: Add the engine and carriage, folded paper, tape tabs and three string loops to a shared studio scene.
    Leave the carriage at its start and lay the three loops on the paper, so the opening does not show the result.
    Report the span at which two roll carriages touch, the box span at the same gap and the joined clearance.
Failure: Raise ValueError if the nominal footprints lose their common crossing region, the couplings do not
    include distinct outcomes, or the longest span and the assembled connection disagree.
    Raise ValueError if a roll carriage misses the corner, its base sticks out or the roll and box spans
    are too close to tell apart with a ruler.
Used by: tools/studio.py during local model checks and illustrated opening builds.
"""

from math import cos, floor, hypot, isclose, pi, sin, sqrt, tau

import bpy
from geometry import mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Smallest distance a roll carriage must reach past the rear face of the fixed one, so the rims surely meet.
MIN_RIM_OVERLAP = 0.75
#: Smallest difference between the box and roll contact spans that a child can read on a ruler.
MIN_SPAN_DIFFERENCE = 0.4
#: Smallest clearance left between the rims when the chosen loop joins two roll carriages.
MIN_LOOP_CLEARANCE = 0.25
#: Smallest card width left under a roll on each side of the base strip, so the base never becomes the corner.
MIN_BASE_INSET = 0.25


def _loop(start, end, radius, finish, spread=0.15, joined=True) -> bpy.types.Object:
    """Build a closed two-strand string loop, stretched between the cars when joined or lying loose on the paper."""
    chord = end - start
    lateral = Vector((-chord.y, chord.x, 0)).normalized() * spread
    # Taper the spread to zero at each tape tab and keep both strands between the joining faces.
    steps = 32
    points = [
        start.lerp(end, step / steps) + side * lateral * sin(pi * step / steps)
        for side, samples in ((1, range(steps + 1)), (-1, range(steps - 1, 0, -1)))
        for step in samples
    ]
    if joined and any(point.x < start.x or point.y > end.y for point in points):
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
    return loop


def _tube(name: str, centre: Vector, axis: int, size: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Model an open toilet-roll segment lying on its side with its axis along x or y.

    Args:
        name: Blender object name.
        centre: Middle of the tube axis in centimetres.
        axis: World axis of the tube, 0 for x and 1 for y.
        size: Outer radius, wall thickness and length in centimetres.
        surface: Material for the cardboard.

    Returns:
        The closed tube mesh with outer, inner and both end faces.

    Examples:
        >>> tube = _tube("Roll", Vector((0, 0, 2.3)), 0, (2.25, 0.08, 5), card)  # doctest: +SKIP
    """
    radius, wall, length = size
    along = Vector((1, 0, 0)) if axis == 0 else Vector((0, 1, 0))
    across = Vector((0, 1, 0)) if axis == 0 else Vector((1, 0, 0))
    sides = 64
    loops = ((radius, -length / 2), (radius, length / 2), (radius - wall, length / 2), (radius - wall, -length / 2))
    vertices = [
        tuple(centre + along * s + across * (r * cos(tau * i / sides)) + Vector((0, 0, r * sin(tau * i / sides))))
        for r, s in loops
        for i in range(sides)
    ]
    faces: list[tuple[int, int, int, int]] = []
    for loop in range(len(loops)):
        start, end = loop * sides, (loop + 1) % len(loops) * sides
        faces.extend((start + i, start + (i + 1) % sides, end + (i + 1) % sides, end + i) for i in range(sides))
    return mesh_object(name, vertices, faces, surface)


def _roll_carriage(d: dict, centre: tuple, axis: int, radius: float, finishes: tuple) -> list:
    """Tape one toilet-roll segment on a narrow card base that stops it rolling.

    Args:
        d: Lab dimensions in centimetres.
        centre: Plan centre of the carriage on the paper, x and y.
        axis: World axis of the carriage, 0 for x and 1 for y.
        radius: Outer roll radius.
        finishes: Materials for the roll and the card base.

    Returns:
        The roll first, then its base.

    Examples:
        >>> roll, base = _roll_carriage(d, (-3.5, 0), 0, 2.25, (card, kraft))  # doctest: +SKIP
    """
    roll_card, base_card = finishes
    base_length, base_width, thickness = d["carriage_base"]
    paper_top = d["paper"][2]
    size = (base_length, base_width, thickness) if axis == 0 else (base_width, base_length, thickness)
    base = box("Roll carriage base", (*centre, paper_top + thickness / 2), size, base_card, 0)
    middle = Vector((*centre, paper_top + thickness + radius))
    roll = _tube("Toilet-roll carriage", middle, axis, (radius, d["roll_wall"], d["carriage_length"]), roll_card)
    return [roll, base]


def _check_roll_supply(d: dict, diameter: float) -> tuple[int, float]:
    """Count the carriages per roll and the overlap of the marking band around it.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outer roll diameter.

    Returns:
        Carriages cut from one roll and the band overlap after one turn.

    Raises:
        ValueError: If a roll gives fewer than two carriages, the band misses the cut line or fails to close,
            or the base sticks out of the roll in plan.

    Examples:
        >>> _check_roll_supply({"roll_length": 10, "carriage_length": 5, "marking_band": [16, 5],
        ...     "band_overlap": 0.25, "carriage_base": [5, 3, 0.04]}, 5)[0]
        2
    """
    per_roll = floor(d["roll_length"] / d["carriage_length"] + 1e-9)
    band_length, band_width = d["marking_band"]
    overlap = band_length - pi * diameter
    base_length, base_width, _ = d["carriage_base"]
    if per_roll < 2:
        raise ValueError("Each roll must give two carriages for the test")
    if not isclose(band_width, d["carriage_length"], abs_tol=1e-5) or overlap < d["band_overlap"]:
        raise ValueError("The marking band must be one carriage wide and overlap itself around the widest roll")
    if base_length > d["carriage_length"] + 1e-5 or (diameter - base_width) / 2 < MIN_BASE_INSET:
        raise ValueError("The card base must stay inside the roll outline so the rims remain the corners")
    return per_roll, overlap


def _roll_pair(d: dict, radius: float, finishes: tuple) -> tuple[float, float, list]:
    """Slide one roll carriage until its rim touches the fixed one, then join them with the chosen loop.

    Args:
        d: Lab dimensions in centimetres.
        radius: Outer roll radius.
        finishes: Materials for the roll, the card base and the string.

    Returns:
        Span between the top rim points at contact, rim clearance with the chosen loop and all parts.

    Raises:
        ValueError: If the moving roll would pass the fixed one without meeting it or the loop bumps.

    Examples:
        >>> span, clearance, parts = _roll_pair(d, 2.25, (card, kraft, red))  # doctest: +SKIP
    """
    gap, length = d["roll_gap"], d["carriage_length"]
    fixed = _roll_carriage(d, (-gap - length / 2, 0), 0, radius, finishes[:2])
    moving = _roll_carriage(d, (0, 20), 1, radius, finishes[:2])
    bpy.context.view_layer.update()
    (_, rear), (_, side), _ = mesh_bounds(fixed[0])
    if rear - mesh_bounds(moving[0])[0][0] < MIN_RIM_OVERLAP:
        raise ValueError("The moving roll must reach well past the rear rim of the fixed roll")
    for part in moving:
        part.location.y += side + length / 2 - 20
    bpy.context.view_layer.update()
    if not isclose(mesh_bounds(moving[0])[1][0], side, abs_tol=1e-4):
        raise ValueError("The moving rim must stop exactly at the side of the fixed roll")
    contact = hypot(rear, side)
    reach = sqrt(d["roll_loop"] ** 2 - rear**2)
    for part in moving:
        part.location.y += reach - side
    bpy.context.view_layer.update()
    clearance = mesh_bounds(moving[0])[1][0] - side
    if clearance < MIN_LOOP_CLEARANCE:
        raise ValueError("The chosen loop must keep the roll rims apart on the bend")
    # The loop is taped on top of each rim, so both dots sit at the same height above the track lines.
    top = d["paper"][2] + d["carriage_base"][2] + 2 * radius
    string = _loop(Vector((rear, 0, top)), Vector((0, reach, top)), d["string_radius"], finishes[2])
    return contact, clearance, [*fixed, *moving, string]


def _roll_carriages(d: dict, box_edge: float, finishes: tuple) -> None:
    """Check the roll carriages for the narrowest and widest roll, compare them with the boxes, then hide them.

    Args:
        d: Lab dimensions in centimetres.
        box_edge: Measured half-width of the cardboard boxes.
        finishes: Materials for the roll, the card base and the string.

    Raises:
        ValueError: If the roll and box contact spans are too close to compare with a ruler.

    Examples:
        >>> _roll_carriages(d, 3.0, (card, kraft, red))  # doctest: +SKIP
    """
    gap, loop = d["roll_gap"], d["roll_loop"]
    box_contact = hypot(gap, box_edge)
    box_signed = sqrt(loop**2 - gap**2) - box_edge
    for diameter in d["roll_diameters"]:
        per_roll, overlap = _check_roll_supply(d, diameter)
        contact, clearance, parts = _roll_pair(d, diameter / 2, finishes)
        if box_contact - contact < MIN_SPAN_DIFFERENCE:
            raise ValueError("Boxes and roll carriages must touch at clearly different spans")
        for part in parts:
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Roll carriages, {diameter:g} cm roll: rims touch at {contact:.2f} cm span, "
            f"{box_contact - contact:.2f} cm shorter than the boxes; {loop:g} cm loop leaves {clearance:.2f} cm; "
            f"rim reaches {diameter / 2 - gap:.2f} cm past the rear at {gap:g} cm and "
            f"{diameter / 2 - d['fixed_end']:.2f} cm at {d['fixed_end']:g} cm; band overlap {overlap:.2f} cm; "
            f"{per_roll} carriages per roll."
        )
    print(
        f"Boxes at the same {gap:g} cm gap touch at {box_contact:.2f} cm span; "
        f"the {loop:g} cm loop gives a signed gap of {box_signed:+.2f} cm."
    )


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
    tab_room = length / 2 - max(v.x for v in cap_vertices)
    if tab_room < d["tab"][0]:
        raise ValueError("The roof behind the cab must leave room for the tape tab of a loop")
    if chimney_edge >= cab_edge:
        raise ValueError("Cab and paper chimney must leave separate attachment areas")
    print(
        f"Cab and chimney fit over the {length:g} × {width:g} cm engine with {cab_edge - chimney_edge:.2f} cm between them."
    )
    print(f"Roof behind the cab leaves {tab_room:.2f} cm for the {d['tab'][0]:g} cm tape tab.")
    print(
        f"Folded card roof covers the cab with {width / 2 - max(abs(v.y) for v in cap_vertices):.2f} cm to either engine side."
    )


def _loose_loops(d: dict, string: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Lay the three loops with their tape tabs on the free half of the sheet."""
    depth, width = d["tab"]
    top = d["paper"][2]
    for row, span in enumerate(d["couplings"]):
        y = -6.0 - 2.7 * row
        start = Vector((-3.0, y, top + d["string_radius"]))
        _loop(start, start + Vector((span, 0, 0)), d["string_radius"], string, 0.3, joined=False)
        box("Tape tab on loop", (start.x - depth / 2, y, top + 0.05), (depth, width, 0.08), tape, 0.01)
        print(f"{span:g} cm loop: cut {2 * (span + d['string_ends']):g} cm of string.")


def assemble() -> None:
    """Check all spans and display the train at its start with the three loops ready."""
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
    box("A4 paper", (0, 0, paper_z / 2), d["paper"], card, 0)
    z = paper_z + 0.004
    crease = material("Shaded paper crease", (0.55, 0.57, 0.56), (25, 25, 20), 0.002)
    sheet_x, sheet_y = d["paper"][0] / 2, d["paper"][1] / 2
    box("Crease across", (0, 0, paper_z + 0.001), (2 * sheet_x, 0.06, 0.004), crease, 0)
    box("Crease along", (0, 0, paper_z + 0.001), (0.06, 2 * sheet_y, 0.004), crease, 0)
    if fixed_end + length > sheet_x:
        raise ValueError("The taped engine must fit on its half of the crease")
    box("Horizontal track", (-sheet_x / 2, 0, z), (sheet_x, 0.13, 0.008), marker, 0)
    box("Perpendicular track", (0, sheet_y / 2, z), (0.13, sheet_y, 0.008), marker, 0)
    box("Start mark", (0, d["start"], z + 0.001), (5.0, 0.12, 0.008), marker, 0)
    box("Fixed end mark", (-fixed_end, 0, z + 0.001), (0.12, 5.0, 0.008), marker, 0)

    mid_height = paper_z + height / 2
    roof_height = paper_z + height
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

    # Both dots sit on the roof edges, so the taut loop spans the same distance as in plan.
    joined = _loop(Vector((-fixed_end, 0, roof_height)), Vector((0, end_y, roof_height)), d["string_radius"], string)
    joined.hide_render = True
    joined.hide_set(True)
    if d["start"] <= end_y:
        raise ValueError("The carriage must start beyond the reach of the longest loop")
    moving.location.y = d["start"] + length / 2
    bpy.context.view_layer.update()
    print(f"Carriage starts {d['start'] - end_y:.2f} cm beyond the reach of the longest loop.")
    for x, y in ((-fixed_end - 0.2, 0), (0, d["start"] + 0.2)):
        box("Roof dot", (x, y, roof_height + 0.004), (0.34, 0.34, 0.01), marker, 0.16)
    # A strip on each long side holds the engine to the sheet, so both hands stay free for the test.
    for side in (-1, 1):
        middle = -fixed_end - length / 2 - 0.65
        box("Tape on paper", (middle, side * (box_edge + 0.6), paper_z + 0.006), (1.2, 1.2, 0.012), tape, 0.004)
        box("Tape on engine", (middle, side * (box_edge + 0.012), paper_z + 0.55), (1.2, 0.012, 1.1), tape, 0.004)
    _loose_loops(d, string, tape)
    _dress_train(d, fixed, moving)
    roof_z = paper_z + height + 0.006
    box("Carriage carton fold", (0, moving.location.y, roof_z), (0.06, length - 0.08, 0.014), tape, 0.006)
    # The optional roll carriages use the same bend with their own gap, so they stay out of the opening render.
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    _roll_carriages(d, box_edge, (roll, cream, string))
    light((-13, -10, 23), (-2, 4, 0), 4800, 13)
    light((16, 15, 21), (-2, 4, 0), 3400, 19)
