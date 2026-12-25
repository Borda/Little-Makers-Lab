"""Check the straw, removable guy lines and base of the tabletop mast.

Purpose: Check the dimple fit, line lengths and hold of the three card hooks, and the stretch of each fabric tie.
Scope: Dimensions are in centimetres. The opening shows an upright mast with three taut lines. The line
    directions are used to check the horizontal resultant of each remaining pair under equal tension.
    Model geometry does not resolve elastic stiffness, clay friction, tape adhesion or the angle of lean.
Usage: Run make model guyed-mast or make render guyed-mast from the repository root.
Outputs: Create the assembled mast in Blender and print the length budget and direction for each anchor.
Failure: Raise ValueError if the dimensions leave no pivot clearance, line reach or hold on a hook.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import atan2, cos, degrees, hypot, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _tube(name, centre, radius, depth, finish, *, open_ends=False):
    """Make a paper shell, a clay disc or the open rim of the pivot cup."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=radius,
        depth=depth,
        end_fill_type="NOTHING" if open_ends else "NGON",
        location=centre,
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _cord(name, points, radius, finish, *, closed=False):
    """Model the common mount to anchor path, leaving the elastic loop visible."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, position in zip(path.points, points, strict=True):
        point.co = (*position, 1)
    path.use_cyclic_u = closed
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)


def _prism(name, outline, low, high, finish):
    """Raise a flat outline to a sheet of card."""
    n = len(outline)
    vertices = [(*point, z) for z in (low, high) for point in outline]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _hook(anchor, half, side):
    """Return both ends of the two cuts beside one anchor, inner ends first."""
    out = Vector((anchor.x, anchor.y)).normalized()
    across = Vector((-out.y, out.x)) * half
    ends = []
    for sign in (1, -1):
        inner = Vector((anchor.x, anchor.y)) + across * sign
        reach = min((side / 2 - abs(inner[i])) / abs(out[i]) for i in (0, 1) if abs(out[i]) > 1e-6)
        ends.append((inner, inner + out * reach))
    return out, ends


def _base(anchors, d, finish):
    """Cut three tabs from the edge of the card and bend them up a little."""
    side, board, half = d["base_side"], d["base_thickness"], d["hook_width"] / 2
    corner = side / 2
    outline = [Vector(xy) for xy in ((-corner, -corner), (corner, -corner), (corner, corner), (-corner, corner))]
    for anchor in anchors:
        out, ends = _hook(anchor, half + 0.04, side)
        outline += [ends[0][1], ends[0][0], ends[1][0], ends[1][1]]
        _, tab = _hook(anchor, half, side)
        rise = radians(d["hook_angle"])
        points = []
        for z in (0, board):
            for sign, part in ((0, 0), (0, 1), (1, 1), (1, 0)):
                length = d["hook_length"] * part
                flat = tab[sign][0] + out * (length * cos(rise) - z * sin(rise))
                points.append((*flat, length * sin(rise) + z * cos(rise)))
        mesh = bpy.data.meshes.new("Card hook")
        mesh.from_pydata(
            points, [], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        )
        hook = bpy.data.objects.new("Card hook", mesh)
        bpy.context.collection.objects.link(hook)
        hook.data.materials.append(finish)

    # Walk round the edge of the square, in and out of each gap.
    def turn(point):
        scale = corner / max(abs(point.x), abs(point.y))
        edge = point * scale
        if isclose(edge.y, -corner):
            return edge.x + corner
        if isclose(edge.x, corner):
            return side + edge.y + corner
        if isclose(edge.y, corner):
            return 2 * side + corner - edge.x
        return 3 * side + corner - edge.y

    corners = [(turn(point), 0, point) for point in outline[:4]]
    gaps = []
    for i in range(4, len(outline), 4):
        first, second, third, fourth = outline[i : i + 4]
        rim = sorted(((turn(first), first, second), (turn(fourth), fourth, third)), key=lambda item: item[0])
        gaps += [
            (rim[0][0], 0, rim[0][1]),
            (rim[0][0], 1, rim[0][2]),
            (rim[0][0], 2, rim[1][2]),
            (rim[0][0], 3, rim[1][1]),
        ]
    ordered = [item[2] for item in sorted(corners + gaps, key=lambda item: item[:2])]
    _prism("Square cardboard base", ordered, 0, board, finish)


def _flag(d, top, finish):
    """Fold a paper strip round the top of the straw."""
    high, long = d["flag"]
    r = d["straw_radius"] + 0.03
    box("Paper flag", (r + long / 2 - 0.1, 0, top - high / 2 - 0.1), (long, 0.05, high), finish, 0.01)
    _tube("Flag fold", (0, 0, top - high / 2 - 0.1), r, high, finish, open_ends=True)


def assemble() -> None:
    """Check all anchor releases and the reach of the two-piece line at each anchor."""
    d = dimensions()
    side, board, height = d["base_side"], d["base_thickness"], d["straw_height"]
    radius, wall, clay_radius = d["straw_radius"], d["straw_wall"], d["clay_radius"]
    clay, depth = d["clay_height"], d["dimple_depth"]
    cup_radius = radius + 0.13
    if not 0 < wall < radius < cup_radius < clay_radius or not 0 < depth < clay:
        raise ValueError("Use a shallow dimple with room for the straw to pivot")
    straw_base = board + clay - depth
    paper = material("Coral paper straw", (0.9, 0.13, 0.11), (14, 14, 2), 0.008)
    kraft = material("Reclaimed cardboard", (0.63, 0.42, 0.22), (16, 16, 22), 0.012)
    clay_finish = material("Blue modelling clay", (0.05, 0.28, 0.54), (12, 12, 12), 0.004)
    line = material("Dark teal cotton string", (0.018, 0.12, 0.14), (26, 26, 26), 0.008)
    elastic = material("Purple fabric ties", (0.40, 0.25, 0.78), (25, 25, 25), 0.008)
    tape = material("Masking tape", (0.93, 0.57, 0.10), (16, 16, 16), 0.003)
    flag = material("Teal paper", (0.03, 0.46, 0.40), (14, 14, 14), 0.004)
    pencil = material("Pencil line", (0.10, 0.12, 0.14), (12, 12, 12), 0.002)
    surface = material("Muted blue worktable", (0.29, 0.40, 0.46), (0.5, 14, 13), 0.009)
    lower_clay = clay - depth
    _tube("Clay beneath the dimple", (0, 0, board + lower_clay / 2), clay_radius, lower_clay, clay_finish)
    rim = _tube("Shallow dimple", (0, 0, straw_base + depth / 2), clay_radius, depth, clay_finish, open_ends=True)
    thickness = rim.modifiers.new("Clay rim", "SOLIDIFY")
    thickness.thickness = clay_radius - cup_radius
    thickness.offset = -1
    straw = _tube("Paper straw", (0, 0, straw_base + height / 2), radius, height, paper, open_ends=True)
    shell = straw.modifiers.new("Paper wall", "SOLIDIFY")
    shell.thickness = wall
    shell.offset = -1
    straw_bottom = straw.location.z + min(v[2] for v in straw.bound_box)
    if not isclose(straw_bottom, straw_base, abs_tol=0.00001):
        raise ValueError("The end of the straw must meet the dimple")
    mount_z = straw_base + height - d["joint_from_top"]
    _tube("Common tape wrap", (0, 0, mount_z + 0.22), radius + 0.027, 0.42, tape)
    if d["flag"][0] + 0.6 > d["joint_from_top"]:
        raise ValueError("The flag must stay above the tape that holds the lines")
    _flag(d, straw_base + height, flag)
    anchors = [Vector((x, y, board + 0.03)) for x, y in d["anchors"]]
    if len(anchors) != 3 or max(max(abs(a.x), abs(a.y)) for a in anchors) + 1.5 >= side / 2 + 0.01:
        raise ValueError("Place three anchors with at least 1.5 cm of card behind each")
    _base(anchors, d, kraft)
    half = d["hook_width"] / 2
    peaks = []
    horizontal = []
    for label, anchor in zip("ABC", anchors, strict=True):
        radial = Vector((anchor.x, anchor.y, 0)).normalized()
        mount = Vector((0, 0, mount_z)) + radial * (radius + 0.027)
        span = (anchor - mount).length
        reach = d["string_mark"]
        tie_length = span - reach
        # The flat tie lies round the hook, so part of its loop runs below the card.
        loop = 2 * hypot(tie_length, half) + 2 * half
        stretch = loop / (2 * d["relaxed_tie"]) - 1
        if not 0.15 <= stretch <= 0.4 or reach + 5 > d["string_length"]:
            raise ValueError("Allow 5 cm for the knot and tape and stretch each tie by 15 to 40 percent")
        # Slipping the tie on or off stretches it most at the tip of the hook.
        rise, long = radians(d["hook_angle"]), d["hook_length"]
        if min((outer - inner).length for inner, outer in _hook(anchor, half, side)[1]) < long:
            raise ValueError("The card ends before the tip of a hook")
        tip = anchor + radial * long * cos(rise) + Vector((0, 0, long * sin(rise)))
        peak = (2 * hypot((mount - tip).length - d["string_mark"], half) + 2 * half) / (2 * d["relaxed_tie"]) - 1
        peaks.append(peak)
        if peak > 0.6 or max(peaks) - min(peaks) > 0.03:
            raise ValueError("Keep the hooks short and alike, so each tie slips off with the same small stretch")
        slope = degrees(atan2(mount.z - anchor.z, (mount - anchor).xy.length))
        if slope + d["hook_angle"] >= 85:
            raise ValueError("The tie would slip off a hook bent up this far")
        direction = (mount - anchor).normalized()
        knot = anchor + direction * tie_length
        _cord(f"String {label}", [mount, knot], 0.043, line)
        side_step = Vector((-radial.y, radial.x, 0)) * (half + 0.1)
        ring = [knot, anchor + side_step, anchor + side_step + Vector((0, 0, -0.25)) + radial * 0.15]
        ring += [anchor - side_step + Vector((0, 0, -0.25)) + radial * 0.15, anchor - side_step]
        _cord(f"Fabric tie {label}", ring, 0.1, elastic, closed=True)
        _cord(f"Pencil line {label}", [(0, 0, board), (anchor.x, anchor.y, board)], 0.035, pencil)
        horizontal.append((anchor - mount).normalized().xy)
        print(
            f"{label}: total line {span:.2f} cm; string span {reach:.2f} cm; elastic {tie_length:.2f} cm, "
            f"stretched by {stretch:.0%}; at the tip {peak:.0%}; line {slope:.0f} degrees above the card."
        )

    # Equal pulls should nearly cancel before any release, then pull away from the released anchor.
    total = sum(horizontal, start=Vector((0, 0)))
    if total.length > 0.025:
        raise ValueError("The anchor marks need nearly symmetric pulls")
    for label, pull in zip("ABC", horizontal, strict=True):
        remaining = total - pull
        projection = remaining.dot(-pull.normalized())
        if projection <= 0.5:
            raise ValueError(f"Releasing {label} must leave a resultant directed away from it")
        print(f"Release {label}: direction ({remaining.x:+.2f}, {remaining.y:+.2f}), starting from equal tension.")
    box("Indoor worktable", (0, 0, -1), (100, 100, 2), surface, 0)
    light((-16, -14, 23), (0, 0, 5), 6500, 16)
    light((11, 6, 14), (0, 0, 5), 2250, 12)
