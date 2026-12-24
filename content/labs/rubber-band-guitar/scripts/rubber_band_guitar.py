"""Build the open box guitar and check the three playing spans.

Purpose: Give the lab a dimensioned tabletop scene of the three plucked loops of equal width.
    Also measure the optional tin-can guitar with a twin of band B and a toilet-roll neck.
Scope: Read the box and band dimensions in centimetres from out/geometry.json. Model the bands at rest on a rigid
    box, with one continuous rectangular cross-section loop for each relaxed length.
    The can guitar is checked for the widest and narrowest can allowed by the printed strip and hidden from renders.
Usage: Run make model rubber-band-guitar or make render rubber-band-guitar from the repository root.
Outputs: Populate the Blender scene for the shared studio and report the measured playing spans and clearances.
    Report the stretch, clear span and neck clearance of each modelled can beside the box values.
Failure: Raise if any loop misses the box, overlaps a neighbouring loop or lacks a clear playing span.
    Raise if a can falls outside the strip window, its band is slack or misses the rim, or the neck meets the band.
Used by: The rubber-band-guitar model and render workflow. The scene does not calculate tension, pitch or audibility.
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
    colours = [(0.025, 0.25, 0.69), (0.019, 0.44, 0.26), (0.94, 0.22, 0.065)]
    for label, centre, band_width, colour in zip("ABC", d["band_centres"], d["band_widths"], colours, strict=True):
        rubber = material(f"Matte rubber {label}", colour, (5, 5, 5), 0.004)
        band = _loop(f"Band {label}", centre, band_width, thickness, -length / 2, length / 2, 0, height, rubber)
        near, far = _verify(band, band_width, ends, evaluated_box_bounds(floor), opening, thickness)
        if near <= last_edge:
            raise ValueError("The playing bands must have space between them")
        last_edge = far
        # The letter stands beside its band, on the side nearer the front wall.
        _wall_letter(label, length / 2 + 0.01, centre - 1.1, 0.7, ink)

    _can_guitars(d, 2 * (length + height))

    surface = material("Blue tabletop", (0.19, 0.32, 0.45), (9, 9, 9), 0.013, 0.83)
    box("Table", (0, 0, -1 - thickness), (140, 110, 2), surface, 0.2)
    target = Vector((0, 0, 1.2))
    light((-20, -12, 24), target, 6200, 21)
    light((10, 12, 16), target, 3600, 17)
