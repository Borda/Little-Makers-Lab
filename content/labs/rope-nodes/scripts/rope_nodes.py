"""Build the skipping rope tied to a post and check where the ribbon sits for one, two and three arcs.

Purpose: Check the rope length, the wrap round the post, the ribbon at the middle of the free rope, the toe mark and
    the room needed for the sideways swing of the rope.
Scope: Work in centimetres from the prepared geometry. Treat the rope as straight and taut at waist height. A
    standing wave with n arcs has a still point (node) at k * span / n from the post. The ribbon at span / 2 is a node
    for two arcs and swings most for one and three arcs. The view freezes the start. It does not simulate the swing,
    the sag of the rope or the hand speed that makes each pattern.
Usage: Run make model rope-nodes or make render rope-nodes from the project root.
Outputs: Print measurements and leave the rope at rest, the ribbon, the toe mark and a simple child in the studio.
Failure: Reject a rope that cannot reach round the post, a ribbon off the middle or touching the ground, a swing wider
    than the free lane, or a toe mark that does not leave room for the hand in front of the toes.
Used by: The studio for the rope nodes card and the chapter preview.
"""

from math import isclose, pi, sin

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def _limb(name, start, end, radius, finish):
    """Place a round limb between two points."""
    a, b = Vector(start), Vector(end)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=(b - a).length, location=(a + b) / 2)
    part = bpy.context.object
    part.name = name
    part.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def _pavement(d):
    """Lay slabs with dark joints under the whole lane."""
    stone = material("Grey slab", (0.55, 0.55, 0.53), (1.2, 1.2, 1.2), 0.1, 0.8)
    joint = material("Slab joint", (0.12, 0.12, 0.12), (1, 1, 1), 0.01)
    box("Pavement", (150, 0, -3), (520, 360, 6), stone, 0.3)
    for x in range(-60, 421, 60):
        box("Joint", (x, 0, 0.03), (0.8, 360, 0.06), joint, 0)
    for y in range(-150, 151, 60):
        box("Joint", (150, y, 0.03), (520, 0.8, 0.06), joint, 0)


def _post_and_rope(d):
    """Tie the rope round the post and run it straight to the handle; return the rope's end."""
    wood = material("Fence post", (0.55, 0.38, 0.22), (0.4, 8, 6), 0.02)
    cord = material("Cotton rope", (0.2, 0.6, 0.3), (14, 14, 14), 0.01)
    side, h = d["post_side"], d["line_height"]
    post = box("Post", (-side / 2, 0, d["post_height"] / 2), (side, side, d["post_height"]), wood, 0.3)
    (_, px1), _, _ = mesh_bounds(post)
    check_length("Post face at zero", round(px1, 4), 0)
    # One turn round the post is the perimeter; the rest of the wrap is the knot.
    turn = 4 * side
    if d["wrap"] <= turn:
        raise ValueError("Leave rope for a knot after one full turn round the post")
    box("Rope turn", (-side / 2, 0, h), (side + 1.4, side + 1.4, 1.4), cord, 0.4)
    if d["wrap"] + d["span"] != d["rope"]:
        raise ValueError("The wrap and the free span must use the whole rope")
    curve = bpy.data.curves.new("Rope", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["rope_radius"]
    path = curve.splines.new("POLY")
    path.points.add(1)
    path.points[0].co = (0, 0, h, 1)
    path.points[1].co = (d["span"], 0, h, 1)
    curve.materials.append(cord)
    bpy.context.collection.objects.link(bpy.data.objects.new("Rope", curve))
    check_length("Free rope", path.calc_length(), d["span"])
    handle = beveled_cylinder(
        "Handle",
        (d["span"] + d["handle_length"] / 2, 0, h),
        d["handle_radius"],
        d["handle_length"],
        material("Blue handle", (0.1, 0.4, 0.8), (6, 6, 6), 0.005, 0.4),
        horizontal=True,
    )
    check_length("Handle starts at the rope end", round(mesh_bounds(handle)[0][0], 4), d["span"])
    print(f"Rope {d['rope']:g} cm: {d['wrap']:g} cm round the post ({turn:g} cm turn), {d['span']:g} cm free")
    return handle


def _ribbon(d):
    """Hang the ribbon at the middle of the free rope, found by folding the rope back to the post."""
    h, mid = d["line_height"], d["span"] / 2
    strip = material("Red ribbon", (0.9, 0.05, 0.12), (10, 10, 10), 0.003, 0.35)
    ribbon = box(
        "Ribbon", (mid, 0, h - d["ribbon_length"] / 2), (d["ribbon_width"], 0.15, d["ribbon_length"]), strip, 0.03
    )
    box("Ribbon knot", (mid, 0, h), (1.2, 1.2, 1.2), strip, 0.3)
    (x0, x1), _, (z0, _) = mesh_bounds(ribbon)
    check_length("Ribbon at middle of free rope", round((x0 + x1) / 2, 4), d["span"] / 2)
    if z0 < 10:
        raise ValueError("Keep the ribbon well off the ground")
    print(f"Ribbon {d['ribbon_length']:g} cm long at {mid:g} cm from the post, lowest point {z0:.1f} cm above ground")
    for n in d["loops"]:
        # Amplitude is proportional to |sin(n * pi * x / span)|.
        at_middle = abs(sin(n * pi * mid / d["span"]))
        third = abs(sin(n * pi * (d["span"] / 3) / d["span"]))
        nodes = [round(k * d["span"] / n, 1) for k in range(1, n)]
        print(
            f"{n} arc(s): middle swings {at_middle:.2f} of the maximum, the third swings {third:.2f}, "
            f"nodes at {nodes or 'none'} cm"
        )
        if (n == 2) != isclose(at_middle, 0, abs_tol=1e-9):
            raise ValueError("The middle must be a node for two arcs only")
        if (n == 3) != isclose(third, 0, abs_tol=1e-9):
            raise ValueError("The third of the rope must be a node for three arcs only")


def _child(d, hand_x, handle):
    """Stand a simple child on the toe mark with the handle held at waist height."""
    h, mark = d["line_height"], d["mark_x"]
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    mark_box = box("Toe mark", (mark, 0, 0.1), (d["mark_width"], d["mark_length"], 0.2), tape, 0.02)
    if hand_x + d["handle_length"] > mark:
        raise ValueError("The handle must stay held in front of the body")
    shoe = material("Green shoe", (0.1, 0.55, 0.3), (6, 6, 6), 0.005, 0.5)
    trouser = material("Navy trousers", (0.12, 0.2, 0.45), (6, 6, 6), 0.005)
    jacket = material("Orange jacket", (0.95, 0.4, 0.1), (6, 6, 6), 0.005)
    skin = material("Skin", (0.85, 0.62, 0.5), (8, 8, 8), 0.003, 0.5)
    foot_x = mark + d["foot_length"] / 2 + d["mark_width"] / 2
    toe = None
    for side in (-1, 1):
        y = side * d["foot_gap"] / 2
        foot = box("Shoe", (foot_x, y, 3), (d["foot_length"], d["foot_width"], 6), shoe, 1.2)
        toe = mesh_bounds(foot)[0][0]
        _limb("Leg", (foot_x + 4, y, 6), (foot_x + 6, y, d["leg_height"]), 3.4, trouser)
    check_length("Toes against the mark", round(toe, 4), round(mark + d["mark_width"] / 2, 4))
    top = d["child_height"]
    torso_x = foot_x + 6
    box("Jacket", (torso_x, 0, (d["leg_height"] + top - 16) / 2 + 6), (14, 26, top - 16 - d["leg_height"]), jacket, 3)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=8.5, location=(torso_x - 1, 0, top - 8))
    head = bpy.context.object
    head.name = "Head"
    head.data.materials.append(skin)
    for face in head.data.polygons:
        face.use_smooth = True
    grip = Vector((hand_x + d["handle_length"] / 2, 0, h))
    elbow = Vector((torso_x + 2, -9, h - 8))
    shoulder = Vector((torso_x, -12, top - 25))
    _limb("Forearm", elbow, grip + Vector((3, 0, 0)), 2.2, jacket)
    _limb("Upper arm", shoulder, elbow, 2.6, jacket)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=3, location=grip)
    fist = bpy.context.object
    fist.name = "Fist"
    fist.scale = (1.2, 1, 1)
    fist.data.materials.append(skin)
    for face in fist.data.polygons:
        face.use_smooth = True
    gap = mark + d["mark_width"] / 2 - d["span"]
    print(f"Toes {gap:g} cm behind the rope end, against the mark, handle held {h:g} cm above the ground")
    return mark_box


def _lane(d):
    """Check that the widest swing fits into the free lane beside the rope."""
    if d["swing"] >= d["lane_half"]:
        raise ValueError("Keep the lane wider than the swing of the rope")
    print(f"Swing allowance {d['swing']:g} cm each side, free lane {d['lane_half']:g} cm each side")


def assemble() -> None:
    """Tie the rope, hang the ribbon and stand the child on the toe mark."""
    d = dimensions()
    _pavement(d)
    handle = _post_and_rope(d)
    _ribbon(d)
    _child(d, d["span"], handle)
    _lane(d)
    light((120, -260, 300), (150, 0, 50), 260000, 120)
    light((400, 150, 220), (200, 0, 40), 120000, 100)
