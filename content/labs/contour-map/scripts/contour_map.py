"""Build the stack of rounded layers whose traced outlines become a contour map.

Purpose: Give the contour map card a scale model of four equal-thickness cardboard levels faced with graph paper.
Scope: Read centimetres from out/geometry.json and model the same offset between each pair of successive cardboard
    levels. The corners are rounded and the middle of every side stays straight, so that each step can be measured. The
    hill is glued to a board beside its map and a drawn sun. The opening shows only the outermost traced line,
    because the other lines would answer the question. The optional egg-carton hills are
    modelled as square pulp cups: one upside down and one with slit corners and spread walls. A pencil lying on one
    and three cardboard layers marks each contour.
Usage: Run make model contour-map or make lab contour-map from the repository root.
Outputs: Add the stepped hill and its map sheet to the shared scene and report the left and right spacing of each pair.
    Report the contour gaps of both egg-carton hills for the smallest and largest cup, on the hills and as traced
    from above. The egg-carton hills are hidden from the render.
Failure: Raise ValueError if a level fails to touch its support, if a contour step differs from the prescribed spacing
    if the cardboard extends beyond its supporting level or if the map and the finished hill do not fit side by side on
    one board. Raise ValueError if an egg-carton contour misses its wall,
    the gentle gaps are not clearly wider, the pencil cannot reach a contour, or the hills miss the paper or sheet.
Used by: The shared studio entry point during geometry verification and illustrated openings.
"""

from itertools import pairwise
from math import atan2, cos, dist, hypot, isclose, pi, sin, sqrt, tau
from typing import NamedTuple

import bpy
from geometry import mesh_bounds, mesh_object
from studio import box, dimensions, light, material

#: Smallest height between the highest contour and the hilltop, so that the pencil ring lies on a wall.
MIN_TOP_MARGIN = 0.3
#: Each contour gap on the gentle hill must be at least this many times the matching gap on the steep hill.
MIN_GAP_RATIO = 2.0
#: Smallest gentle gap in centimetres that a child can read with a ruler on the traced map.
MIN_READABLE_GAP = 0.5
#: Smallest length in centimetres by which the pencil overhang exceeds the deepest contour inside a hill foot.
MIN_REACH_MARGIN = 0.5
#: Smallest margin in centimetres between the hills and the edge of the paper.
MIN_PAPER_MARGIN = 2.0
#: Smallest clearance in centimetres between the tallest hilltop and the clear sheet resting on books above it.
MIN_SHEET_CLEARANCE = 1.0
#: Smallest distance in centimetres between two neighbouring outlines, also where their corners are rounded.
MIN_LINE_GAP = 0.9
#: Smallest distance in centimetres between the map, the finished hill and the edge of the paper.
MIN_HALF_MARGIN = 0.4
#: Straight pieces in each rounded corner.
ARC_PIECES = 16
#: Corners of a unit square in counter-clockwise order seen from above, starting at the front left.
_CORNERS = ((-1, -1), (1, -1), (1, 1), (-1, 1))


class Hill(NamedTuple):
    """Square hill measured along the middle of each wall, in centimetres.

    Attributes:
        foot: Half-width of the hill where it meets the paper.
        top: Half-width of the flat hilltop.
        height: Height of the hilltop above the paper.
    """

    foot: float
    top: float
    height: float

    def half_width(self, z: float) -> float:
        """Return the half-width of the contour at height z on the straight walls.

        Examples:
            >>> Hill(2.5, 1.5, 3.0).half_width(1.5)
            2.0
        """
        return self.top + (self.foot - self.top) * (1 - z / self.height)


def _egg_hills(cup: list, gentle_top: float) -> tuple[Hill, Hill, float]:
    """Shape one cup upside down and a second, slit at its corners, with its walls spread to a lower top.

    Args:
        cup: Rim width, top width and depth of one pulp cup.
        gentle_top: Height of the spread cup's top above the paper.

    Returns:
        The steep hill, the gentle hill and the width of each corner gap at the foot that cotton wool fills.

    Raises:
        ValueError: If the spread cup would not be lower than the upside-down cup.

    Examples:
        >>> steep, gentle, cotton = _egg_hills([5, 3.4, 3], 2)
        >>> round(gentle.foot, 2), round(cotton, 2)
        (4.07, 2.23)
    """
    rim, top, depth = cup
    if not 0 < gentle_top < depth:
        raise ValueError("Spreading the walls must lower the cup top")
    upright_run = (rim - top) / 2
    spread_run = sqrt(hypot(depth, upright_run) ** 2 - gentle_top**2)
    steep = Hill(rim / 2, top / 2, depth)
    gentle = Hill(top / 2 + spread_run, top / 2, gentle_top)
    return steep, gentle, sqrt(2) * (spread_run - upright_run)


def _gaps(half_widths: list[float]) -> list[float]:
    """Return the distances between successive contours from the foot inwards."""
    return [outer - inner for outer, inner in pairwise(half_widths)]


def _contour_gaps(hill: Hill, heights: list[float], sheet: float | None = None, eye: float = 0) -> list[float]:
    """Measure contour gaps on the hill or, with a sheet height, as traced from an eye above the hill centre.

    Args:
        hill: Hill profile.
        heights: Contour heights in increasing order.
        sheet: Height of the clear tracing sheet, or None to measure on the hill itself.
        eye: Height of the eye above the sheet.

    Returns:
        Gaps between the foot and the first contour and between successive contours.

    Raises:
        ValueError: If a contour lies too close to the hilltop to be drawn on a wall.
    """
    if heights[-1] > hill.height - MIN_TOP_MARGIN:
        raise ValueError(f"The {heights[-1]:.2f} cm contour misses the walls of a {hill.height} cm hill")
    levels = [0.0, *heights]
    widths = [hill.half_width(z) for z in levels]
    if sheet is not None:
        widths = [w * eye / (sheet + eye - z) for w, z in zip(widths, levels, strict=True)]
    return _gaps(widths)


def _steep_mesh(name: str, centre: tuple, cup: list, surface: bpy.types.Material) -> bpy.types.Object:
    """Model an upside-down cup as a square frustum standing on its rim."""
    x, y, z = centre
    rim, top, depth = cup
    vertices = [(x + sx * w / 2, y + sy * w / 2, z + h) for w, h in ((rim, 0), (top, depth)) for sx, sy in _CORNERS]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), *((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4))]
    return mesh_object(name, vertices, faces, surface)


def _spread_mesh(name: str, centre: tuple, hill: Hill, rim: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Model a cup with slit corners: a square top and four rigid walls hinged at its edges and taped at the foot."""
    x, y, z = centre
    vertices = [(x + sx * hill.top, y + sy * hill.top, z + hill.height) for sx, sy in _CORNERS]
    faces = [(0, 1, 2, 3)]
    for side in range(4):
        (ax, ay), (bx, by) = _CORNERS[side], _CORNERS[(side + 1) % 4]
        # The outward normal of this wall and the direction along its bottom edge.
        nx, ny = (ax + bx) / 2, (ay + by) / 2
        tx, ty = (bx - ax) / 2, (by - ay) / 2
        start = len(vertices)
        for s in (1, -1):
            px = x + nx * hill.foot + s * tx * rim / 2
            py = y + ny * hill.foot + s * ty * rim / 2
            vertices.append((px, py, z))
        faces.append((side, (side + 1) % 4, start, start + 1))
    return mesh_object(name, vertices, faces, surface)


def _check_mesh(part: bpy.types.Object, width: float, height: float, base: float) -> None:
    """Compare a hill mesh with its intended foot width and top height."""
    (left, right), _, (bottom, top) = mesh_bounds(part)
    if not (isclose(right - left, width, abs_tol=1e-4) and isclose(bottom, base, abs_tol=1e-4)):
        raise ValueError(f"{part.name} does not stand on the paper with a {width:.2f} cm foot")
    if not isclose(top - bottom, height, abs_tol=1e-4):
        raise ValueError(f"{part.name} is {top - bottom:.3f} cm high instead of {height:.3f} cm")


def _check_layout(data: dict, contours: list[float], steep: Hill, gentle: Hill) -> None:
    """Check pencil reach, paper fit and the clear sheet above the hills.

    The pencil sticks out by the overhang beyond the top layer it lies on. Each lower layer steps out towards the hill
    by up to the widest step of the stacked card hill, so the bottom layer reaches the hill foot first.
    """
    widest_step = max((lower - upper) / 2 + data["offset"] for lower, upper in pairwise(data["levels"]))
    for layers, z in zip(data["gauge_layers"], contours, strict=True):
        reach = data["pencil_overhang"] - (layers - 1) * widest_step
        deepest = max(hill.foot - hill.half_width(z) for hill in (steep, gentle))
        if reach < deepest + MIN_REACH_MARGIN:
            raise ValueError(f"On {layers} layers the pencil reaches {reach:.2f} cm, short of {deepest:.2f} cm")
        print(
            f"Pencil on {layers} layers reaches {reach:.2f} cm past the bottom layer; deepest contour {deepest:.2f} cm"
        )
    paper_width, paper_depth = data["egg_paper"]
    span = 2 * steep.foot + data["hill_clearance"] + 2 * gentle.foot
    if span > paper_width - 2 * MIN_PAPER_MARGIN or 2 * gentle.foot > paper_depth - 2 * MIN_PAPER_MARGIN:
        raise ValueError(f"The two hills need {span:.2f} cm and do not fit the paper")
    if data["sheet_height"] - max(steep.height, gentle.height) < MIN_SHEET_CLEARANCE:
        raise ValueError("The clear sheet must rest above both hilltops")


def _egg_landscape(data: dict) -> None:
    """Check the egg-carton hills for the smallest and largest cup, then hide them from the render.

    Args:
        data: Lab dimensions in centimetres.

    Raises:
        ValueError: If a contour misses a wall, the gentle gaps are not clearly wider than the steep gaps, or the
            hills, pencil and sheet do not fit together.

    Examples:
        >>> _egg_landscape(dimensions())  # doctest: +SKIP
    """
    pulp = material("Grey egg-carton pulp", (0.5, 0.47, 0.42), (40, 40, 2), 0.02)
    contours = [n * data["thickness"] + data["pencil_diameter"] / 2 for n in data["gauge_layers"]]
    for index, cup in enumerate(data["egg_cups"]):
        steep, gentle, cotton = _egg_hills(cup, data["gentle_top"])
        _check_layout(data, contours, steep, gentle)
        on_hill = [_contour_gaps(hill, contours) for hill in (steep, gentle)]
        traced = [_contour_gaps(hill, contours, data["sheet_height"], data["eye_height"]) for hill in (steep, gentle)]
        for steep_gaps, gentle_gaps in (on_hill, traced):
            if any(g < MIN_GAP_RATIO * s or g < MIN_READABLE_GAP for s, g in zip(steep_gaps, gentle_gaps, strict=True)):
                raise ValueError(f"Gentle gaps {gentle_gaps} are not clearly wider than steep gaps {steep_gaps}")
        y = 22 + 10 * index
        span = 2 * steep.foot + data["hill_clearance"] + 2 * gentle.foot
        x = steep.foot - span / 2
        parts = [
            _steep_mesh(f"Steep egg hill {index + 1}", (x, y, 0), cup, pulp),
            _spread_mesh(
                f"Gentle egg hill {index + 1}",
                (x + steep.foot + data["hill_clearance"] + gentle.foot, y, 0),
                gentle,
                cup[0],
                pulp,
            ),
        ]
        _check_mesh(parts[0], cup[0], cup[2], 0)
        _check_mesh(parts[1], 2 * gentle.foot, gentle.height, 0)
        for part in parts:
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Egg hills, cup {cup[0]}/{cup[1]}/{cup[2]} cm: contours at "
            + ", ".join(f"{z:.2f}" for z in contours)
            + " cm; steep gaps "
            + ", ".join(f"{g:.2f}" for g in on_hill[0])
            + " cm; gentle gaps "
            + ", ".join(f"{g:.2f}" for g in on_hill[1])
            + " cm; traced steep "
            + ", ".join(f"{g:.2f}" for g in traced[0])
            + " cm; traced gentle "
            + ", ".join(f"{g:.2f}" for g in traced[1])
            + f" cm; gentle foot {2 * gentle.foot:.2f} cm; cotton gap {cotton:.2f} cm; "
            f"landscape {span:.2f} cm wide"
        )


def _half_chord(half: float, radius: float, offset: float) -> float:
    """Return the half-length of a line drawn across a rounded square at an offset from its centre.

    Examples:
        >>> _half_chord(7, 5, 1), _half_chord(7, 5, 7)
        (7, 2.0)
    """
    into_corner = abs(offset) - (half - radius)
    return half if into_corner <= 0 else half - radius + sqrt(max(radius**2 - into_corner**2, 0))


def _outline(centre: tuple, width: float, radius: float) -> list[tuple[float, float]]:
    """Return the points of a square with rounded corners in counter-clockwise order.

    Examples:
        >>> len(_outline((0, 0), 14, 5))
        68
    """
    points = []
    for quarter, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        x, y = (c + s * (width / 2 - radius) for c, s in zip(centre, (sx, sy), strict=True))
        for step in range(ARC_PIECES + 1):
            angle = (quarter + step / ARC_PIECES) * pi / 2
            points.append((x + radius * cos(angle), y + radius * sin(angle)))
    return points


def _layer(name: str, points: list[tuple], base: float, top: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Raise an outline into one flat layer."""
    count = len(points)
    vertices = [(x, y, z) for z in (base, top) for x, y in points]
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *sides]
    return mesh_object(name, vertices, faces, surface)


def _pencil_line(name: str, points: list[tuple], z: float, width: float, ink: bpy.types.Material) -> None:
    """Draw a closed line on a flat sheet."""
    for (ax, ay), (bx, by) in pairwise([*points, points[0]]):
        length = dist((ax, ay), (bx, by))
        if length > 1e-6:
            part = box(name, ((ax + bx) / 2, (ay + by) / 2, z), (length + width / 2, width, 0.004), ink, 0)
            part.rotation_euler.z = atan2(by - ay, bx - ax)


def _ruling(
    name: str, centre: tuple, size: tuple, top: float, spacing: float, ink: bpy.types.Material, radius: float = 0
) -> None:
    """Rule a horizontal sheet with thin lines at a fixed spacing measured from its front left corner.

    A radius shortens the lines at the rounded corners of a square layer.
    """
    (x, y), (width, depth) = centre, size
    for index in range(1, round(width / spacing + 0.49)):
        offset = index * spacing - width / 2
        reach = 2 * _half_chord(depth / 2, radius, offset) if radius else depth
        box(name, (x + offset, y, top), (0.022, reach, 0.002), ink, 0)
    for index in range(1, round(depth / spacing + 0.49)):
        offset = index * spacing - depth / 2
        reach = 2 * _half_chord(width / 2, radius, offset) if radius else width
        box(name, (x, y + offset, top), (reach, 0.022, 0.002), ink, 0)


def _sun(centre: list, radius: float, ink: bpy.types.Material, z: float) -> None:
    """Draw the sun that names one side of the hill as a pencilled ring with eight rays."""
    x, y = centre
    segments = 32
    for index in range(segments):
        angle = tau * index / segments
        part = box(
            "Drawn sun",
            (x + radius * cos(angle), y + radius * sin(angle), z),
            (0.18, tau * radius / segments + 0.03, 0.004),
            ink,
            0,
        )
        part.rotation_euler.z = angle
    for index in range(8):
        angle = tau * index / 8
        reach = 1.75 * radius
        ray = box(
            "Drawn sun",
            (x + reach * cos(angle), y + reach * sin(angle), z),
            (0.6 * radius, 0.18, 0.004),
            ink,
            0,
        )
        ray.rotation_euler.z = angle


def _check_sheet(data: dict) -> None:
    """Check that the map, the finished hill and the sun fit on one sheet and that all four squares can be cut from
    one."""
    x, y = data["sheet_center"]
    width, depth = data["map_sheet"]
    half = data["levels"][0] / 2
    shift = data["hill_shift"]
    margins = {
        "map to near edge": -half - (y - depth / 2),
        "map to finished hill": shift - 2 * half,
        "finished hill to far edge": y + depth / 2 - shift - half,
        "map to left edge": -half - (x - width / 2),
    }
    if min(margins.values()) < MIN_HALF_MARGIN - 1e-9:
        raise ValueError(f"The map and the finished hill must fit side by side on one sheet: {margins}")
    print("; ".join(f"{name} {gap:.2f} cm" for name, gap in margins.items()))
    reach = data["sun_center"][0] + 2.05 * data["sun_radius"]
    if reach > x + width / 2 or data["sun_center"][0] - 2.05 * data["sun_radius"] < half:
        raise ValueError("The sun must fit between the bottom layer and the edge of the sheet")
    first, second, third, fourth = data["levels"]
    gaps = 3 * data["grid"]
    if first + second + gaps > depth or max(first + fourth, second + third) + gaps > width:
        raise ValueError("The four squares must fit on one sheet with cutting gaps")
    print(f"Four squares fit on one {width} x {depth} cm sheet with {data['grid']} cm gaps")


def _check_outlines(data: dict) -> None:
    """Check that neighbouring outlines stay apart all the way round and keep a straight middle on every side."""
    shapes = [
        _outline((index * data["offset"], 0), width, radius)
        for index, (width, radius) in enumerate(zip(data["levels"], data["corners"], strict=True))
    ]
    for name, (outer, inner) in zip("ABC", pairwise(shapes), strict=True):
        # Many points along the straight sides, so that the smallest distance is not missed between two corners.
        dense = [
            (ax + (bx - ax) * step / 8, ay + (by - ay) * step / 8)
            for (ax, ay), (bx, by) in pairwise([*outer, outer[0]])
            for step in range(8)
        ]
        smallest = min(dist(a, b) for a in dense for b in inner)
        if smallest < MIN_LINE_GAP:
            raise ValueError(f"Lines of pair {name} come within {smallest:.2f} cm")
        print(f"Pair {name}: smallest distance between the two lines {smallest:.2f} cm")
    straight = [width - 2 * radius for width, radius in zip(data["levels"], data["corners"], strict=True)]
    if min(straight) < 2 * data["grid"]:
        raise ValueError("Every side needs a straight middle of at least two small squares")
    print("Straight middle of each side: " + ", ".join(f"{length:.0f}" for length in straight) + " cm")


def assemble() -> None:
    """Check level spacing and glue the stack to a board beside its map and the drawn sun."""
    data = dimensions()
    thickness = data["thickness"]
    offset = data["offset"]
    spacing = data["grid"]
    sheet = data["map_sheet"]
    shift = data["hill_shift"]
    paper = material("Ivory graph paper", (0.91, 0.86, 0.72), (64, 64, 64), 0.008)
    line = material("Orange pencil line", (0.6, 0.17, 0.01), (50, 50, 50), 0.003)
    pencil = material("Dark pencil line", (0.05, 0.06, 0.09), (50, 50, 50), 0.003)
    grid = material("Blue grid", (0.22, 0.42, 0.58), (50, 50, 50), 0)
    table = material("Petrol desk", (0.034, 0.19, 0.24), (8, 8, 8), 0.008)
    cardboard = material("Brown cardboard", (0.4, 0.19, 0.07), (30, 30, 1.8), 0.022)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    # The second board carries the map sheet; the glued paper is thinner than the drawing tolerance.
    box("Board", (*data["sheet_center"], thickness / 2), (*sheet, thickness), cardboard, 0.014)
    box("Map sheet", (*data["sheet_center"], thickness), (sheet[0] - 0.03, sheet[1] - 0.03, 0.012), paper, 0)
    _ruling("Grid ruling", data["sheet_center"], sheet, thickness + 0.007, spacing, grid)
    _sun(data["sun_center"], data["sun_radius"], line, thickness + 0.009)
    # Only the outermost line is shown: the others would answer the question.
    first = _outline((0, 0), data["levels"][0], data["corners"][0])
    _pencil_line("Traced line 1", first, thickness + 0.009, 0.13, pencil)
    base = thickness
    previous = None
    for index, (width, radius) in enumerate(zip(data["levels"], data["corners"], strict=True)):
        centre = (index * offset, shift)
        bottom = base + index * thickness
        level = _layer(f"Level {index + 1}", _outline(centre, width, radius), bottom, bottom + thickness, cardboard)
        (left, right), (front, back), (bottom, top) = mesh_bounds(level)
        if previous is not None:
            old_left, old_right, old_front, old_back, old_top = previous
            gaps = (left - old_left, old_right - right, front - old_front, old_back - back)
            if any(
                not isclose(actual, expected, abs_tol=0.00001)
                for actual, expected in zip(gaps, (2, 1, 1.5, 1.5), strict=True)
            ):
                raise ValueError(f"Incorrect spacing between levels {index} and {index + 1}: {gaps}")
            if not isclose(bottom, old_top, abs_tol=0.00001):
                raise ValueError("Each cardboard level must touch the one below")
            print(f"Pair {'ABC'[index - 1]}: left {gaps[0]:.1f} cm, right {gaps[1]:.1f} cm, rise {top - bottom:.1f} cm")
        previous = left, right, front, back, top
        # The glued paper is thinner than the drawing tolerance, so it only faces the cardboard.
        face = _outline(centre, width - 0.03, radius)
        _layer(f"Glued paper {index + 1}", face, top - 0.006, top + 0.006, paper)
        _pencil_line("Drawn outline", _outline(centre, width - 0.16, radius), top + 0.009, 0.1, pencil)
        _ruling("Layer ruling", centre, (width - 0.03, width - 0.03), top + 0.007, spacing, grid, radius)
    _check_sheet(data)
    _check_outlines(data)
    _egg_landscape(data)
    light((-20, -14, 32), (0, 0, 0), 14000, 25)
    light((17, 15, 24), (0, 0, 0), 5500, 18)
