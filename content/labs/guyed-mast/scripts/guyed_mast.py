"""Check the straw, removable guy lines and base of the tabletop mast.

Purpose: Check the dimple fit, line lengths and placement of the three low-tension guy anchors, and the stretch of each fabric tie.
Scope: Dimensions are in centimetres. The opening shows an upright mast with three taut lines. The line
    directions are used to check the horizontal resultant of each remaining pair under equal tension.
    Model geometry does not resolve elastic stiffness, clay friction, tape adhesion or the angle of lean.
Usage: Run make model guyed-mast or make render guyed-mast from the repository root.
Outputs: Create the assembled mast in Blender and print the length budget and direction for each anchor.
Failure: Raise ValueError if the dimensions leave no pivot clearance, line reach or anchor margin.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import isclose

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
    pencil = material("Pencil line", (0.10, 0.12, 0.14), (12, 12, 12), 0.002)
    surface = material("Muted blue worktable", (0.29, 0.40, 0.46), (0.5, 14, 13), 0.009)
    box("Square cardboard base", (0, 0, board / 2), (side, side, board), kraft, 0.018)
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
    _tube("Common tape wrap", (0, 0, mount_z), radius + 0.027, 0.42, tape)
    anchors = [Vector((x, y, board + 0.03)) for x, y in d["anchors"]]
    if len(anchors) != 3 or max(max(abs(a.x), abs(a.y)) for a in anchors) + 1 >= side / 2:
        raise ValueError("Place three anchors with space for tape around each")
    horizontal = []
    for label, anchor in zip("ABC", anchors, strict=True):
        radial = Vector((anchor.x, anchor.y, 0)).normalized()
        mount = Vector((0, 0, mount_z)) + radial * (radius + 0.027)
        span = (anchor - mount).length
        reach = d["string_mark"]
        tie_length = span - reach
        if not 0.5 <= tie_length - d["relaxed_tie"] <= 1 or reach + 5 > d["string_length"]:
            raise ValueError("Allow 5 cm for the knot and tape and stretch each tie by 5 to 10 mm")
        direction = (mount - anchor).normalized()
        knot = anchor + direction * tie_length
        across = Vector((-radial.y, radial.x, 0)) * 0.24
        _cord(f"String {label}", [mount, knot], 0.043, line)
        midpoint = (knot + anchor) / 2
        _cord(f"Fabric tie {label}", [knot, midpoint + across, anchor, midpoint - across], 0.1, elastic, closed=True)
        box(f"Anchor {label}", (*anchor.xy, anchor.z + 0.035), (1.25, 0.75, 0.07), tape, 0.012)
        reach_edge = radial * (side / 2 / max(abs(radial.x), abs(radial.y)) - 0.05)
        _cord(f"Pencil line {label}", [(0, 0, board), (reach_edge.x, reach_edge.y, board)], 0.035, pencil)
        horizontal.append((anchor - mount).normalized().xy)
        print(f"{label}: total line {span:.2f} cm; string span {reach:.2f} cm; elastic {tie_length:.2f} cm.")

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
