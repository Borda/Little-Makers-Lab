"""Model a dry tabletop well with a pencil axle and a small suspended cup.

Purpose: Check the frame holes, crank sweep and travel for all three start depths.
    Also check the optional drum threaded on the same pencil for the narrowest roll and the widest can.
Scope: Read centimetres from the well geometry and assemble the card walls, captured axle, crank,
    line and cup. Treat the first layer of string as adjacent turns and let the cup hang vertically.
    The line leaves the front of the drum as it does on the pencil, so a wide drum lets the cup hang out of the open front.
    Geometry does not establish available torque, attachment strength, cord friction or run counts.
Usage: Run make model well-winch or make lab well-winch from the repository root.
Outputs: Add the rigid parts, winding line, tabletop and lighting to the studio.
    Report the drum's gaps to the box, the cup clearances and the turns for every start depth.
Failure: Raise ValueError if any of the three positions interferes with the frame or consumes the line.
    Raise ValueError if a drum rubs the box, the cup touches the drum or a wall, or the printed parts misfit.
Used by: The shared Blender studio for model checks and the lab and chapter opening views.
"""

from math import ceil, cos, inf, isclose, pi, sin, sqrt

import bpy
from geometry import mesh_bounds
from mathutils import Vector
from studio import box, dimensions, light, material

#: Line kept for the knot at the cup and the tape on the axle, as in the pencil check.
LINE_SPARE = 4


def _side(name, x, d, axle_y, finish):
    """Build a cardboard side panel around a circular axle hole."""
    vertices = []
    count = 64
    radius = d["hole"] / 2
    z = d["axle_height"]
    # Project each ray to the rectangle and the hole so one strip can connect them.
    for ring_x in (x - d["card"] / 2, x + d["card"] / 2):
        rim, wall = [], []
        for i in range(count):
            angle = 2 * pi * i / count
            dy, dz = cos(angle), sin(angle)
            y_limit = (d["frame_depth"] / 2 - axle_y if dy > 0 else d["frame_depth"] / 2 + axle_y) / max(abs(dy), 1e-8)
            z_limit = (d["frame_height"] - z if dz > 0 else z - d["card"]) / max(abs(dz), 1e-8)
            limit = min(y_limit, z_limit)
            rim.append((ring_x, axle_y + dy * radius, z + dz * radius))
            wall.append((ring_x, axle_y + dy * limit, z + dz * limit))
        vertices.extend(rim + wall)
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, j + count, i + count),
                (i + 2 * count, i + 3 * count, j + 3 * count, j + 2 * count),
                (i, i + 2 * count, j + 2 * count, j),
                (i + count, j + count, j + 3 * count, i + 3 * count),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _tube(name, center, radius, length, finish):
    """Make a round axle or disc square to the open side walls."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=length, location=center, rotation=(0, pi / 2, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _cord(name, points, radius, finish):
    """Follow the barrel, the hanging line or the bucket handle with visible cotton cord."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)


def _bucket(d, y, top):
    """Shape a tapered paper cup with a visible interior and an open top."""
    rim, height = d["cup_diameter"] / 2, d["cup_height"]
    profile = [(rim - 0.45, top - height), (rim, top), (rim - 0.08, top), (rim - 0.53, top - height + 0.13)]
    count = 64
    verts = [
        (r * cos(2 * pi * i / count), y + r * sin(2 * pi * i / count), z) for r, z in profile for i in range(count)
    ]
    faces = [list(reversed(range(count))), list(range(3 * count, 4 * count))]
    for ring in range(0, 3 * count, count):
        for i in range(count):
            a, b = ring + i, ring + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new("Paper bucket")
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new("Paper bucket", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(material("Blue paper cup", (0.03, 0.40, 0.62), (15, 15, 15), 0.012))
    return obj


def _check_fit(d, sides, axle, crank, bucket, barrel_y):
    """Check built mesh bounds and use the measured cup height for every start depth."""
    graph = bpy.context.evaluated_depsgraph_get()

    def extent(obj, axis):
        """Measure world extents of the evaluated geometry on one axis."""
        obj = obj.evaluated_get(graph)
        values = [(obj.matrix_world @ Vector(vertex))[axis] for vertex in obj.bound_box]
        return min(values), max(values)

    limits = [extent(obj, 0) for obj in sides]
    left, right = extent(axle, 0)
    if left >= limits[0][0] or right <= limits[1][1] or extent(crank, 0)[0] <= limits[1][1]:
        raise ValueError("Both walls must support the axle without stopping crank rotation")
    low, high = extent(axle, 2)
    for side in sides:
        # The first ring of each panel stores the hole vertices.
        hole_radius = min(
            sqrt((v.co.y - barrel_y) ** 2 + (v.co.z - d["axle_height"]) ** 2) for v in side.data.vertices[:64]
        )
        if (high - low) / 2 >= hole_radius:
            raise ValueError("Axle needs clearance in its holes")
    cy, top = extent(bucket, 1), extent(bucket, 2)
    if max(abs(i) for i in cy) >= d["frame_depth"] / 2 - d["card"]:
        raise ValueError("Bucket must clear the box at front and rear")
    height = top[1] - top[0]
    if not isclose(height, d["cup_height"], abs_tol=0.001):
        raise ValueError("Cup height differs from the measured plan")
    lift_radius = (d["axle_diameter"] + d["line_diameter"]) / 2
    for depth in d["depths"]:
        lowest = d["rim_height"] - depth - height - d["card"]
        space = low - d["rim_height"] - d["bail_height"]
        turns = depth / (2 * pi * lift_radius)
        available_line = d["line_length"] - depth - space - 4
        if lowest <= 0 or space <= 0 or available_line <= 0 or ceil(turns) * d["line_diameter"] > d["frame_width"] / 4:
            raise ValueError(f"Depth {depth:g} cm exceeds bucket or line travel")
        print(f"Start {depth:g} cm below rim: floor clearance {lowest:.2f} cm, top cord clearance {space:.2f} cm")


def _drum(d: dict, y: float, size: tuple[float, float], finishes: tuple) -> list[bpy.types.Object]:
    """Cap a drum tube with two card discs threaded on the pencil.

    Args:
        d: Lab dimensions in centimetres.
        y: Axle position from the open front towards the back of the box.
        size: Outer drum diameter and drum length along the pencil.
        finishes: Materials for the drum and for the card discs.

    Returns:
        The tube followed by its two end discs.

    Examples:
        >>> parts = _drum(d, -1.5, (4, 10), (roll, card))  # doctest: +SKIP
    """
    diameter, length = size
    tube_finish, disc_finish = finishes
    z = d["axle_height"]
    parts = [_tube("Drum tube", (0, y, z), diameter / 2, length, tube_finish)]
    for sign in (-1, 1):
        x = sign * (length + d["disc_card"]) / 2
        parts.append(_tube("Drum end disc", (x, y, z), diameter / 2, d["disc_card"], disc_finish))
    return parts


def _drum_gaps(d: dict, parts: list[bpy.types.Object]) -> tuple[float, float, float, float]:
    """Measure the gaps between the turning drum and the inner faces of the box.

    Args:
        d: Lab dimensions in centimetres.
        parts: The drum tube and its end discs.

    Returns:
        Side, top and back gaps, then how far the drum reaches past the open front, all in centimetres.

    Raises:
        ValueError: If the drum would rub a side wall, the top or the back of the box.

    Examples:
        >>> side, top, back, front = _drum_gaps(d, parts)  # doctest: +SKIP
    """
    bounds = [mesh_bounds(part) for part in parts]
    inner_x = d["frame_width"] / 2 - d["card"]
    left, right = min(b[0][0] for b in bounds), max(b[0][1] for b in bounds)
    side = min(inner_x - right, left + inner_x)
    # The line runs over the top of the drum, so it adds its thickness under the top of the box.
    top = d["frame_height"] - d["card"] - max(b[2][1] for b in bounds) - d["line_diameter"]
    back = d["frame_depth"] / 2 - d["card"] - max(b[1][1] for b in bounds)
    if min(side, top, back) < d["drum_clearance"]:
        raise ValueError("The drum must turn clear of the side walls, the top and the back of the box")
    front = max(0.0, -d["frame_depth"] / 2 - min(b[1][0] for b in bounds))
    return side, top, back, front


def _drum_cup(d: dict, y: float, diameter: float) -> tuple[bpy.types.Object, tuple[float, float, float]]:
    """Hang the cup from the front of the drum at the deepest start and measure its clearances.

    Args:
        d: Lab dimensions in centimetres.
        y: Axle position from the open front towards the back of the box.
        diameter: Outer drum diameter.

    Returns:
        The cup, its gaps to the box floor and, once its rim reaches the line, to the drum, then how far it
        hangs past the open front.

    Raises:
        ValueError: If the cup touches a side wall or the floor, or meets the drum once its rim reaches the line.

    Examples:
        >>> cup, (floor, drum, front) = _drum_cup(d, -1.5, 4)  # doctest: +SKIP
    """
    if not isclose(d["test_depth"], max(d["depths"]), abs_tol=1e-5):
        raise ValueError("The drum test must start from the deepest marked start")
    line_y = y - (diameter + d["line_diameter"]) / 2
    cup = _bucket(d, line_y, d["rim_height"] - d["test_depth"])
    (left, right), (outer, near), (bottom, _) = mesh_bounds(cup)
    side = d["frame_width"] / 2 - d["card"] - max(right, -left)
    floor = bottom - d["card"]
    # At the finish the rim sits on the line. The drum is lowest above the cup edge nearest the axle.
    offset, radius = near - y, diameter / 2
    lowest = d["axle_height"] - sqrt(radius**2 - offset**2) if abs(offset) < radius else inf
    drum = lowest - d["rim_height"]
    if min(side, floor, drum) < d["drum_clearance"]:
        raise ValueError("The cup must hang clear of the side walls, the floor and the drum")
    return cup, (floor, drum, max(0.0, -d["frame_depth"] / 2 - outer))


def _drum_turns(d: dict, diameter: float, length: float) -> list[float]:
    """Count the turns from every start depth and check that the line stays in one layer.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outer drum diameter.
        length: Drum length along the pencil.

    Returns:
        Turns of the crank for each marked start depth.

    Raises:
        ValueError: If the line is too short or its wraps would not lie side by side on the drum.

    Examples:
        >>> [round(turn, 2) for turn in _drum_turns(d, 4, 10)]  # doctest: +SKIP
        [0.31, 0.62, 0.93]
    """
    lift = pi * (diameter + d["line_diameter"])
    # The line is taped on top of the drum and runs over a quarter of it to the front.
    over_top = pi * diameter / 4
    hang = d["axle_height"] - (d["rim_height"] - d["test_depth"] + d["bail_height"])
    if hang + over_top + LINE_SPARE > d["line_length"]:
        raise ValueError("The line must reach the deepest start over the drum")
    wraps = ceil((over_top + d["test_depth"]) / lift)
    if wraps * d["line_diameter"] > length / 4:
        raise ValueError("The wraps must lie side by side near the middle of the drum")
    return [depth / lift for depth in d["depths"]]


def _check_printed_parts(d: dict) -> int:
    """Fit the printed dial inside the crank tab and match the centring rings to the drum range.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        The number of centring rings on the printed target.

    Raises:
        ValueError: If the dial would reach the tab foot or the rings miss a drum size.

    Examples:
        >>> _check_printed_parts({"dial_diameter": 3.4, "handle_offset": 2.45, "tab_foot": 1,
        ...     "drum_clearance": 0.2, "finder_rings": [4, 7], "finder_step": 0.5, "drum_diameters": [4, 6.8]})
        7
    """
    # The tab foot is centred handle_offset from the axle, so the dial may turn to any angle below it.
    if d["dial_diameter"] / 2 + d["drum_clearance"] > d["handle_offset"] - d["tab_foot"] / 2:
        raise ValueError("The printed dial must stay inside the foot of the crank tab")
    low, high = d["finder_rings"]
    count = (high - low) / d["finder_step"]
    if low > min(d["drum_diameters"]) or high < max(d["drum_diameters"]) or not isclose(count, round(count)):
        raise ValueError("The centring rings must span every drum in whole steps")
    return round(count) + 1


def _drum_variants(d: dict, finishes: tuple) -> None:
    """Check the drum for the narrowest roll and the widest can at each hole position, then hide it.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the drum and for the card discs.

    Raises:
        ValueError: If any drum, cup or printed part fails its fit check.

    Examples:
        >>> _drum_variants(d, (roll, card))  # doctest: +SKIP
    """
    rings = _check_printed_parts(d)
    pencil = [depth / (pi * (d["axle_diameter"] + d["line_diameter"])) for depth in d["depths"]]
    print(f"Pencil turns from {d['depths']} cm: " + ", ".join(f"{turn:.2f}" for turn in pencil))
    for y in d["hole_offsets"]:
        for size in zip(d["drum_diameters"], d["drum_lengths"], strict=True):
            parts = _drum(d, y, size, finishes)
            bpy.context.view_layer.update()
            side, top, back, front = _drum_gaps(d, parts)
            cup, (floor, rim, ahead) = _drum_cup(d, y, size[0])
            turns = _drum_turns(d, *size)
            for part in (*parts, cup):
                part.hide_render = True
                part.hide_set(True)
            print(
                f"Holes at {y:g} cm, drum {size[0]:g} × {size[1]:g} cm: gaps {side:.2f} side, {top:.2f} top, "
                f"{back:.2f} back, {front:.2f} past the front; cup {floor:.2f} above the floor, {rim:.2f} below "
                f"the drum, {ahead:.2f} past the front; turns " + ", ".join(f"{turn:.2f}" for turn in turns)
            )
    print(f"Printed dial {d['dial_diameter']:g} cm in {d['dial_marks']} parts, {rings} centring rings")


def assemble() -> None:
    """Check a shoebox frame and leave the bucket at the middle start mark."""
    d = dimensions()
    w, h, depth, card = d["frame_width"], d["frame_height"], d["frame_depth"], d["card"]
    z, y = d["axle_height"], -1.5
    stock = material("Tan corrugated card", (0.57, 0.31, 0.13), (14, 14, 30), 0.043)
    sides = [_side("Left wall", -w / 2 + card / 2, d, y, stock), _side("Right wall", w / 2 - card / 2, d, y, stock)]
    box("Back panel", (0, (depth - card) / 2, h / 2), (w, card, h), stock, 0.08)
    for height in (card / 2, h - card / 2):
        box("End panel", (0, 0, height), (w, depth, card), stock, 0.08)
    blue = material("Blue line", (0.015, 0.19, 0.63), (15, 15, 15), 0.002)
    box("Well rim mark", (0, depth / 2 - card - 0.02, d["rim_height"]), (w - 2 * card, 0.045, 0.23), blue, 0.008)
    for start in d["depths"]:
        box(
            "Start mark",
            (-w / 2 + 1.65, depth / 2 - card - 0.02, d["rim_height"] - start),
            (1.45, 0.045, 0.16),
            blue,
            0.008,
        )

    yellow = material("Yellow pencil", (0.88, 0.46, 0.04), (12, 12, 3), 0.01)
    axle = _tube("Round pencil", (0, y, z), d["axle_diameter"] / 2, d["axle_length"], yellow)
    x = d["axle_length"] / 2
    crank = _tube("Card circle", (x + card / 2, y, z), d["wheel_diameter"] / 2, card, stock)
    offset = d["handle_offset"]
    handle = material("Teal handle", (0.025, 0.34, 0.31), (13, 13, 14), 0.018)
    box("Crank tab foot", (x + card * 1.5, y, z + offset), (card, 2, 1), handle, 0.06)
    box("Crank tab", (x + card * 2 + 1, y, z + offset + 0.34), (2, 2, card), handle, 0.06)

    cord_radius = d["line_diameter"] / 2
    barrel = d["axle_diameter"] / 2 + cord_radius
    string = material("Indigo cotton", (0.07, 0.04, 0.44), (20, 20, 15), 0.035)
    top = d["rim_height"] - d["depths"][1]
    line_y = y - barrel
    bucket = _bucket(d, line_y, top)
    bail = d["bail_height"]
    rim = d["cup_diameter"] / 2
    _cord("Cup handle", [(-rim, line_y, top), (0, line_y, top + bail), (rim, line_y, top)], cord_radius, string)
    # Display a single visible turn before the free line drops tangentially to the cup.
    helix = [((i - 64) / 640, y - barrel * cos(2 * pi * i / 64), z - barrel * sin(2 * pi * i / 64)) for i in range(65)]
    _cord("Lifting line", [*helix, (0, line_y, top + bail)], cord_radius, string)
    bpy.context.view_layer.update()
    _check_fit(d, sides, axle, crank, bucket, y)
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    _drum_variants(d, (roll, stock))
    table = material("Cool grey table", (0.52, 0.68, 0.73), (11, 11, 11), 0.011)
    box("Table", (0, 0, -0.75), (150, 150, 1.5), table, 0.14)
    light((-20, -23, 35), (0, 0, 12), 16000, 14)
    light((25, -16, 29), (0, 0, 12), 9000, 17)
