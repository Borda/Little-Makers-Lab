"""Build a triangular mirrored tube with a sealed colour pouch and card viewer.

Purpose: Check the assembled kaleidoscope and provide an editable opening view.
    Also measure the optional toilet-roll kaleidoscope with one 30°, 60° and 90° mirror prism.
Scope: Centimetre measurements come from out/geometry.json. The mirror walls have finite thickness. The static scene checks fit, orientation and clearance without measuring reflection counts or predicting how the pieces tumble.
    The roll version is checked for the narrowest and widest roll, one and two rolls long, and hidden from the render.
Usage: Run make model mirror-kaleidoscope or make render mirror-kaleidoscope at the repository root.
Outputs: Link the tube, viewer, pouch, coloured pieces and studio props into the Blender scene.
    Report the roll prism's corners, eyehole margin, roll clearance and film use.
Failure: Dimensions that leave gaps, obscure the viewing hole or exceed the chamber raise errors before the scene is saved.
    Raise ValueError if a roll prism corner misses its angle, the prism jams in a roll or the eyehole reaches a mirror.
Used by: The shared Blender studio and standalone kaleidoscope PDF builds.
"""

from itertools import product
from math import acos, cos, degrees, dist, hypot, isclose, pi, sin, sqrt

import bpy
from geometry import check_length, mesh_extent, mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

#: Smallest gap left between the prism's taped corners and the roll so the prism slides in without forcing.
MIN_ROLL_CLEARANCE = 0.05
#: Smallest card rim between the eyehole and every mirror face so the eye sees all three faces.
MIN_HOLE_MARGIN = 0.15
#: Largest difference in degrees between a corner made from the printed strip widths and its target angle.
CORNER_TOLERANCE = 1.0
#: Points on each modelled roll circle.
CIRCLE_POINTS = 64


def _shell(name, start, end, outer, inner, finish, lining):
    """Join end rings into a closed shell, with a separate material for the visible lining."""
    count = len(outer)
    vertices = [(x, y, z) for x in (start, end) for ring in (outer, inner) for y, z in ring]
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, j + 2 * count, i + 2 * count),
                (i + count, i + 3 * count, j + 3 * count, j + count),
                (i, i + count, j + count, j),
                (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    obj.data.materials.append(lining)
    for index in range(1, len(faces), 4):
        mesh.polygons[index].material_index = 1
    return obj


def _corner_angles(widths: list[float]) -> list[float]:
    """Return the corner angle facing each mirror strip of a folded triangular prism.

    Args:
        widths: Widths of the three mirror strips in centimetres.

    Returns:
        Corner angles in degrees, in the order of the strips they face.

    Raises:
        ValueError: If the three strips cannot close into a triangle.

    Examples:
        >>> [round(angle, 1) for angle in _corner_angles([1.5, 2.6, 3])]
        [30.0, 60.1, 89.9]
    """
    a, b, c = widths
    if 2 * max(widths) >= a + b + c:
        raise ValueError("The three roll strips cannot close into a triangle")
    return [degrees(acos((y * y + z * z - x * x) / (2 * y * z))) for x, y, z in ((a, b, c), (b, c, a), (c, a, b))]


def _prism_section(widths: list[float], wall: float) -> tuple[list, list, float]:
    """Lay out the mirror triangle and its card outline around the incentre, where the eyehole goes.

    Args:
        widths: Widths of the three mirror strips in centimetres.
        wall: Thickness of the card and film behind each mirror face.

    Returns:
        Inner and outer corner positions, each facing the strip of the same index, and the inner inradius.

    Examples:
        >>> inner, outer, radius = _prism_section([3, 4, 5], 0.1)
        >>> round(radius, 3), [tuple(round(v, 3) for v in corner) for corner in inner]
        (1.0, [(1.0, 3.0), (-2.0, -1.0), (1.0, -1.0)])
    """
    a, b, c = widths
    x = (a * a + c * c - b * b) / (2 * a)
    corners = [(x, sqrt(c * c - x * x)), (0.0, 0.0), (a, 0.0)]
    perimeter = a + b + c
    cy = sum(w * corner[0] for w, corner in zip(widths, corners, strict=True)) / perimeter
    cz = sum(w * corner[1] for w, corner in zip(widths, corners, strict=True)) / perimeter
    radius = a * corners[0][1] / perimeter
    inner = [(y - cy, z - cz) for y, z in corners]
    # Card behind each face moves every side outwards by the wall, which scales the triangle about its incentre.
    scale = (radius + wall) / radius
    return inner, [(y * scale, z * scale) for y, z in inner], radius


def _enclosing_circle(points: list) -> tuple[tuple[float, float], float]:
    """Find the smallest circle around a triangle, which sets the narrowest roll it fits.

    Args:
        points: Three corners in centimetres.

    Returns:
        Centre and radius of the circle.

    Examples:
        >>> _enclosing_circle([(0, 0), (4, 0), (0, 3)])
        ((2.0, 1.5), 2.5)
    """
    for i in range(3):
        p, q, other = points[i - 2], points[i - 1], points[i]
        centre = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if dist(centre, other) <= dist(p, q) / 2 + 1e-9:
            return centre, dist(p, q) / 2
    (ay, az), (by, bz), (cy, cz) = points
    scale = 2 * (ay * (bz - cz) + by * (cz - az) + cy * (az - bz))
    uy = ((ay**2 + az**2) * (bz - cz) + (by**2 + bz**2) * (cz - az) + (cy**2 + cz**2) * (az - bz)) / scale
    uz = ((ay**2 + az**2) * (cy - by) + (by**2 + bz**2) * (ay - cy) + (cy**2 + cz**2) * (by - ay)) / scale
    return (uy, uz), dist((uy, uz), points[0])


def _inside(point: tuple, triangle: list) -> bool:
    """Report whether a point lies strictly inside a triangle.

    Examples:
        >>> _inside((0.5, 0.5), [(0, 0), (2, 0), (0, 2)]), _inside((2, 2), [(0, 0), (2, 0), (0, 2)])
        (True, False)
    """
    signs = [
        (b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])
        for a, b in zip(triangle, triangle[1:] + triangle[:1])
    ]
    return all(s > 0 for s in signs) or all(s < 0 for s in signs)


def _roll_fit(d: dict) -> dict:
    """Check the roll prism's corners, eyehole, film use and fit in the narrowest and widest roll.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Section corners about the roll axis, the eyehole centre and the measured margins.

    Raises:
        ValueError: If a corner misses its angle, the eyehole or red shape crowds a mirror,
            the prism jams in a roll, the printed guides miss a roll or the strips exceed the film.

    Examples:
        >>> round(_roll_fit(d)["margin"], 2)  # doctest: +SKIP
        0.2
    """
    widths = d["roll_strips"]
    angles = _corner_angles(widths)
    if any(abs(angle - target) > CORNER_TOLERANCE for angle, target in zip(angles, d["corner_angles"], strict=True)):
        raise ValueError(f"Roll prism corners {angles} miss the printed angles {d['corner_angles']}")
    inner, outer, radius = _prism_section(widths, d["wall"])
    (cy, cz), reach = _enclosing_circle(outer)
    reach += d["tape_allowance"]
    margin = radius - d["hole"] / 2
    if margin < MIN_HOLE_MARGIN or d["piece"] / sqrt(3) >= radius:
        raise ValueError("The eyehole and the red shape must fit inside the roll prism's mirror triangle")
    # The shapes lie in a pocket the size of the prism's end. One pressed against the pocket edge keeps its centre over the mirrors.
    if d["wall"] > d["piece"] / (2 * sqrt(3)):
        raise ValueError("A shape against the edge of the end pocket would hide behind a prism wall")
    clearances = [diameter / 2 - d["roll_wall"] - reach for diameter in d["roll_diameters"]]
    if min(clearances) < MIN_ROLL_CLEARANCE:
        raise ValueError(f"The taped roll prism jams in the narrowest roll: {min(clearances):.3f} cm clearance")
    guides = d["disc_guides"]
    if min(guides) > min(d["roll_diameters"]) or max(guides) < max(d["roll_diameters"]) or min(guides) < 2 * reach:
        raise ValueError("The printed eye-disc circles must span every roll and surround the prism footprint")
    film_length, film_width = d["film_sheet"]
    if sum(widths) > film_width or d["roll_length"] > film_length:
        raise ValueError("The strips for one roll must come from the card route's piece of film")
    return {
        "angles": angles,
        "inner": [(y - cy, z - cz) for y, z in inner],
        "outer": [(y - cy, z - cz) for y, z in outer],
        "eye": (-cy, -cz),
        "margin": margin,
        "pocket_margin": d["piece"] / (2 * sqrt(3)) - d["wall"],
        "clearances": clearances,
        "window": radius * sum(widths) / 2,
    }


def _circle(centre: tuple, radius: float) -> list:
    """Return points round a circle in the tube's cross-section."""
    return [
        (centre[0] + radius * cos(2 * pi * i / CIRCLE_POINTS), centre[1] + radius * sin(2 * pi * i / CIRCLE_POINTS))
        for i in range(CIRCLE_POINTS)
    ]


def _slab(name: str, start: float, end: float, points: list, finish) -> bpy.types.Object:
    """Model a thin triangular layer across the tube axis, such as the end pocket or its paper.

    Examples:
        >>> pocket = _slab("Pocket", 10, 10.25, [(0, 0), (1, 0), (0, 1)], clear)  # doctest: +SKIP
    """
    vertices = [(x, y, z) for x in (start, end) for y, z in points]
    faces = [(0, 2, 1), (3, 4, 5), *((i, (i + 1) % 3, (i + 1) % 3 + 3, i + 3) for i in range(3))]
    return mesh_object(name, vertices, faces, finish)


def _flush_shape(pocket: list, piece: float) -> list:
    """Place a triangular shape flat against one edge of the end pocket, the worst position for seeing it.

    Args:
        pocket: Pocket corners in the cross-section, around the incentre.
        piece: Side of the triangular shape in centimetres.

    Returns:
        The shape's three corners, base against the pocket edge.

    Examples:
        >>> [tuple(round(v, 3) for v in p) for p in _flush_shape([(0, 4), (-3, -1), (3, -1)], 0.6)]
        [(-0.3, -1.0), (0.3, -1.0), (0.0, -0.48)]
    """
    (ay, az), (by, bz) = pocket[1], pocket[2]
    edge = dist(pocket[1], pocket[2])
    ty, tz = (by - ay) / edge, (bz - az) / edge
    ny, nz = -tz, ty
    my, mz = (ay + by) / 2, (az + bz) / 2
    if ny * my + nz * mz > 0:
        ny, nz = -ny, -nz
    inset = piece / (2 * sqrt(3))
    cy, cz = my + (inset + 1e-4) * ny, mz + (inset + 1e-4) * nz
    base = [(cy - inset * ny + sign * piece / 2 * ty, cz - inset * nz + sign * piece / 2 * tz) for sign in (-1, 1)]
    return [*base, (cy + 2 * inset * ny, cz + 2 * inset * nz)]


def _roll_scope(d: dict, fit: dict, size: tuple, axis: tuple, finishes: tuple) -> list:
    """Build one roll kaleidoscope along the x axis, eye end first.

    Args:
        d: Lab dimensions in centimetres.
        fit: Section measurements from the fit check.
        size: Outer roll diameter and the number of rolls taped end to end.
        axis: Position of the roll axis in the cross-section.
        finishes: Materials for the card, mirror, roll, paper, clear bag and red shape.

    Returns:
        Tube, prism, eye disc, end pocket, baking paper and red shape.

    Examples:
        >>> parts = _roll_scope(d, fit, (4, 1), (20, 2), finishes)  # doctest: +SKIP
    """
    card, mirror, roll, paper, clear, red = finishes
    diameter, rolls = size
    length, outer = rolls * d["roll_length"], diameter / 2

    def place(points: list) -> list:
        return [(axis[0] + y, axis[1] + z) for y, z in points]

    eye = place([fit["eye"]])[0]
    tube = _shell(
        "Toilet-roll tube", 0, length, _circle(axis, outer), _circle(axis, outer - d["roll_wall"]), roll, roll
    )
    prism = _shell("Roll mirror prism", 0, length, place(fit["outer"]), place(fit["inner"]), card, mirror)
    disc = _shell("Printed eye disc", -d["paper"], 0, _circle(axis, outer), _circle(eye, d["hole"] / 2), paper, paper)
    # The bag film, the shapes and the baking paper are taped over the prism's far end, so the pocket matches its outline.
    footprint = place(fit["outer"])
    pocket = _slab("Shape pocket of bag film", length, length + d["pouch"], footprint, clear)
    cover = _slab("Baking paper end", length + d["pouch"], length + d["pouch"] + d["paper"], footprint, paper)
    x = length + d["pouch"] / 2
    corners = place(_flush_shape(fit["outer"], d["piece"]))
    shape = mesh_object("Red shape against the pocket edge", [(x, y, z) for y, z in corners], [(0, 1, 2)], red)
    return [tube, prism, disc, pocket, cover, shape]


def _check_scope(d: dict, fit: dict, parts: list, size: tuple, axis: tuple) -> float:
    """Measure one roll kaleidoscope and return the gap between the prism corners and the roll.

    Args:
        d: Lab dimensions in centimetres.
        fit: Section measurements from the fit check.
        parts: Tube, prism, eye disc, end pocket, baking paper and red shape.
        size: Outer roll diameter and the number of rolls.
        axis: Position of the roll axis in the cross-section.

    Returns:
        Smallest radial clearance in centimetres after the tape allowance.

    Raises:
        ValueError: If the prism is not as long as the tube, an end part misses its place,
            the prism touches the roll or a shape at the pocket edge leaves the mirror triangle.

    Examples:
        >>> round(_check_scope(d, fit, parts, (4, 1), (20, 2)), 3)  # doctest: +SKIP
        0.105
    """
    tube, prism, disc, pocket, _, shape = parts
    length = size[1] * d["roll_length"]
    check_length("Roll tube", mesh_extent(tube, 0)[1] - mesh_extent(tube, 0)[0], length)
    check_length("Roll prism", mesh_extent(prism, 0)[1] - mesh_extent(prism, 0)[0], length)
    if not isclose(mesh_extent(disc, 0)[1], 0, abs_tol=1e-5) or not isclose(
        mesh_extent(pocket, 0)[0], length, abs_tol=1e-5
    ):
        raise ValueError("The eye disc must rest on the near rim and the pocket on the prism's far end")
    corners = [(v.co.y - axis[0], v.co.z - axis[1]) for v in prism.data.vertices]
    clearance = size[0] / 2 - d["roll_wall"] - max(hypot(y, z) for y, z in corners) - d["tape_allowance"]
    if clearance < MIN_ROLL_CLEARANCE:
        raise ValueError(f"The roll prism touches a {size[0]} cm roll")
    window = [(axis[0] + y, axis[1] + z) for y, z in fit["inner"]]
    edge = [(axis[0] + y, axis[1] + z) for y, z in fit["outer"]]
    points = [(v.co.y, v.co.z) for v in shape.data.vertices]
    centre = (sum(y for y, _ in points) / 3, sum(z for _, z in points) / 3)
    if not all(_inside(point, edge) for point in points) or not _inside(centre, window):
        raise ValueError("A shape against the pocket edge must stay in the pocket with its centre over the mirrors")
    return clearance


def _rolls(count: int) -> str:
    """Name a tube length by its number of rolls for the model report.

    Examples:
        >>> _rolls(1), _rolls(2)
        ('1 roll', '2 rolls')
    """
    return f"{count} roll" + ("s" if count > 1 else "")


def _roll_kaleidoscope(d: dict, finishes: tuple) -> None:
    """Check the optional roll kaleidoscope in the narrowest and widest roll, then hide it from the render.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the card, mirror, roll, paper, clear bag and red shape.

    Raises:
        ValueError: If any fit, corner, eyehole or film check fails.

    Examples:
        >>> _roll_kaleidoscope(d, finishes)  # doctest: +SKIP
    """
    fit = _roll_fit(d)
    measured = {}
    for i, size in enumerate(product(d["roll_diameters"], d["tube_rolls"])):
        axis = (30 + 8 * i, size[0] / 2)
        parts = _roll_scope(d, fit, size, axis, finishes)
        measured[size] = _check_scope(d, fit, parts, size, axis)
        for part in parts:
            part.hide_render = True
            part.hide_set(True)
    widths = d["roll_strips"]
    print(
        f"Roll prism: strips {'/'.join(f'{w:g}' for w in widths)} cm, corners "
        f"{'/'.join(f'{a:.1f}' for a in fit['angles'])}°, eyehole margin {fit['margin']:.2f} cm, "
        f"eyehole {hypot(*fit['eye']):.2f} cm off the roll axis, "
        f"shape centre {fit['pocket_margin']:.3f} cm inside the mirrors at the pocket edge, "
        f"pocket and paper {d['pouch'] + d['paper']:g} cm beyond the far rim"
    )
    for diameter in d["roll_diameters"]:
        opening = pi * (diameter / 2 - d["roll_wall"]) ** 2
        gaps = ", ".join(f"{_rolls(rolls)} {measured[diameter, rolls]:.3f} cm" for rolls in d["tube_rolls"])
        print(
            f"Roll {diameter:g} cm: corner clearance {gaps}; mirror triangle {fit['window']:.2f} cm² "
            f"covers {100 * fit['window'] / opening:.0f}% of the opening"
        )
    print(
        "Roll film: "
        + ", ".join(f"{_rolls(rolls)} {rolls * d['roll_length']:g} × {sum(widths):g} cm" for rolls in d["tube_rolls"])
        + f"; card route sheet {d['film_sheet'][0]:g} × {d['film_sheet'][1]:g} cm"
    )


def assemble() -> None:
    """Fit the mirror faces, pupil aperture and colour pouch on one tube axis."""
    d = dimensions()
    half = d["length"] / 2
    side, wall = d["side"], d["wall"]
    radius = side / sqrt(3)
    axis = radius / 2 + wall
    angles = [pi / 2 + i * pi * 2 / 3 for i in range(3)]
    inner = [(radius * cos(a), axis + radius * sin(a)) for a in angles]
    outer = [((radius + 2 * wall) * cos(a), axis + (radius + 2 * wall) * sin(a)) for a in angles]
    card = material("Indigo dyed card", (0.25, 0.085, 0.46), (5, 5, 11), 0.015)
    mirror = material("Smooth mirrored foil", (0.86, 0.91, 0.95), (4, 4, 4), 0, 0.045)
    mirror.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    tube = _shell("Folded triangular tube", -half, half, outer, inner, card, mirror)

    # Rays from the centre meet the three straight cap edges. The inner ring leaves the eyehole open.
    directions = [pi / 2 + i * pi / 30 for i in range(60)]
    cap_edge = []
    hole = []
    for a in directions:
        distance = (radius / 2 + wall) / max(cos(a - b - pi / 3) for b in angles)
        cap_edge.append((distance * cos(a), axis + distance * sin(a)))
        hole.append((d["hole"] * cos(a) / 2, axis + d["hole"] * sin(a) / 2))
    cap = _shell("Card viewer cap", half, half + d["cap"], cap_edge, hole, card, card)

    clear = material("Clear food bag", (0.94, 0.98, 1), (12, 12, 12), 0, 0.15)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.46
    pouch_width = 2 * max(y for y, _ in outer) + 0.10
    pouch_height = max(z for _, z in outer) + 0.10
    # Leave a rim for fixing the sealed bag beyond the opening, clear of the mirror faces.
    pouch = [
        box("Sealed clear pouch face", (end - 0.005, 0, pouch_height / 2), (0.01, pouch_width, pouch_height), clear, 0)
        for end in (-half, -half - d["pouch"])
    ]
    pieces = []
    for name, y, colour in (
        ("Red", -0.5, (0.85, 0.02, 0.035)),
        ("Amber", 0, (0.92, 0.45, 0.015)),
        ("Blue", 0.46, (0.02, 0.38, 0.9)),
    ):
        chip = material(f"{name} translucent scrap", colour, (5, 5, 5), 0, 0.2)
        if name == "Red":
            mesh = bpy.data.meshes.new("Red triangle")
            x, size = -half - d["pouch"] / 2, d["piece"]
            mesh.from_pydata([(x, y, wall), (x, y + size, wall), (x, y + size / 3, wall + size)], [], [(0, 1, 2)])
            piece = bpy.data.objects.new("Red triangle", mesh)
            bpy.context.collection.objects.link(piece)
            piece.data.materials.append(chip)
        else:
            piece = box(
                f"{name} scrap",
                (-half - d["pouch"] / 2, y, wall + d["piece"] / 2),
                (0.025, d["piece"], d["piece"]),
                chip,
                0.014,
            )

        pieces.append(piece)

    body = [v.co for v in tube.data.vertices]
    if not isclose(max(v.x for v in body) - min(v.x for v in body), d["length"], abs_tol=0.00001):
        raise ValueError("Tube does not match the length of the card strips")
    if min(pouch[0].dimensions.y - 2 * max(v.y for v in body), pouch[0].dimensions.z - max(v.z for v in body)) <= 0:
        raise ValueError("Pouch must cover the entire optical opening")
    pocket_min = pouch[1].location.x + pouch[1].dimensions.x / 2
    pocket_max = pouch[0].location.x - pouch[0].dimensions.x / 2
    if any(not pocket_min < (part.matrix_world @ v.co).x < pocket_max for part in pieces for v in part.data.vertices):
        raise ValueError("Coloured pieces lie outside the sealed pocket")
    mirror_edges = body[3:6]
    widths = [(a - b).length for a, b in zip(mirror_edges, mirror_edges[1:] + mirror_edges[:1])]
    if any(not isclose(width, side, abs_tol=0.00001) for width in widths):
        raise ValueError(f"Mirror widths differ from the equilateral template: {widths}")
    aperture = cap.data.vertices[60:120]
    if not isclose(max(v.co.y for v in aperture) - min(v.co.y for v in aperture), d["hole"], abs_tol=0.00001):
        raise ValueError("Eyehole does not match the card aperture")
    # Rotating the complete assembly keeps the eyehole on the centreline at every trial pose.
    axis_point = Vector((half, 0, axis))
    pupil = sum((v.co for v in aperture), Vector((0, 0, 0))) / len(aperture)
    for rotation in d["rotations"]:
        turn = Matrix.Rotation(rotation * pi / 180, 3, "X")
        if (turn @ (pupil - axis_point)).length > 0.00001:
            raise ValueError(f"Eyehole leaves the centreline at {rotation} degrees")
    if d["hole"] >= radius or d["piece"] >= radius / 2 or d["pouch"] <= 0.025:
        raise ValueError("Viewing aperture or pouch pieces exceed the available space")
    print(
        f"Kaleidoscope fit: {2 * half:g} cm tube, {side:g} cm mirror faces, {d['hole']:g} cm pupil, turns {d['rotations']}"
    )

    # The optional roll kaleidoscope is a separate build, so it stays out of the opening render.
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    paper = material("White printer paper", (0.92, 0.91, 0.88), (20, 20, 20), 0.004)
    red = material("Red roll scrap", (0.85, 0.02, 0.035), (5, 5, 5), 0, 0.2)
    _roll_kaleidoscope(d, (card, mirror, roll, paper, clear, red))

    background = material("Light oatmeal worktop", (0.66, 0.56, 0.46), (5, 9, 15), 0.008)
    box("Table", (0, 0, -0.3), (65, 55, 0.6), background, 0)
    for position, power, size in [((-8, -8, 15), 3700, 11), ((7, 9, 10), 1700, 9)]:
        light(position, (0, 0, 1), power, size)
