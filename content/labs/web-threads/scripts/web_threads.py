"""Build the shallow box, the crossed strings and the woven spiral of the tactile spider-web model.

Purpose: Check the common knot, four toothed anchors, the equal string reaches and the length of the spiral.
Scope: Read centimetres from the prepared geometry. Represent the knot as a small overlap with a visible bead. Two
    slits in each wall leave a tooth and the string end winds round it. This stationary model does not simulate
    vibration, friction at the teeth or human touch. The spiral belongs to the finished web, not to the test.
Usage: Run make model web-threads or make render web-threads from the repository root.
Outputs: Populate the shared Blender scene with the box, crossed strings, spiral and labels, and print measured fits.
Failure: Raise an error before publishing if a string is too short, touches the bottom or misses its slit.
Used by: The shared Blender studio when building the web threads lab.
"""

from itertools import pairwise
from math import dist, pi

import bpy
from studio import box, dimensions, light, material

SPOKES = ((-1, 0), (0, 1), (1, 0), (0, -1))
SLIT = 0.12


def _strand(name, points, radius, fibre):
    """Run a continuous string through the listed positions."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points, strict=True):
        point.co = (*position, 1)
    cord = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(cord)
    curve.materials.append(fibre)
    return cord


def _length(points):
    """Add up the straight parts of a string."""
    return sum(dist(a, b) for a, b in pairwise(points))


def _place(spoke, out, side, z):
    """Give the position at a distance out along an arm and to its clockwise side."""
    x, y = spoke
    return (x * out + y * side, y * out - x * side, z)


def _wall(d, spoke, kraft):
    """Stand one wall as a low board with three upper parts, so the two slits between them are real gaps."""
    side, height, wall, depth, tooth = (
        d[key] for key in ("frame_side", "wall_height", "wall_thickness", "slit_depth", "tooth_width")
    )
    along_x = bool(spoke[0])
    half = side / 2 if along_x else side / 2 - wall
    centre = side / 2 - wall / 2

    def board(name, start, end, low, high):
        """Fill the wall between two places along it and two heights."""
        size = (wall, end - start, high - low) if along_x else (end - start, wall, high - low)
        box(name, _place(spoke, centre, (start + end) / 2, (low + high) / 2), size, kraft, 0.02)

    board("Box wall", -half, half, 0, height - depth)
    board("Wall beside the middle slit", -half, -SLIT / 2, height - depth, height)
    board("Tooth", SLIT / 2, tooth - SLIT / 2, height - depth, height)
    board("Wall beside the second slit", tooth + SLIT / 2, half, height - depth, height)


def _winding(d, spoke, z):
    """Wind one string end round the tooth, out through the middle slit and back through the second one."""
    radius, wall, tooth = d["cord_radius"], d["wall_thickness"], d["tooth_width"]
    inside = d["frame_side"] / 2 - wall - radius
    outside = d["frame_side"] / 2 + radius
    path = [_place(spoke, inside, 0, z)]
    for turn in range(d["turns"]):
        low = z + 2 * radius * turn
        path += [
            _place(spoke, outside, 0, low),
            _place(spoke, outside, tooth, low),
            _place(spoke, inside, tooth, low + radius),
            _place(spoke, inside, 0, low + 2 * radius),
        ]
    top = z + 2 * radius * d["turns"]
    path.append(_place(spoke, outside, 0, top))
    if top + radius > d["wall_height"]:
        raise ValueError("The turns stand higher than the tooth")
    return path


def _spiral(d, z):
    """List the crossings of the spiral with the arms and measure the string it needs."""
    points = []
    for k in range(d["spiral_crossings"]):
        reach = d["spiral_start"] + d["spiral_step"] * k
        points.append(_place(SPOKES[k % 4], reach, 0, z))
    inner = d["frame_side"] / 2 - d["wall_thickness"]
    if max(map(abs, points[-1][:2])) > inner - 1:
        raise ValueError("The spiral reaches the wall")
    if d["spiral_start"] < d["knot_radius"] + 1:
        raise ValueError("The spiral starts on the knot")
    # One turn round each arm and two ends of 8 cm for tying and holding.
    used = _length(points) + len(points) * 2 * pi * 2 * d["cord_radius"] + 16
    if used > d["spiral_length"]:
        raise ValueError(f"The spiral needs {used:.0f} cm of string")
    return points, used


def assemble() -> None:
    """Stretch two equal strings through the slits, measure all reaches and weave the spiral."""
    d = dimensions()
    side, height, wall, radius = (d[key] for key in ("frame_side", "wall_height", "wall_thickness", "cord_radius"))
    z = height - d["slit_depth"] + radius
    if z - radius - wall < 2:
        raise ValueError("The strings need at least 2 cm above the bottom")
    if d["knot_radius"] <= radius:
        raise ValueError("The knot must be thicker than the string")
    kraft = material("Terracotta box board", (0.50, 0.25, 0.13), (4, 4, 17), 0.012)
    fibre = material("Blue cotton", (0.026, 0.13, 0.36), (20, 20, 19), 0.031)
    crossing = material("Red cotton", (0.55, 0.07, 0.04), (20, 20, 19), 0.031)
    golden = material("Golden cotton", (1.0, 0.80, 0.22), (20, 20, 19), 0.031)
    ink = material("Number ink", (0.09, 0.055, 0.04), (3, 3, 3), 0.001)
    box("Base", (0, 0, wall / 2), (side, side, wall), kraft, 0.05)
    reaches, tails = [], []
    for k, spoke in enumerate(SPOKES):
        _wall(d, spoke, kraft)
        winding = _winding(d, spoke, z)
        tone = fibre if k % 2 == 0 else crossing
        arm = [(0, 0, z), *winding]
        reaches.append(dist((0, 0, z), winding[0]))
        # The second string also needs about 1 cm on each side for the half knot.
        tails.append(d["cord_length"] / 2 - _length(arm) - (1 if k % 2 else 0))
        hang = _place(spoke, side / 2 + 0.25, -0.6, z - min(tails[-1], 2.2))
        _strand("Cotton string", [*arm, hang], radius, tone)
    if max(reaches) - min(reaches) > 1e-6:
        raise ValueError("The four arms must be equally long")
    if min(tails) < 2.5:
        raise ValueError("Leave at least 2.5 cm of string to hold after the last turn")
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["knot_radius"], location=(0, 0, z))
    knot = bpy.context.object
    knot.name = "Central knot"
    knot.scale.z = 0.6
    knot.data.materials.append(crossing)

    points, used = _spiral(d, z)
    _strand("Spiral", points, 1.3 * radius, golden)
    for x, y, level in points:
        bpy.ops.mesh.primitive_torus_add(
            location=(x, y, level),
            rotation=(0, pi / 2, 0) if x else (pi / 2, 0, 0),
            major_radius=2.2 * radius,
            minor_radius=1.2 * radius,
        )
        bpy.context.object.name = "Turn of the spiral"
        bpy.context.object.data.materials.append(golden)

    for number, place in enumerate(((-7.4, -5.2), (1.7, 5.6), (5.6, -5.2)), 1):
        bpy.ops.object.text_add(location=(*place, wall + 0.02))
        label = bpy.context.object
        label.name = f"Arm {number}"
        label.data.body = str(number)
        label.data.size = 3.4
        label.data.materials.append(ink)
    print(
        f"Four arms of {reaches[0]:.2f} cm, {z - radius - wall:.2f} cm above the bottom, at least {min(tails):.2f} cm "
        f"left after {d['turns']} turns, spiral uses {used:.0f} of {d['spiral_length']} cm"
    )
    table = material("Soft sage tabletop", (0.44, 0.57, 0.49), (5, 5, 7), 0.006)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.1)
    light((-20, -14, 30), (0, 0, 2), 7500, 20)
    light((17, 18, 30), (0, 0, 2), 4500, 20)
