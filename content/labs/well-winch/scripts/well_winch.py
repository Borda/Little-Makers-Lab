"""Model a dry tabletop well with a pencil axle and a small suspended cup.

Purpose: Check the frame holes, the sweep of the clothes peg on the crank wheel and travel for all three start depths.
    Also check the optional thick axle made from a corrugated strip rolled onto the same pencil.
Scope: Read centimetres from the well geometry and assemble the card walls, captured axle, printed scale,
    crank wheel, peg, rolled collars, roof, line and cup. Treat the first layer of string as adjacent turns and let the cup hang vertically.
    The line leaves the front of the thick axle as it does on the pencil.
    Geometry does not establish available torque, attachment strength, cord friction or run counts.
Usage: Run make model well-winch or make lab well-winch from the repository root.
Outputs: Add the rigid parts, winding line, tabletop and lighting to the studio.
    Report the peg clearances, the thick axle's gaps to the box, the cup clearances and the turns for every start depth.
Failure: Raise ValueError if any of the three positions interferes with the frame or consumes the line.
    Raise ValueError if the thick axle rubs the box, the cup touches it or a wall, or the printed parts misfit.
Used by: The shared Blender studio for model checks and the lab and chapter opening views.
"""

from math import atan2, ceil, cos, inf, isclose, pi, sin, sqrt, tan

import bpy
from geometry import mesh_bounds
from mathutils import Matrix, Vector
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


def _prism(name, center, flats, sides, length, finish):
    """Make a regular prism along the axle with a flat side on top."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=flats / 2 / cos(pi / sides), depth=length)
    obj = bpy.context.object
    obj.name = name
    # Turn half a corner so a flat side faces up, then lay the prism along the axle.
    turn = pi / sides if sides % 4 == 0 else 0
    obj.data.transform(Matrix.Rotation(pi / 2, 4, "Y") @ Matrix.Rotation(turn, 4, "Z"))
    obj.location = center
    obj.data.materials.append(finish)
    return obj


def _sheet(name, points, finish):
    """Fill one flat polygon, such as a printed quarter of the wheel."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [range(len(points))])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)


def _corner_radius(d):
    """Measure the hexagonal pencil from its centre to a corner."""
    return d["axle_flats"] / sqrt(3)


def _lift(d):
    """Measure the string wound up by one turn: the outline of the pencil at the centre of the string."""
    return 6 * _corner_radius(d) + pi * d["line_diameter"]


def _wheel_x(d):
    """Return the inner and outer face of the crank wheel along the axle."""
    inner = d["frame_width"] / 2 + d["axle_play"] + d["collar_width"]
    return inner, inner + d["wheel_layers"] * d["card"]


def _collar_diameter(d):
    """Estimate a strip rolled onto the pencil from the area of its edge."""
    return _rolled_diameter(d, d["card"], d["collar_strip"])


def _wheel(d, y, stock):
    """Glue two octagons together and print the quarters on the outside."""
    z, (inner, outer), a = d["axle_height"], _wheel_x(d), d["wheel_flats"] / 2
    layers = []
    for i in range(d["wheel_layers"]):
        x = inner + (i + 0.5) * d["card"]
        layers.append(_prism("Card wheel layer", (x, y, z), d["wheel_flats"], 8, d["card"] - 0.02, stock))
    colours = [material("Yellow paper", (0.95, 0.70, 0.30), (15, 15, 15), 0.002)]
    colours.append(material("Mint paper", (0.55, 0.80, 0.72), (15, 15, 15), 0.002))
    t = a * tan(pi / 8)
    quarter = [(0, 0), (0, a), (t, a), (a, t), (a, 0)]
    for i in range(4):
        c, s = round(cos(i * pi / 2)), round(sin(i * pi / 2))
        points = [(outer + 0.012, y + u * c - v * s, z + u * s + v * c) for u, v in quarter]
        _sheet("Printed quarter", points, colours[i % 2])
    return layers


def _peg(d, y):
    """Clip a wooden peg on the top of the wheel, where every start of the test has it."""
    wood = material("Beech peg", (0.80, 0.60, 0.38), (2, 10, 10), 0.01)
    metal = material("Peg spring metal", (0.55, 0.57, 0.60), (12, 12, 12), 0.002)
    inner, outer = _wheel_x(d)
    middle, edge = (inner + outer) / 2, d["axle_height"] + d["wheel_flats"] / 2
    limb = (d["peg_thickness"] - (outer - inner)) / 2
    height = edge - d["peg_grip"] + d["peg_length"] / 2
    parts = []
    for side in (-1, 1):
        x = middle + side * (outer - inner + limb) / 2
        parts.append(box("Peg limb", (x, y, height), (limb, d["peg_width"], d["peg_length"]), wood, 0.1))
    spring = edge + 0.6
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=0.3, depth=d["peg_width"] + 0.3, location=(middle, y, spring), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.data.materials.append(metal)
    return parts


def _roof(d, finish, tape):
    """Rest one folded sheet on the top edges of the box and tape its corners to the side walls."""
    slope, run = d["roof_length"] / 2, d["frame_depth"] / 2
    rest = slope - d["roof_overhang"]
    if rest <= run:
        raise ValueError("The roof must rise from both edges of the box")
    angle = atan2(sqrt(rest**2 - run**2), run)
    ridge = d["frame_height"] + rest * sin(angle)
    for side in (-1, 1):
        centre = (0, side * slope / 2 * cos(angle), ridge - slope / 2 * sin(angle) + d["card"] / 2)
        half = box("Roof half", centre, (d["frame_width"], slope, d["card"]), finish, 0.05)
        half.rotation_euler = (-side * angle, 0, 0)
        for wall in (-1, 1):
            x = wall * (d["frame_width"] / 2 + 0.03)
            box("Roof tape", (x, side * (run - 0.8), d["frame_height"] - 0.6), (0.04, 1.4, 2.6), tape, 0.01)
    eave = d["frame_height"] - d["roof_overhang"] * sin(angle)
    if eave <= d["axle_height"] + d["axle_flats"]:
        raise ValueError("The eaves must leave the pencil in view")
    print(f"Roof: ridge {ridge:.2f} cm, front edge {eave:.2f} cm above the table")


def _check_crank(d, peg):
    """Turn the peg all the way round beside the wall, the roof and the table and check the axle ends."""
    wall = d["frame_width"] / 2
    clear = min(mesh_bounds(part)[0][0] for part in peg) - wall
    sweep = d["wheel_flats"] / 2 / cos(pi / 8) + d["peg_length"] - d["peg_grip"]
    table = d["axle_height"] - sweep
    if clear < 0.3 or table < 3:
        raise ValueError("The peg must pass the wall, the roof and the table with room for fingers")
    grip = _collar_diameter(d) - d["hole"]
    if grip < 0.3:
        raise ValueError("The rolled collars must be too thick for the holes")
    body = _wheel_x(d)[1] + d["pencil_end"] - d["axle_length"] + d["pencil_cone"]
    # The sharpened end may start under the outer part of the left collar, never inside the wall.
    held = -wall - d["axle_play"] - body
    if held < d["collar_width"] / 2 - 1e-6:
        raise ValueError("The left collar must grip the full thickness of the pencil")
    print(f"Peg: {clear:.2f} cm from the wall, {table:.2f} cm above the table, sweep radius {sweep:.2f} cm")
    print(f"Collars: {_collar_diameter(d):.2f} cm across in a {d['hole']:g} cm hole, left one grips {held:.2f} cm")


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
    low = extent(axle, 2)[0]
    for side in sides:
        # The first ring of each panel stores the hole vertices.
        hole_radius = min(
            sqrt((v.co.y - barrel_y) ** 2 + (v.co.z - d["axle_height"]) ** 2) for v in side.data.vertices[:64]
        )
        if _corner_radius(d) >= hole_radius:
            raise ValueError("Axle needs clearance in its holes")
    cy, top = extent(bucket, 1), extent(bucket, 2)
    if max(abs(i) for i in cy) >= d["frame_depth"] / 2 - d["card"]:
        raise ValueError("Bucket must clear the box at front and rear")
    height = top[1] - top[0]
    if not isclose(height, d["cup_height"], abs_tol=0.001):
        raise ValueError("Cup height differs from the measured plan")
    for depth in d["depths"]:
        lowest = d["rim_height"] - depth - height - d["card"]
        space = low - d["rim_height"] - d["bail_height"]
        turns = depth / _lift(d)
        available_line = d["line_length"] - depth - space - 4
        if lowest <= 0 or space <= 0 or available_line <= 0 or ceil(turns) * d["line_diameter"] > d["frame_width"] / 4:
            raise ValueError(f"Depth {depth:g} cm exceeds bucket or line travel")
        print(f"Start {depth:g} cm below rim: floor clearance {lowest:.2f} cm, top cord clearance {space:.2f} cm")


def _drum(d: dict, y: float, size: tuple[float, float], finish: bpy.types.Material) -> list[bpy.types.Object]:
    """Roll the corrugated strip onto the pencil as a plain cylinder.

    Args:
        d: Lab dimensions in centimetres.
        y: Axle position from the open front towards the back of the box.
        size: Outer diameter and length along the pencil.
        finish: Material for the rolled strip.

    Returns:
        The rolled strip.

    Examples:
        >>> parts = _drum(d, 0, (3.5, 5), card)  # doctest: +SKIP
    """
    return [_tube("Thick axle", (0, y, d["axle_height"]), size[0] / 2, size[1], finish)]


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


def _check_printed_parts(d: dict) -> None:
    """Fit the crank wheel beside the box and the scale inside it.

    Args:
        d: Lab dimensions in centimetres.

    Raises:
        ValueError: If the wheel is deeper than the box or the scale does not fit the back wall.
    """
    if d["wheel_flats"] > d["frame_depth"]:
        raise ValueError("The crank wheel must stay within the side of the box")
    if d["rim_height"] + 0.8 > d["frame_height"] - 2 * d["card"] or d["scale_width"] > d["frame_width"] / 2:
        raise ValueError("The scale must stand inside the box beside the cup")


def _rolled_diameter(d: dict, thickness: float, length: float) -> float:
    """Estimate the diameter of a strip rolled onto the pencil from its edge area."""
    return sqrt(4 * (sqrt(3) / 2 * d["axle_flats"] ** 2 + length * thickness) / pi)


def _drum_variants(d: dict, finish: bpy.types.Material) -> None:
    """Check the thick axle for thin and thick corrugated card, then hide it.

    Args:
        d: Lab dimensions in centimetres.
        finish: Material for the rolled strip.

    Raises:
        ValueError: If the thick axle or the cup fails its fit check.
    """
    pencil = [depth / _lift(d) for depth in d["depths"]]
    print(f"Pencil turns from {d['depths']} cm: " + ", ".join(f"{turn:.2f}" for turn in pencil))
    for thickness in d["strip_thickness"]:
        size = (_rolled_diameter(d, thickness, d["strip_length"]), d["strip_width"])
        parts = _drum(d, 0, size, finish)
        bpy.context.view_layer.update()
        side, top, back, front = _drum_gaps(d, parts)
        cup, (floor, rim, ahead) = _drum_cup(d, 0, size[0])
        turns = _drum_turns(d, *size)
        for part in (*parts, cup):
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Strip {thickness:g} cm thick, axle {size[0]:.2f} cm: gaps {side:.2f} side, {top:.2f} top, "
            f"{back:.2f} back, {front:.2f} past the front; cup {floor:.2f} above the floor, {rim:.2f} below "
            f"the axle, {ahead:.2f} past the front; turns " + ", ".join(f"{turn:.2f}" for turn in turns)
        )


def assemble() -> None:
    """Check a shoebox frame and leave the bucket at the deepest start mark."""
    d = dimensions()
    w, h, depth, card = d["frame_width"], d["frame_height"], d["frame_depth"], d["card"]
    z, y = d["axle_height"], 0
    stock = material("Tan corrugated card", (0.57, 0.31, 0.13), (14, 14, 30), 0.043)
    sides = [_side("Left wall", -w / 2 + card / 2, d, y, stock), _side("Right wall", w / 2 - card / 2, d, y, stock)]
    box("Back panel", (0, (depth - card) / 2, h / 2), (w, card, h), stock, 0.08)
    for height in (card / 2, h - card / 2):
        box("End panel", (0, 0, height), (w, depth, card), stock, 0.08)
    blue = material("Blue line", (0.015, 0.19, 0.63), (15, 15, 15), 0.002)
    white = material("White paper", (0.86, 0.86, 0.82), (15, 15, 15), 0.002)
    wide, wall = d["scale_width"], depth / 2 - card
    scale_x = -w / 2 + card + 0.1 + wide / 2
    paper_height = d["rim_height"] - card + 0.8
    box("Depth scale", (scale_x, wall - 0.02, card + paper_height / 2), (wide, 0.03, paper_height), white, 0.004)
    box("Well rim mark", (scale_x, wall - 0.05, d["rim_height"]), (wide, 0.03, 0.23), blue, 0.008)
    for start in d["depths"]:
        box("Start mark", (scale_x, wall - 0.05, d["rim_height"] - start), (wide * 0.8, 0.03, 0.12), blue, 0.008)

    yellow = material("Yellow pencil", (0.88, 0.46, 0.04), (12, 12, 3), 0.01)
    # The crank end sticks out further, because it carries the wheel and its tape.
    face = _wheel_x(d)[1]
    end = face + d["pencil_end"]
    cone = d["pencil_cone"]
    body = d["axle_length"] - cone
    axle = _prism("Hexagonal pencil", (end - body / 2, y, z), d["axle_flats"], 6, body, yellow)
    wood = material("Pale pencil wood", (0.80, 0.58, 0.36), (12, 12, 12), 0.004)
    bpy.ops.mesh.primitive_cone_add(
        radius1=d["axle_flats"] / 2, radius2=0.05, depth=cone, location=(end - body - cone / 2, y, z)
    )
    point = bpy.context.object
    point.rotation_euler = (0, -pi / 2, 0)
    point.data.materials.append(wood)
    tape = material("Yellow tape", (0.95, 0.62, 0.10), (12, 12, 12), 0.004)
    for side in (-1, 1):
        x = side * (w / 2 + d["axle_play"] + d["collar_width"] / 2)
        _tube("Rolled collar", (x, y, z), _collar_diameter(d) / 2, d["collar_width"], stock)
        _tube("Collar tape", (x, y, z), _collar_diameter(d) / 2 + 0.02, 0.6, tape)
    wheel = _wheel(d, y, stock)
    peg = _peg(d, y)
    _roof(d, stock, tape)
    for turn in (0.25, 0.75):
        strip = box("Crank tape", (face + 0.04, y, z), (0.04, 0.6, 3.2), tape, 0.01)
        strip.rotation_euler = (turn * pi, 0, 0)

    cord_radius = d["line_diameter"] / 2
    barrel = _corner_radius(d) + cord_radius
    string = material("Red cotton", (0.50, 0.04, 0.02), (20, 20, 15), 0.035)
    top = d["rim_height"] - d["depths"][2]
    line_y = y - barrel
    bucket = _bucket(d, line_y, top)
    bail = d["bail_height"]
    rim = d["cup_diameter"] / 2
    _cord("Cup handle", [(-rim, line_y, top), (0, line_y, top + bail), (rim, line_y, top)], cord_radius, string)
    # Display a single visible turn before the free line drops tangentially to the cup.
    helix = [((i - 64) / 640, y - barrel * cos(2 * pi * i / 64), z - barrel * sin(2 * pi * i / 64)) for i in range(65)]
    _cord("Lifting line", [*helix, (0, line_y, top + bail)], cord_radius, string)
    bpy.context.view_layer.update()
    _check_fit(d, sides, axle, wheel[0], bucket, y)
    _check_crank(d, peg)
    _check_printed_parts(d)
    _drum_variants(d, stock)
    table = material("Cool grey table", (0.52, 0.68, 0.73), (11, 11, 11), 0.011)
    box("Table", (0, 0, -0.75), (150, 150, 1.5), table, 0.14)
    light((-20, -23, 35), (0, 0, 12), 16000, 14)
    light((25, -16, 29), (0, 0, 12), 9000, 17)
