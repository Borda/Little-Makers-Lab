"""Build the cardboard spine and measure its three starting stacks.

Purpose: Give the illustrator a centimetre-scale view of the experimental model and verify that the cord fits.
    Also measure the optional spine of closed toilet-roll drums that uses the same foam inserts.
Scope: Read the prepared dimensions in out/geometry.json. Make pierced cardboard and foam pieces in the
    three trial configurations, each vertebra with a knob on its top edge and the holes at the same height
    above the desk. Use a static straight stack for each fit check. No forces or deformations are simulated. The drum spine is checked for the narrowest
    and widest roll and hidden from the opening render. Its tilt limit assumes foam that does not squash.
Usage: Run make model spine-model or make render spine-model at the repository root.
Outputs: Fill the shared studio with the five-insert starting stack, cord, clothes pegs and desk. Print fit for all three variants.
    Print the marked cardboard area, the rolls needed, the drum stack lengths, the band overlap,
    the foam margin and the cord reserve.
Failure: Raise ValueError for invalid sizes or a mesh that does not match the assembled dimensions.
    Raise ValueError if a roll gives too few rings, a foam insert overhangs a lid or a cord is too short for the pegs.
Used by: The shared studio for the illustrated standalone lab and chapter openings.
"""

from itertools import pairwise
from math import asin, ceil, cos, degrees, floor, hypot, pi, radians, sin

import bpy
from geometry import check_length, check_marking_band, mesh_bounds, mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _piece(name, start, thickness, width, centre, radius, finish, *, round_edge=False):
    """Mesh a square slab, or a round lid, around a straight circular hole parallel to the cord."""
    vertices = []
    segments = 32
    # The outer loop follows the square perimeter and includes each corner, or the circle of a round lid.
    for x in (start, start + thickness):
        for index in range(segments):
            angle = 2 * pi * index / segments
            y, z = cos(angle), sin(angle)
            reach = width / 2 if round_edge else width / (2 * max(abs(y), abs(z)))
            vertices.extend([(x, y * reach, centre + z * reach), (x, y * radius, centre + z * radius)])
    faces = []
    back = 2 * segments
    for index in range(segments):
        i = 2 * index
        j = (i + 2) % back
        faces.extend(
            [
                (i, i + 1, j + 1, j),
                (i + back, j + back, j + back + 1, i + back + 1),
                (i, j, j + back, i + back),
                (i + 1, i + 1 + back, j + 1 + back, j + 1),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _measure_piece(part, start, width, thickness, centre, radius):
    """Check that the slab abuts its neighbour and clears the cord throughout."""
    points = [vertex.co for vertex in part.data.vertices]
    check_length("Start of layer", min(p.x for p in points), start)
    end = max(p.x for p in points)
    check_length("Thickness", end - start, thickness)
    check_length("Square width", max(p.y for p in points) - min(p.y for p in points), width)
    check_length("Square height", max(p.z for p in points) - min(p.z for p in points), width)
    check_length("Centre of square", (max(p.z for p in points) + min(p.z for p in points)) / 2, centre)
    # Inner-wall faces are planar chords, so their centres lie closer to the axis than the rim vertices do.
    inside = [face for face in part.data.polygons if abs(face.normal.x) < 0.00001]
    clearance = min(Vector((face.center.y, face.center.z - centre)).length for face in inside)
    check_length("Minimum bore clearance from axis", clearance, radius * cos(pi / 32))
    return end


def _knob(d: dict, start: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Raise the knob on the top edge of one square vertebra and measure where it stands.

    Args:
        d: Lab dimensions in centimetres.
        start: Position of the card face along the cord.
        finish: Material of the cardboard.

    Returns:
        The knob mesh, flush with both faces of the card.

    Raises:
        ValueError: If the knob misses its size or its place on the card.

    Examples:
        >>> part = _knob(d, 0, tan)  # doctest: +SKIP
    """
    half, foot, tip = d["knob_width"] / 2, d["card_width"], d["card_width"] + d["knob_height"]
    corners = ((-half, foot), (half, foot), (half, tip), (-half, tip))
    vertices = [(x, y, z) for x in (start, start + d["card_thickness"]) for y, z in corners]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), *((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4))]
    part = mesh_object("Vertebra knob", vertices, faces, finish)
    (x0, x1), (y0, y1), (z0, z1) = mesh_bounds(part)
    check_length("Knob thickness", x1 - x0, d["card_thickness"])
    check_length("Knob on the top edge", z0, d["card_width"])
    check_length("Knob height", z1 - z0, d["knob_height"])
    check_length("Knob in the middle", y0 + y1, 0)
    return part


def _check_marking(d: dict) -> None:
    """Check that the marked vertebrae fit the cardboard and that the knob leaves both pressed edges alone.

    Args:
        d: Lab dimensions in centimetres.

    Raises:
        ValueError: If the marking overruns the cardboard or the knob reaches near an edge that meets in the bend.

    Examples:
        >>> _check_marking(d)  # doctest: +SKIP
    """
    columns, rows = d["marked_grid"]
    wide, high = columns * d["card_width"], rows * (d["card_width"] + d["knob_height"])
    if columns * rows != d["cards"] or wide > d["sheet"][0] - 1 or high > d["sheet"][1] - 1:
        raise ValueError("Mark every vertebra on the listed cardboard with a margin around the knobs")
    shoulder = (d["card_width"] - d["knob_width"]) / 2
    if shoulder < 1:
        raise ValueError("Keep the knob away from the edges that meet in the bend")
    print(f"Marking: {wide:.1f} × {high:.1f} cm with knobs, {shoulder:.2f} cm from each knob to the upright edges")


def _cord(length, stack, height, radius):
    """Keep the cord axial through the holes and measure its full centreline including the loose ends."""
    reach = (length - stack) / 2
    axial = stack / 2
    points = [Vector((-axial, 0, height)), Vector((axial, 0, height))]
    for side in (-1, 1):
        # The free end slopes away from the face before lying on the desk.
        shoulder = Vector((side * (axial + 1.0), -0.5, height))
        foot = Vector((side * (axial + 2.0), -1.65, radius))
        remaining = reach - (shoulder - points[0 if side < 0 else -1]).length - (foot - shoulder).length
        if remaining <= 0:
            raise ValueError("Leave enough cord to reach the tabletop on both ends")
        tail = foot + remaining * Vector((side * 0.75, -0.66, 0)).normalized()
        if side < 0:
            points[:0] = [tail, foot, shoulder]
        else:
            points.extend((shoulder, foot, tail))
    check_length("Cord length", sum((b - a).length for a, b in pairwise(points)), length)
    curve = bpy.data.curves.new("Cotton cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    strand = curve.splines.new("POLY")
    strand.points.add(len(points) - 1)
    for vertex, point in zip(strand.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new("Cotton cord", curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(material("Purple cotton", (0.14, 0.05, 0.30), (24, 24, 50), 0.015))


def _peg(d: dict, side: int, face: float, height: float) -> None:
    """Clamp a clothes peg on the cord beside an end card, with its handles sloping back to the desk."""
    length, width, thick = d["peg_length"], d["peg_width"], 0.5
    wood = material("Birch wood", (0.67, 0.40, 0.19), (1.2, 10, 10), 0.006)
    steel = material("Peg spring steel", (0.45, 0.49, 0.52), (30, 30, 30), 0.004, 0.3)
    parts = []
    for jaw in (-1, 1):
        leg = box("Clothes peg leg", (0, 0, 0), (length, thick, width), wood, 0.12)
        leg.matrix_world = Matrix.Translation((0, jaw * thick / 2, 0)) @ Matrix.Rotation(jaw * radians(5), 4, "Z")
        leg.matrix_world @= Matrix.Translation((length / 2, 0, 0))
        parts.append(leg)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.42, depth=width + 0.12, location=(length * 0.42, 0, 0), vertices=48)
    spring = bpy.context.object
    spring.name = "Clothes peg spring"
    spring.data.materials.append(steel)
    parts.append(spring)
    bpy.context.view_layer.update()
    slope = asin((height - width / 2) / length)
    heading = radians(62 if side > 0 else 128)
    place = Matrix.Translation((side * (face + 0.55), -0.1, height)) @ Matrix.Rotation(heading, 4, "Z")
    for part in parts:
        part.matrix_world = place @ Matrix.Rotation(slope, 4, "Y") @ part.matrix_world


def _tube(name: str, start: float, length: float, ring: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Model one open toilet-roll ring lying on its side, with its axis along the cord.

    Args:
        name: Blender object name.
        start: Position of the first cut end along the cord.
        length: Height of the ring, measured along the cord.
        ring: Outer radius, wall thickness and height of the axis above the desk.
        finish: Material for the roll cardboard.

    Returns:
        The closed tube mesh with outer, inner and both cut-end faces.

    Examples:
        >>> part = _tube("Toilet-roll ring", 0, 2, (2.0, 0.1, 2.0), roll)  # doctest: +SKIP
    """
    radius, wall, centre = ring
    sides = 64
    loops = ((radius, start), (radius, start + length), (radius - wall, start + length), (radius - wall, start))
    vertices = [
        (x, r * cos(2 * pi * i / sides), centre + r * sin(2 * pi * i / sides)) for r, x in loops for i in range(sides)
    ]
    faces: list[tuple[int, int, int, int]] = []
    for loop in range(len(loops)):
        first, second = loop * sides, (loop + 1) % len(loops) * sides
        faces.extend((first + i, first + (i + 1) % sides, second + (i + 1) % sides, second + i) for i in range(sides))
    return mesh_object(name, vertices, faces, finish)


def _roll_supply(d: dict) -> tuple[int, int]:
    """Count the rings one roll gives and the rolls the six drum vertebrae need.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Rings cut from one roll and the number of rolls for all vertebrae.

    Raises:
        ValueError: If a roll gives fewer than three rings of the marked height.

    Examples:
        >>> _roll_supply({"roll_length": 10, "ring_height": 2, "cards": 6})
        (5, 2)
    """
    per_roll = floor(d["roll_length"] / d["ring_height"] + 1e-9)
    if per_roll < 3:
        raise ValueError("Each roll must give at least three rings of the marked height")
    return per_roll, ceil(d["cards"] / per_roll)


def _rim_tilt(radius: float, foam_half: float, gap: float) -> float:
    """Return the tilt in degrees at which two facing rims touch if the foam keeps its shape.

    One face turns about the inner edge of the foam. Its rim lies radius - foam_half beyond that edge and
    touches the facing plate after it has swung through the foam thickness.

    Args:
        radius: Distance from the cord to the rim on the inside of the bend.
        foam_half: Distance from the cord to the inner edge of the foam.
        gap: Foam thickness between the two faces.

    Returns:
        Tilt of one joint in degrees, or 90 if the rim can never reach the facing plate.

    Examples:
        >>> round(_rim_tilt(2.0, 1.0, 0.8), 1)
        53.1
    """
    reach = radius - foam_half
    return 90.0 if gap >= reach else degrees(asin(gap / reach))


def _drum_stack(d: dict, inserts: list, diameter: float, finishes: tuple) -> tuple[float, list]:
    """Thread six closed drums and the chosen foam inserts in a straight row and measure every layer.

    Each drum is a lid, a toilet-roll ring and a second lid. A foam insert follows the drums listed in inserts.

    Args:
        d: Lab dimensions in centimetres.
        inserts: Drum numbers that are followed by a foam insert.
        diameter: Outer roll diameter, which is also the diameter of the traced lids.
        finishes: Materials for the roll, the lids and the foam.

    Returns:
        Stack length in centimetres and all parts, first lid first.

    Raises:
        ValueError: If a layer does not abut its neighbour or misses its size.

    Examples:
        >>> length, parts = _drum_stack(d, [3], 4, (roll, cream, foam))  # doctest: +SKIP
    """
    roll, cream, foam = finishes
    centre, hole = diameter / 2, d["hole_radius"]
    lid, ring = d["lid_thickness"], d["ring_height"]
    length = d["cards"] * (ring + 2 * lid) + len(inserts) * d["foam_thickness"]
    start, parts = -length / 2, []
    for index in range(1, d["cards"] + 1):
        front = _piece("Drum lid", start, lid, diameter, centre, hole, cream, round_edge=True)
        start = _measure_piece(front, start, diameter, lid, centre, hole)
        tube = _tube("Toilet-roll ring", start, ring, (diameter / 2, d["roll_wall"], centre), roll)
        (x0, x1), (y0, y1), _ = mesh_bounds(tube)
        check_length("Ring start", x0, start)
        check_length("Ring height", x1 - x0, ring)
        check_length("Ring diameter", y1 - y0, diameter)
        back = _piece("Drum lid", x1, lid, diameter, centre, hole, cream, round_edge=True)
        start = _measure_piece(back, x1, diameter, lid, centre, hole)
        parts += [front, tube, back]
        if index in inserts:
            insert = _piece("Foam insert", start, d["foam_thickness"], d["foam_width"], centre, hole, foam)
            start = _measure_piece(insert, start, d["foam_width"], d["foam_thickness"], centre, hole)
            parts.append(insert)
    check_length("Drum stack length", start + length / 2, length)
    return length, parts


def _drum_spines(d: dict, finishes: tuple) -> None:
    """Check the toilet-roll spine for the narrowest and widest roll, then remove it from the render.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the roll, the lids and the foam.

    Raises:
        ValueError: If a foam insert overhangs a lid or the pegged cord cannot open a gap for an insert.

    Examples:
        >>> _drum_spines(d, (roll, cream, foam))  # doctest: +SKIP
    """
    per_roll, rolls = _roll_supply(d)
    foam_half, gap = d["foam_width"] / 2, d["foam_thickness"]
    # Each peg takes a short length of cord at both ends, and the rest must hold every layer plus one open gap.
    threaded = d["drum_cord"] - 2 * d["end_reserve"]
    for diameter in d["roll_diameters"]:
        # A square insert turned on the cord reaches its corner, so compare the half diagonal with the lid radius.
        margin = diameter / 2 - hypot(foam_half, foam_half)
        if margin < d["min_foam_margin"]:
            raise ValueError("Each foam insert must stay on the lid even when it turns on the cord")
        overlap = check_marking_band(d, diameter)
        lengths = []
        for inserts in d["insert_after"]:
            length, parts = _drum_stack(d, inserts, diameter, finishes)
            lengths.append(length)
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)
        spare = threaded - lengths[-1]
        if spare < d["clip_gap"]:
            raise ValueError("Leave enough cord between the pegs to slide two drums apart and clip in a foam insert")
        print(
            f"Drum spine, {diameter} cm roll: stacks {' / '.join(f'{x:.2f}' for x in lengths)} cm, "
            f"band overlap {overlap:.2f} cm, foam margin {margin:.2f} cm, {spare:.2f} cm threaded cord to spare, "
            f"rim contact after {_rim_tilt(diameter / 2, foam_half, gap):.1f}° per joint with rigid foam"
        )
    print(
        f"Drum supply: {per_roll} rings of {d['ring_height']} cm per {d['roll_length']} cm roll, {rolls} rolls, "
        f"{2 * d['cards']} lids, {d['drum_cord']} cm cord; card squares reach rim contact after "
        f"{_rim_tilt(d['card_width'] / 2, foam_half, gap):.1f}° per joint with rigid foam"
    )


def assemble() -> None:
    """Check the three starting stacks and retain the five-foam assembly for the studio."""
    d = dimensions()
    card_width, foam_width = d["card_width"], d["foam_width"]
    card_thickness, foam_thickness = d["card_thickness"], d["foam_thickness"]
    hole, radius = d["hole_radius"], d["cord_radius"]
    variants = d["insert_after"]
    if variants != [[], [3], [1, 2, 3, 4, 5]] or d["cards"] != 6:
        raise ValueError("Use six card squares and insert foam at none, the centre or every joint")
    if not 0 < radius < hole * cos(pi / 32) < hole < foam_width / 2 < card_width / 2:
        raise ValueError("The cord must clear the bore and the foam must fit inside the card face")
    if min(card_thickness, foam_thickness) <= 0:
        raise ValueError("Each layer needs positive thickness")

    tan = material("Cut kraft cardboard", (0.54, 0.30, 0.12), (31, 31, 24), 0.016)
    foam = material("Coral sponge", (0.82, 0.11, 0.055), (14, 14, 14), 0.06)
    height = card_width / 2
    _check_marking(d)
    for inserts in variants:
        parts = []
        length = d["cards"] * card_thickness + len(inserts) * foam_thickness
        start = -length / 2
        for index in range(1, d["cards"] + 1):
            parts.append(_knob(d, start, tan))
            layers = [("Cardboard vertebra", card_thickness, card_width, tan)]
            if index in inserts:
                layers.append(("Foam insert", foam_thickness, foam_width, foam))
            for name, thickness, width, finish in layers:
                part = _piece(name, start, thickness, width, height, hole, finish)
                parts.append(part)
                start = _measure_piece(part, start, width, thickness, height, hole)
        check_length("Stack length", start + length / 2, length)
        gap = hole * cos(pi / 32) - radius
        print(f"Spine: {len(inserts)} inserts, stack {length:.2f} cm, minimum radial cord clearance {gap:.3f} cm")
        if inserts != variants[-1]:
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)

    _cord(d["cord_length"], length, height, radius)
    # The first peg leaves the rest of the cord for the longest stack, the second peg and an open gap.
    spare = d["cord_length"] - d["peg_tail"] - length - d["peg_width"]
    if spare < d["foam_thickness"] + 1 or not 0 < d["foam_slit"] <= foam_width / 2:
        raise ValueError("Leave cord to open a gap, and end the foam slit at the cord")
    print(f"Pegs: {spare:.2f} cm of cord to spare beyond five inserts and both pegs")
    for side in (-1, 1):
        _peg(d, side, length / 2, height)
    # The optional drum spine shares the foam and the stop rule, so it is measured here and kept out of the opening.
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    cream = material("Cream cereal carton", (0.82, 0.70, 0.49), (22, 22, 22), 0.011)
    _drum_spines(d, (roll, cream, foam))
    desk = material("Blue slate", (0.054, 0.13, 0.23), (20, 20, 20), 0.006, 0.86)
    box("Desk", (0, 0, -0.5), (70, 65, 1), desk, 0)
    light((-5, -12, 16), (0, 0, 1.5), 2600, 10)
    light((10, 5, 10), (0, 0, 1.5), 1150, 9)
