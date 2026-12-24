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


def _ball(name, centre, radius, finish, stretch=(1, 1, 1)):
    """Place a smooth ball, stretched along the axes when needed."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=radius, location=centre)
    part = bpy.context.object
    part.name = name
    part.scale = stretch
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _pavement(d):
    """Lay slabs with dark joints under the whole lane."""
    stone = material("Grey slab", (0.8, 0.78, 0.72), (1.2, 1.2, 1.2), 0.1, 0.8)
    joint = material("Slab joint", (0.4, 0.38, 0.34), (1, 1, 1), 0.01)
    box("Pavement", (150, 0, -3), (520, 360, 6), stone, 0.3)
    for x in range(-60, 421, 60):
        box("Joint", (x, 0, 0.03), (0.8, 360, 0.06), joint, 0)
    for y in range(-150, 151, 60):
        box("Joint", (150, y, 0.03), (520, 0.8, 0.06), joint, 0)


def _post_and_rope(d):
    """Tie the rope round the post and run it straight to the handle; return the rope's end."""
    wood = material("Fence post", (0.55, 0.38, 0.22), (0.4, 8, 6), 0.02)
    cord = material("Cotton rope", (0.02, 0.38, 0.13), (14, 14, 14), 0.01)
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
    # The knot leaves the second handle hanging down the near side of the post.
    blue = material("Blue plastic handle", (0.1, 0.4, 0.8), (6, 6, 6), 0.005, 0.4)
    knot_y = -side / 2 - 1.2
    _ball("Post knot", (-side / 2, knot_y, h), 1.5, cord)
    spare = beveled_cylinder(
        "Spare handle",
        (-side / 2, knot_y, h - 3 - d["handle_length"] / 2),
        d["handle_radius"],
        d["handle_length"],
        blue,
    )
    if mesh_bounds(spare)[1][1] > -side / 2 + 0.01:
        raise ValueError("The spare handle must hang clear of the post")
    _limb("Rope tail", (-side / 2, knot_y, h), (-side / 2, knot_y, h - 3.5), d["rope_radius"], cord)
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
        blue,
        horizontal=True,
    )
    check_length("Handle starts at the rope end", round(mesh_bounds(handle)[0][0], 4), d["span"])
    print(f"Rope {d['rope']:g} cm: {d['wrap']:g} cm round the post ({turn:g} cm turn), {d['span']:g} cm free")
    return handle


def _ribbon(d):
    """Hang the ribbon at the middle of the free rope, found by folding the rope back to the post."""
    h, mid = d["line_height"], d["span"] / 2
    strip = material("Red ribbon", (0.9, 0.05, 0.12), (10, 10, 10), 0.003, 0.35)
    # The knot takes ribbon_knot; the rest hangs as two equal tails.
    tail = (d["ribbon_length"] - d["ribbon_knot"]) / 2
    bounds = []
    for lean in (-1, 1):
        part = box("Ribbon tail", (mid, 0, h - tail / 2), (d["ribbon_width"], 0.15, tail), strip, 0.03)
        part.rotation_euler.y = lean * 0.16
        part.location.x -= lean * tail / 2 * sin(0.16)
        bpy.context.view_layer.update()
        bounds.append(mesh_bounds(part))
    box("Ribbon knot", (mid, 0, h), (2, 2, 2), strip, 0.5)
    x0, x1 = min(b[0][0] for b in bounds), max(b[0][1] for b in bounds)
    z0 = min(b[2][0] for b in bounds)
    check_length("Ribbon at middle of free rope", round((x0 + x1) / 2, 3), d["span"] / 2)
    if z0 < 10:
        raise ValueError("Keep the ribbon well off the ground")
    print(
        f"Ribbon {d['ribbon_length']:g} cm long, two tails of {tail:g} cm, at {mid:g} cm from the post, lowest point {z0:.1f} cm above ground"
    )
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
    shoe = material("Purple shoe", (0.42, 0.28, 0.7), (6, 6, 6), 0.005, 0.5)
    trouser = material("Blue cotton trousers", (0.1, 0.32, 0.68), (6, 6, 6), 0.005)
    jacket = material("Green cotton jacket", (0.2, 0.55, 0.3), (6, 6, 6), 0.005)
    skin = material("Skin", (0.85, 0.62, 0.5), (8, 8, 8), 0.003, 0.5)
    hair = material("Brown hair", (0.2, 0.09, 0.04), (8, 8, 8), 0.01, 0.7)
    foot_x = mark + d["foot_length"] / 2 + d["mark_width"] / 2
    toe = None
    for side in (-1, 1):
        y = side * d["foot_gap"] / 2
        foot = box("Shoe", (foot_x, y, 3), (d["foot_length"], d["foot_width"], 6), shoe, 1.2)
        toe = mesh_bounds(foot)[0][0]
        _limb("Leg", (foot_x + 5, y, 5), (foot_x + 3, y * 0.8, d["leg_height"]), 4.2, trouser)
    check_length("Toes against the mark", round(toe, 4), round(mark + d["mark_width"] / 2, 4))
    top, hip = d["child_height"], d["leg_height"]
    torso_x, head_radius = foot_x + 3, 10.5
    neck = top - 2 * head_radius
    box("Jacket", (torso_x, 0, (hip + neck) / 2 - 2), (15, 25, neck - hip + 2), jacket, 6)
    _limb("Neck", (torso_x, 0, neck - 5), (torso_x, 0, neck + 4), 3.6, skin)
    _ball("Head", (torso_x - 1.5, 0, top - head_radius), head_radius, skin, (0.95, 0.9, 1))
    _ball("Hair", (torso_x + 1.2, 0, top - head_radius + 1.8), head_radius, hair, (0.97, 0.98, 0.94))
    _ball(
        "Eye", (torso_x - 7, -7.6, top - head_radius + 0.5), 1.2, material("Dark eye", (0.02, 0.02, 0.03), (1, 1, 1), 0)
    )
    grip = Vector((hand_x + d["handle_length"] / 2 + 2, 0, h))
    elbow = Vector((torso_x + 1, -13, h - 1))
    shoulder = Vector((torso_x, -13, neck - 7))
    _limb("Sleeve", shoulder, elbow, 3.4, jacket)
    _ball("Shoulder", shoulder, 3.6, jacket)
    _ball("Elbow", elbow, 3.4, jacket)
    _limb("Forearm", elbow, grip, 2.6, skin)
    _ball("Fist", grip, 3.6, skin, (1.15, 1, 1))
    gap = mark + d["mark_width"] / 2 - d["span"]
    print(f"Toes {gap:g} cm behind the rope end, against the mark, handle held {h:g} cm above the ground")
    return mark_box


def _lane(d):
    """Check that the widest swing fits into the free lane beside the rope."""
    if d["swing"] >= d["lane_half"]:
        raise ValueError("Keep the lane wider than the swing of the rope")
    if not 0 < d["hand_width"] < d["mark_length"]:
        raise ValueError("Keep the hand movement narrower than the toe mark")
    print(f"Hand moves {d['hand_width']:g} cm from side to side, {d['mark_length']:g} cm toe mark")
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
