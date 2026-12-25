"""Model a tabletop clothesline on a shoebox and check the room for each pull.

Purpose: Show how two pencil posts, two thread spools and one knotted string loop carry a hanging sock.
Scope: Build the upturned box, posts, spools, loop, peg and sock in centimetres from the studio's out/geometry.json.
    The peg limbs stand in for the grip on the cloth and string. The three positions assume a taut loop that turns
    the spools without slipping. They do not predict friction, peg pressure, sagging or the motion of the fabric.
Usage: Run make model laundry-pulley or make render laundry-pulley at the project root.
Outputs: Leave the starting arrangement, tabletop and lights in the shared Blender scene.
Failure: Raise ValueError before export on a short post, a rubbing sock, a short string or insufficient travel.
Used by: tools/studio.py during model preparation and illustration of the laundry pulley card.
"""

from math import cos, pi, sin

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, finish):
    """Add one mesh part."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _rod(name, centre, radius, length, sides, finish, turn=(0, 0, 0)):
    """Add a pencil, a roll of tape or the spring of the peg."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius, depth=length, location=centre, rotation=turn)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _shoebox(d):
    """Stand the box on its open side. Its right long wall ends at x = 0 and its near wall faces the child."""
    wide, long, high = d["box"]
    t = d["card"]
    kraft = material("Kraft cardboard", (0.62, 0.40, 0.21), (3, 3, 3), 0.01)
    box("Box roof", (-wide / 2, 0, high - t / 2), (wide, long, t), kraft, 0.08)
    for x in (-t / 2, -wide + t / 2):
        box("Long wall", (x, 0, (high - t) / 2), (t, long, high - t), kraft, 0.05)
    for y in (-long / 2 + t / 2, long / 2 - t / 2):
        box("Short wall", (-wide / 2, y, (high - t) / 2), (wide, t, high - t), kraft, 0.05)
    ink = material("Graphite line", (0.03, 0.05, 0.08), (10, 10, 10), 0)
    for name in ("stop_line", "hand_line", "sock_line"):
        box("Pencil line", (-3.4, d[name] - long / 2, high + 0.01), (6, 0.16, 0.03), ink, 0)


def _spool(d, y, x):
    """Turn an empty plastic spool with two flanges and leave its bore open round the post."""
    base, high = d["box"][2] + 0.03, d["spool_height"]
    rim, core, bore = d["spool_flange"] / 2, d["spool_core"] / 2, d["pencil_diameter"] / 2 + 0.06
    edge = 0.35
    profile = [
        (bore, 0),
        (rim, 0),
        (rim, edge),
        (core, edge + 0.2),
        (core, high - edge - 0.2),
        (rim, high - edge),
        (rim, high),
        (bore, high),
    ]
    n = 64
    vertices = [
        (x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n), base + z) for r, z in profile for i in range(n)
    ]
    rings = len(profile)
    faces = [
        (j * n + i, j * n + (i + 1) % n, (j + 1) % rings * n + (i + 1) % n, (j + 1) % rings * n + i)
        for j in range(rings)
        for i in range(n)
    ]
    return _mesh("Spool", vertices, faces, material("Teal plastic", (0.01, 0.45, 0.54), (12, 12, 12), 0.005, 0.35))


def _posts(d, x):
    """Stand a pencil in both corners, slip a spool on each and wind a tape stop above it."""
    paint = material("Yellow pencil lacquer", (0.95, 0.55, 0.05), (2, 2, 12), 0.003, finish="plain")
    tape = material("Cream masking tape", (0.9, 0.78, 0.5), (9, 9, 9), 0.004)
    y = d["box"][1] / 2 - d["card"] - d["pencil_diameter"] / 2
    top = d["box"][2] + d["spool_height"] + 0.15
    spools = []
    for side in (-1, 1):
        centre = (x, side * y, d["pencil_length"] / 2)
        _rod("Pencil post", centre, d["pencil_diameter"] / 2, d["pencil_length"], 6, paint)
        stop = d["tape_stop"]
        _rod("Tape stop", (x, side * y, top + stop / 2), d["pencil_diameter"] / 2 + 0.14, stop, 48, tape)
        spools.append(_spool(d, side * y, x))
    return y, spools


def _sock(d, x, z):
    """Hang a striped sock by the middle of its cuff with the toe towards the child."""
    width, length, foot = d["cuff_width"], d["sock_length"], d["foot_length"]
    h = width / 2
    toe = h - foot
    outline = [
        (0, -h),
        (length - width - 1, -h),
        (length - width, -h - 1),
        (length - width, toe + 2),
        (length - width + 0.6, toe + 0.5),
        (length - width + 2, toe),
        (length - 2, toe),
        (length - 0.6, toe + 0.5),
        (length, toe + 2),
        (length, h - 2),
        (length - 0.5, h - 0.5),
        (length - 2, h),
        (0, h),
    ]
    # Turn the knit in soft curves everywhere except at the straight cuff.
    curved = [outline[0]]
    for before, corner, after in zip(outline, outline[1:-1], outline[2:]):
        start, end = ([(p + q) / 2 for p, q in zip(corner, other)] for other in (before, after))
        for i in range(9):
            t = i / 8
            curved.append(
                tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t**2 * r for p, q, r in zip(start, corner, end))
            )
    outline = [*curved, outline[-1]]
    knit = d["diameter"]
    coral = material("Coral knit", (0.95, 0.05, 0.085), (32, 18, 24), 0.09)
    sock = _mesh("Sock", [(x, v, z - u) for u, v in outline], [list(range(len(outline)))], coral)
    thickness = sock.modifiers.new("Knit", "SOLIDIFY")
    thickness.thickness = knit
    thickness.offset = 0
    bevel = sock.modifiers.new("Seams", "BEVEL")
    bevel.width = 0.12
    bevel.segments = 5
    cream = material("Cream knit", (1, 0.86, 0.65), (30, 18, 12), 0.07)
    for u in (1.5, 2.4):
        box("Stripe", (x, 0, z - u), (knit + 0.12, width - 0.08, 0.43), cream, 0.06)
    return sock


def _peg(d, x, z):
    """Close the two limbs of a peg over the string and the cuff from above."""
    wood = material("Beech wood", (0.83, 0.44, 0.13), (16, 16, 1), 0.025)
    r, limb, long = d["diameter"] / 2, 0.4, d["peg_length"]
    middle = z - 0.8 + long / 2
    limbs = [
        box("Peg limb", (centre, 0, middle), (limb, d["peg_width"], long), wood, 0.065)
        for centre in (x - r - limb / 2, x + r + d["diameter"] + limb / 2)
    ]
    steel = material("Steel spring", (0.14, 0.17, 0.2), (10, 10, 10), 0.01)
    _rod("Peg spring", (x + r, 0, z + 1.6), 0.33, d["peg_width"] + 0.1, 32, steel, (pi / 2, 0, 0))
    return limbs


def _loop(d, x, span, turn, z):
    """Lay the string round both spools and knot it halfway along the left side."""
    cord = material("Indigo string", (0.036, 0.043, 0.43), (16, 12, 16), 0.045)
    far = [(x + turn * cos(pi * i / 48), span / 2 + turn * sin(pi * i / 48), z) for i in range(49)]
    near = [(x - turn * cos(pi * i / 48), -span / 2 - turn * sin(pi * i / 48), z) for i in range(49)]
    left = x - turn
    paths = [([*far, *near], True)]
    for side in (-1, 1):
        paths.append(([(left, 0, z), (left - 0.2, side * 0.5, z - 0.5), (left - 0.4, side * 0.9, z - 1.5)], False))
    parts = []
    for points, closed in paths:
        curve = bpy.data.curves.new("Line", "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = d["diameter"] / 2
        curve.use_fill_caps = True
        spline = curve.splines.new("POLY")
        spline.points.add(len(points) - 1)
        for point, position in zip(spline.points, points):
            point.co = (*position, 1)
        spline.use_cyclic_u = closed
        line = bpy.data.objects.new("String", curve)
        bpy.context.collection.objects.link(line)
        curve.materials.append(cord)
        parts.append(line)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.36, location=(left, 0, z))
    bpy.context.object.name = "Knot"
    bpy.context.object.data.materials.append(cord)
    return parts


def assemble() -> None:
    """Check the posts, the loop and all three positions, then leave the starting view in the studio."""
    d = dimensions()
    _, long, high = d["box"]
    r = d["diameter"] / 2
    x = -d["card"] - d["pencil_diameter"] / 2
    turn = d["spool_core"] / 2 + r
    line = high + d["spool_height"] / 2
    _shoebox(d)
    reach, spools = _posts(d, x)
    _loop(d, x, 2 * reach, turn, line)
    spare_post = d["pencil_length"] - high - d["spool_height"] - d["tape_stop"]
    if spare_post < 0.5:
        raise ValueError(f"The pencil ends {spare_post:.2f} cm above the tape stop")
    loop = 4 * reach + 2 * pi * turn
    if d["string"] - loop < 20:
        raise ValueError(f"Only {d['string'] - loop:.1f} cm of string is left for the knot")
    start = d["sock_line"] - long / 2
    before = set(bpy.context.scene.objects)
    strand = x + turn
    sock = _sock(d, strand + r + d["diameter"] / 2, line + 0.3)
    limbs = _peg(d, strand, line)
    moving = [part for part in bpy.context.scene.objects if part not in before]
    if d["hand_line"] - d["stop_line"] != d["pull"]:
        raise ValueError("The two hand lines must lie one pull apart")
    hand = d["sock_line"] - d["cuff_width"] / 2 - d["hand_line"]
    if hand < 2:
        raise ValueError(f"Only {hand:.1f} cm for the fingers between the hand line and the cuff")
    place = 0
    for pull in (-d["pull"], d["pull"], 0):
        for part in moving:
            part.location.y += start + pull - place
        place = start + pull
        bpy.context.view_layer.update()
        wall, table = mesh_bounds(sock)[0][0], mesh_bounds(sock)[2][0]
        gap = min(
            max(mesh_bounds(limb)[1][0] - mesh_bounds(spool)[1][1], mesh_bounds(spool)[1][0] - mesh_bounds(limb)[1][1])
            for limb in limbs
            for spool in spools
        )
        other = mesh_bounds(limbs[0])[0][0] - (x - turn + r)
        if min(wall, table, other) < 0.3 or gap < 3:
            raise ValueError(f"Too little room: wall {wall:.2f}, table {table:.2f}, spool {gap:.2f}, left {other:.2f}")
        print(
            f"Sock {pull:+g} cm: {wall:.2f} cm from the wall, {table:.2f} cm above the table, "
            f"peg {gap:.2f} cm from a spool and {other:.2f} cm from the left side"
        )
    print(
        f"Loop {loop:.2f} cm, {d['string'] - loop:.2f} cm for the knot, sides {2 * turn:.2f} cm apart, "
        f"post {d['pencil_length'] - high:.2f} cm above the box, {spare_post:.2f} cm above the stop, "
        f"{hand:.2f} cm for the fingers"
    )
    table = material("Pale tabletop", (0.72, 0.76, 0.86), (10, 10, 10), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.2)
    light((26, -34, 42), (-4, 0, 8), 14000, 18)
    light((-30, -20, 30), (-4, 0, 8), 5200, 24)
