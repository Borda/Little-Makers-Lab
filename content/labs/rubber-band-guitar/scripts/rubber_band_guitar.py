"""Build the box guitar on its guitar-shaped card and check the three playing spans.

Purpose: Give the lab a dimensioned tabletop scene of the three plucked loops of equal width.
    Also measure the optional tin-can guitar with a twin of band B and a toilet-roll neck.
Scope: Read the box and band dimensions in centimetres from out/geometry.json. Model the bands at rest on a rigid
    box, with one continuous rectangular cross-section loop for each relaxed length.
    The card body, neck and head lie under the box, so the check proves that no band wraps round them.
    The can guitar is checked for the widest and narrowest can allowed by the printed strip and hidden from renders.
Usage: Run make model rubber-band-guitar or make render rubber-band-guitar from the repository root.
Outputs: Populate the Blender scene for the shared studio and report the measured playing spans and clearances.
    Report the stretch, clear span and neck clearance of each modelled can beside the box values.
Failure: Raise if any loop misses the box, overlaps a neighbouring loop or lacks a clear playing span.
    Raise if a band wraps round the guitar card, the box or tape misses the body or the neck strip misses its root.
    Raise if a can falls outside the strip window, its band is slack or misses the rim, or the neck meets the band.
Used by: The rubber-band-guitar model and render workflow. The scene does not calculate tension, pitch,
    audibility or the strength of the glued neck.
"""

from collections.abc import Callable
from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from geometry import evaluated_box_bounds, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Smallest gap between the band and the toilet-roll neck, so the neck never touches the vibrating loop.
MIN_NECK_GAP = 1.0
#: Smallest part of the strip left past the window, so the child can hold the end beyond the far rim.
MIN_STRIP_SPARE = 1.0
#: Largest stretch of a loop, so an adult fits it without effort.
MAX_STRETCH = 0.35
#: Smallest difference in stretch between neighbouring loops, so the notes differ clearly.
MIN_STRETCH_STEP = 0.05
#: Shortest overlap of the neck strip on the body, so the strip braces the root of the neck.
MIN_ROOT_OVERLAP = 2.5
#: Smallest margin of card beside the box, so the tape has a surface to hold.
MIN_TAPE_CARD = 1.5
#: Segments round each modelled tube.
SIDES = 64


def _loop(name, centre, width, thickness, left, right, bottom, top, rubber):
    """Wrap a continuous flat strip over the two ends and beneath the carton."""
    inner = [(left, bottom), (right, bottom), (right, top), (left, top)]
    outer = [
        (left - thickness, bottom - thickness),
        (right + thickness, bottom - thickness),
        (right + thickness, top + thickness),
        (left - thickness, top + thickness),
    ]
    vertices = [(x, y, z) for y in (centre - width / 2, centre + width / 2) for x, z in outer + inner]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        # Close the inner and outer walls and both edges of the ribbon.
        faces.extend(
            [
                (i, i + 8, j + 8, j),
                (i + 4, j + 4, j + 12, i + 12),
                (i, j, j + 4, i + 4),
                (i + 8, i + 12, j + 12, j + 8),
            ]
        )
    mesh = bpy.data.meshes.new(f"{name} mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    band = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(band)
    band.data.materials.append(rubber)
    return band


def _verify(band, width, ends, floor, opening, thickness):
    """Check both rim contacts and the uninterrupted top span between them."""
    left, right = ends
    y0, y1 = opening
    (start, end), (near, far), (bottom, top) = evaluated_box_bounds(band)
    height = left[2][1]
    if not y0 < near < far < y1:
        raise ValueError(f"{band.name} meets a long wall")
    for actual, expected in (
        (start + thickness, left[0][0]),
        (end - thickness, right[0][1]),
        (bottom + thickness, floor[2][0]),
        (top - thickness, height),
        (top - thickness, right[2][1]),
        (far - near, width),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{band.name} measures {actual:g} cm, expected {expected:g} cm")
    span = right[0][0] - left[0][1]
    clearance = height - floor[2][1]
    if min(span, clearance) <= 0:
        raise ValueError(f"{band.name} needs a clear playing span")
    print(f"{band.name} fits: width {far - near:.2f} cm, clear span {span:.2f} cm, floor gap {clearance:.2f} cm")
    return near, far


def _revolve(name: str, profile: list[tuple[float, float]], surface, *, closed: bool) -> bpy.types.Object:
    """Spin a radius and height profile round the local vertical axis.

    Args:
        name: Blender object name.
        profile: Points as (radius, height) in centimetres. A point with radius 0 becomes one pole.
        surface: Material for the part.
        closed: Join the last profile point back to the first, as for a tube wall.

    Returns:
        The mesh object, centred on its local axis.

    Examples:
        >>> tube = _revolve("Roll", [(2.5, 0), (2.5, 10), (2.4, 10), (2.4, 0)], card, closed=True)  # doctest: +SKIP
    """
    vertices: list[tuple[float, float, float]] = []
    starts: list[int] = []
    for radius, height in profile:
        starts.append(len(vertices))
        if radius == 0:
            vertices.append((0.0, 0.0, height))
        else:
            vertices.extend(
                (radius * cos(2 * pi * i / SIDES), radius * sin(2 * pi * i / SIDES), height) for i in range(SIDES)
            )
    faces: list[tuple[int, ...]] = []
    for k in range(len(profile) if closed else len(profile) - 1):
        a, b = k, (k + 1) % len(profile)
        for i in range(SIDES):
            j = (i + 1) % SIDES
            if profile[a][0] == 0:
                faces.append((starts[a], starts[b] + j, starts[b] + i))
            elif profile[b][0] == 0:
                faces.append((starts[a] + i, starts[a] + j, starts[b]))
            else:
                faces.append((starts[a] + i, starts[a] + j, starts[b] + j, starts[b] + i))
    return mesh_object(name, vertices, faces, surface)


def _check_window(d: dict, box_half_path: float) -> tuple[float, float]:
    """Check that the printed strip window holds the box and that the modelled cans mark both ends.

    Args:
        d: Lab dimensions in centimetres.
        box_half_path: Box length plus height, the box's share of the band path.

    Returns:
        The lowest and highest allowed can diameter plus height.

    Raises:
        ValueError: If the box falls outside the window, the strip is too short or a modelled can misses an end.

    Examples:
        >>> _check_window({"can_window": [13.5, 14.5], "gauge_strip": [16, 2], "can_sizes": [[8.5, 5], [6.5, 8]]}, 14.4)
        (13.5, 14.5)
    """
    low, high = d["can_window"]
    if not low <= box_half_path <= high:
        raise ValueError("The strip window must include the box, so the can stretches the band about as much")
    if d["gauge_strip"][0] - high < MIN_STRIP_SPARE:
        raise ValueError("The printed strip must reach past the window")
    sums = sorted(diameter + height for diameter, height in d["can_sizes"])
    if not (isclose(sums[0], low, abs_tol=1e-5) and isclose(sums[-1], high, abs_tol=1e-5)):
        raise ValueError("Model one can at each end of the strip window")
    return low, high


def _can_parts(d: dict, centre: tuple[float, float], size: list[float], finish: Callable[[str], object]) -> tuple:
    """Build one upright open can with its taped rim and a toilet-roll neck lying against it.

    Args:
        d: Lab dimensions in centimetres.
        centre: Plan position of the can axis.
        size: Outer can diameter and height.
        finish: Look up a shared material by part name.

    Returns:
        The can, the rim tape and the neck objects.

    Examples:
        >>> parts = _can_parts(d, (30, 0), [8.5, 5], finishes.get)  # doctest: +SKIP
    """
    cx, cy = centre
    radius, height = size[0] / 2, size[1]
    wall, (tape, reach) = d["can_wall"], d["rim_tape"]
    can = _revolve(
        "Can body",
        [(0, 0), (radius, 0), (radius, height), (radius - wall, height), (radius - wall, wall), (0, wall)],
        finish("can"),
        closed=False,
    )
    rim = _revolve(
        "Rim tape",
        [
            (radius + tape, height - reach),
            (radius + tape, height + tape),
            (radius - wall - tape, height + tape),
            (radius - wall - tape, height - reach),
        ],
        finish("tape"),
        closed=True,
    )
    for part in (can, rim):
        part.location = (cx, cy, 0)
    roll = d["roll_diameters"][0 if size[1] > size[0] else -1] / 2
    neck = _revolve(
        "Toilet-roll neck",
        [(roll, 0), (roll, d["roll_length"]), (roll - d["roll_wall"], d["roll_length"]), (roll - d["roll_wall"], 0)],
        finish("roll"),
        closed=True,
    )
    # Turn the roll's axis to point away from the can along -y, resting on the table with its end on the wall.
    neck.rotation_euler = (pi / 2, 0, 0)
    neck.location = (cx, cy - radius, roll - d["band_thickness"])
    bpy.context.view_layer.update()
    return can, rim, neck


def _check_can(d: dict, size: list[float], parts: tuple, band: bpy.types.Object, box_path: float) -> None:
    """Measure the band, opening and neck of one can guitar and compare the stretch with the box.

    Args:
        d: Lab dimensions in centimetres.
        size: Outer can diameter and height.
        parts: The can, rim tape and neck from _can_parts.
        band: The twin of band B looped over the opening and under the base.
        box_path: Inner path of a box band in centimetres.

    Raises:
        ValueError: If the band is slack, misses the taped rim or the neck rests off the table or near the band.

    Examples:
        >>> _check_can(d, [8.5, 5], parts, band, 28.8)  # doctest: +SKIP
    """
    can, rim, neck = parts
    thickness, loop = d["band_thickness"], 2 * d["relaxed_flat_lengths"][1]
    (rim_left, rim_right), _, (_, rim_top) = mesh_bounds(rim)
    (start, end), (near, far), (bottom, top) = mesh_bounds(band)
    _, (can_wall, _), (can_floor, _) = mesh_bounds(can)
    for actual, expected in ((start + thickness, rim_left), (end - thickness, rim_right), (top - thickness, rim_top)):
        if not isclose(actual, expected, abs_tol=1e-4):
            raise ValueError(f"{band.name} measures {actual:g} cm, expected {expected:g} cm at the taped rim")
    if not isclose(bottom + thickness, can_floor, abs_tol=1e-4):
        raise ValueError(f"{band.name} must pass under the can base")
    path = 2 * ((rim_right - rim_left) + (rim_top - can_floor))
    if path <= loop:
        raise ValueError(f"{band.name} would hang slack on a {size[0]:g} × {size[1]:g} cm can")
    tape, wall = d["rim_tape"][0], d["can_wall"]
    span = size[0] - 2 * (wall + tape)
    depth = rim_top - wall
    (neck_left, neck_right), (_, neck_end), (neck_bottom, neck_top) = mesh_bounds(neck)
    if not isclose(neck_end, can_wall, abs_tol=1e-4) or not isclose(neck_bottom, -thickness, abs_tol=1e-4):
        raise ValueError("The neck must lie on the table with its end against the can wall")
    gap = near - neck_end
    if gap < MIN_NECK_GAP:
        raise ValueError(f"The neck comes within {gap:.2f} cm of the band")
    if neck_top >= rim_top:
        raise ValueError("The neck must stay below the taped rim, clear of the playing hand")
    print(
        f"Can {size[0]:g} x {size[1]:g} cm fits: diameter plus height {sum(size):.1f} cm, "
        f"stretch {path / loop - 1:.1%} (box {box_path / loop - 1:.1%}), clear span {span:.2f} cm, "
        f"depth under band {depth:.2f} cm, neck {neck_right - neck_left:.1f} cm across, "
        f"neck top {neck_top:.2f} cm under rim {rim_top:.2f} cm, gap to band {gap:.2f} cm, "
        f"band width {far - near:.2f} cm"
    )


def _can_guitars(d: dict, box_path: float) -> None:
    """Build the optional can guitar at both ends of the strip window and hide it from renders.

    Args:
        d: Lab dimensions in centimetres.
        box_path: Inner path of a box band in centimetres.

    Raises:
        ValueError: From the window or fit checks.

    Examples:
        >>> _can_guitars(dimensions(), 28.8)  # doctest: +SKIP
    """
    _check_window(d, box_path / 2)
    finishes = {
        "can": material("Tinplate", (0.62, 0.64, 0.66), (40, 40, 40), 0.002, 0.35),
        "tape": material("Yellow tape", (1.0, 0.85, 0.22), (5, 5, 5), 0.001, 0.5),
        "roll": material("Toilet-roll card", (0.79, 0.65, 0.48), (18, 19, 37), 0.012),
    }
    twin = d["band_widths"][1]
    rubber = material("Matte rubber twin B", (0.019, 0.44, 0.26), (5, 5, 5), 0.004)
    for index, size in enumerate(d["can_sizes"]):
        centre = (30 + 20 * index, 0)
        parts = _can_parts(d, centre, size, finishes.__getitem__)
        rim_reach = size[0] / 2 + d["rim_tape"][0]
        band = _loop(
            f"Can band {index + 1}",
            centre[1],
            twin,
            d["band_thickness"],
            centre[0] - rim_reach,
            centre[0] + rim_reach,
            0,
            size[1] + d["rim_tape"][0],
            rubber,
        )
        bpy.context.view_layer.update()
        _check_can(d, size, parts, band, box_path)
        # Keep the opening render and the card's measurements to the box guitar.
        for part in (*parts, band):
            part.hide_render = True
            part.hide_set(True)


def _check_stretch(d: dict) -> None:
    """Check that the box stretches every loop, and each shorter loop clearly more than the next.

    Args:
        d: Lab dimensions in centimetres.

    Raises:
        ValueError: If a loop is slack, overstretched or stretched about as much as its neighbour.

    Examples:
        >>> _check_stretch({"length": 12, "height": 2.4, "relaxed_flat_lengths": [11, 12, 13]})
        Band A: 11 cm flat, stretched by 31%
        Band B: 12 cm flat, stretched by 20%
        Band C: 13 cm flat, stretched by 11%
    """
    stretches = [(d["length"] + d["height"]) / flat - 1 for flat in d["relaxed_flat_lengths"]]
    if min(stretches) <= 0:
        raise ValueError("Every loop must be shorter than the wrap path")
    if max(stretches) > MAX_STRETCH:
        raise ValueError("A loop is stretched too far for the card's slight stretch")
    if any(tight - loose < MIN_STRETCH_STEP for tight, loose in pairwise(stretches)):
        raise ValueError("Neighbouring loops need clearly different stretch")
    for label, flat, stretch in zip("ABC", d["relaxed_flat_lengths"], stretches, strict=True):
        print(f"Band {label}: {flat:g} cm flat, stretched by {stretch:.0%}")


def _body_side(d: dict) -> list[tuple[float, float]]:
    """Trace one long side of the guitar body from the neck root to the far end.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Points with a rounded corner at each end and a shallow waist between them.

    Examples:
        >>> _body_side(dimensions())[0]  # doctest: +SKIP
        (-9.5, 5.5)
    """
    g = d["guitar"]
    end = d["length"] / 2 + g["end_margin"]
    root, half, r = end - g["body_length"], g["card"][1] / 2, g["corner"]
    reach, depth, mid = g["waist"][0] / 2, g["waist"][1], (end + root) / 2
    turns = [pi / 2 * i / 8 for i in range(9)]
    points = [(root + r - r * cos(a), half - r + r * sin(a)) for a in turns]
    for i in range(21):
        x = mid - reach + 2 * reach * i / 20
        points.append((x, half - depth * (1 + cos(pi * (x - mid) / reach)) / 2))
    return points + [(end - r + r * sin(a), half - r + r * cos(a)) for a in turns]


def _slab(name: str, outline: list[tuple[float, float]], bottom: float, top: float, surface) -> bpy.types.Object:
    """Raise a flat outline to a sheet of card between two heights.

    Args:
        name: Blender object name.
        outline: Closed outline in plan, without a repeated last point.
        bottom: Height of the lower face.
        top: Height of the upper face.
        surface: Material for the part.

    Returns:
        The mesh object.

    Examples:
        >>> _slab("Head", [(0, 0), (5, 0), (5, 8), (0, 8)], 0, 0.3, card)  # doctest: +SKIP
    """
    count = len(outline)
    vertices = [(x, y, z) for z in (bottom, top) for x, y in outline]
    walls = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, vertices, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *walls], surface)


def _guitar_card(d: dict, bands: list, card: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Lay the guitar-shaped card under the finished box and check that it carries no band.

    Args:
        d: Lab dimensions in centimetres.
        bands: The three fitted loops.
        card: Material of the corrugated card.
        tape: Material of the tape.

    Raises:
        ValueError: If a band reaches the card, the parts do not come from one sheet or a joint misses its support.

    Examples:
        >>> _guitar_card(dimensions(), bands, card, tape)  # doctest: +SKIP
    """
    g = d["guitar"]
    (long, wide), thick, neck = g["card"], g["thickness"], g["neck_width"] / 2
    end = d["length"] / 2 + g["end_margin"]
    root, tip, top = end - g["body_length"], end - long, -d["band_thickness"]
    side = _body_side(d)
    outline = [(root, -neck), (tip, -neck), (tip, neck), (root, neck), *side]
    outline += [(x, -y) for x, y in reversed(side)]
    plate = _slab("Guitar card", outline, top - thick, top, card)
    start = root + g["strip_on_body"]
    stop = start - g["strip"][0]
    strip = _slab("Neck strip", [(stop, -neck), (start, -neck), (start, neck), (stop, neck)], top, top + thick, card)
    along, across = g["head"]
    head = _slab(
        "Guitar head",
        [(stop - along, -across / 2), (stop, -across / 2), (stop, across / 2), (stop - along, across / 2)],
        top,
        top + thick,
        card,
    )
    if not (isclose(g["strip"][0], long - g["body_length"]) and isclose(g["strip"][1], wide / 2 - neck)):
        raise ValueError("The neck strip must be one whole offcut")
    if along > g["strip"][1] or across > g["strip"][0]:
        raise ValueError("The head must fit the other offcut")
    _, _, (_, card_top) = mesh_bounds(plate)
    for band in bands:
        (band_start, _), _, (band_low, _) = evaluated_box_bounds(band)
        if band_low < card_top - 1e-5:
            raise ValueError(f"{band.name} wraps round the guitar card")
        if mesh_bounds(strip)[0][1] >= band_start:
            raise ValueError(f"{band.name} touches the neck strip")
    if g["strip_on_body"] < MIN_ROOT_OVERLAP:
        raise ValueError("The neck strip must brace the root of the neck")
    head_glued = stop - tip
    if head_glued < MIN_ROOT_OVERLAP:
        raise ValueError("The head needs more glued card under it")
    tape_wide, up, out = g["tape"]
    y0 = d["width"] / 2
    for centre in g["tape_centres"]:
        margin = min(y for x, y in side if abs(x - centre) <= tape_wide / 2 + 0.5) - y0
        if margin < max(MIN_TAPE_CARD, out):
            raise ValueError("The tape needs card beside the box")
        for sign in (-1, 1):
            box("Wall tape", (centre, sign * (y0 + 0.01), (top + up) / 2), (tape_wide, 0.02, up - top), tape, 0.005)
            box("Card tape", (centre, sign * (y0 + out / 2), top + 0.01), (tape_wide, out, 0.02), tape, 0.005)
    waist = min(y for _, y in side) - y0
    if waist <= 0:
        raise ValueError("The box must stay on the body at the waist")
    print(
        f"Guitar card fits: {end - (stop - along):.1f} cm long, box margin {waist:.1f} cm at the waist, "
        f"strip on body {g['strip_on_body']:.1f} cm, strip to band {-d['length'] / 2 - d['band_thickness'] - start:.2f} cm, "
        f"head glued along {head_glued:.1f} cm, neck {2 * thick:.1f} cm thick, bands rest {top - card_top:.2f} cm above it"
    )
    if mesh_bounds(head)[0][1] > mesh_bounds(strip)[0][0] + 1e-5:
        raise ValueError("The head must not overlap the neck strip")


def _wall_letter(label: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Write one pencil letter on the outer face of the right end wall."""
    curve = bpy.data.curves.new(f"Letter {label}", type="FONT")
    curve.body, curve.size, curve.align_x = label, 1.3, "CENTER"
    curve.offset = 0.02
    curve.materials.append(ink)
    letter = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(letter)
    letter.location = (x, y, z)
    letter.rotation_euler = (pi / 2, 0, pi / 2)


def assemble() -> None:
    """Build the carton, fit each band and light the finished guitar."""
    d = dimensions()
    length, width, height, wall = (d[key] for key in ("length", "width", "height", "wall"))
    thickness = d["band_thickness"]
    cardboard = material("Brown kraft carton", (0.63, 0.32, 0.13), (18, 19, 37), 0.016)
    floor = box("Carton base", (0, 0, wall / 2), (length, width, wall), cardboard, 0.025)
    walls = [
        box(
            "End rim",
            (sign * (length - wall) / 2, 0, (height + wall) / 2),
            (wall, width, height - wall),
            cardboard,
            0.024,
        )
        for sign in (-1, 1)
    ]
    sides = [
        box(
            "Side rim",
            (0, sign * (width - wall) / 2, (height + wall) / 2),
            (length - 2 * wall, wall, height - wall),
            cardboard,
            0.024,
        )
        for sign in (-1, 1)
    ]
    _check_stretch(d)
    ends = tuple(map(evaluated_box_bounds, walls))
    opening = (evaluated_box_bounds(sides[0])[1][1], evaluated_box_bounds(sides[1])[1][0])
    last_edge = opening[0]
    ink = material("Pencil letters", (0.02, 0.05, 0.09), (5, 5, 5), 0, finish="paper")
    bands = []
    colours = [(0.025, 0.25, 0.69), (0.019, 0.44, 0.26), (0.94, 0.22, 0.065)]
    for label, centre, band_width, colour in zip("ABC", d["band_centres"], d["band_widths"], colours, strict=True):
        rubber = material(f"Matte rubber {label}", colour, (5, 5, 5), 0.004)
        band = _loop(f"Band {label}", centre, band_width, thickness, -length / 2, length / 2, 0, height, rubber)
        bands.append(band)
        near, far = _verify(band, band_width, ends, evaluated_box_bounds(floor), opening, thickness)
        if near <= last_edge:
            raise ValueError("The playing bands must have space between them")
        last_edge = far
        # The letter stands beside its band, on the side nearer the front wall.
        _wall_letter(label, length / 2 + 0.01, centre - 1.1, 0.7, ink)

    kraft = material("Corrugated guitar card", (0.72, 0.43, 0.2), (18, 19, 37), 0.012)
    _guitar_card(d, bands, kraft, material("Yellow wall tape", (1.0, 0.85, 0.22), (5, 5, 5), 0.001, 0.5))
    _can_guitars(d, 2 * (length + height))

    surface = material("Blue tabletop", (0.19, 0.32, 0.45), (9, 9, 9), 0.013, 0.83)
    box("Table", (0, 0, -1 - thickness - d["guitar"]["thickness"]), (140, 110, 2), surface, 0.2)
    target = Vector((0, 0, 1.2))
    light((-20, -12, 24), target, 6200, 21)
    light((10, 12, 16), target, 3600, 17)
