"""Build the pencil-mounted weather vane and check its pivot and card clearance.

Purpose: Give the illustrator the upright straw, arrow, eraser pivot and clay support at working scale.
Scope: Read centimetres from out/geometry.json. A fixed pivot offset represents one balanced straw. The real
    balance point depends on materials and is found by the child before asking an adult to insert the pin.
Usage: Run make model wind-vane or make render wind-vane from the repository root.
Outputs: Add the weather vane to the shared studio and report the bore, buried point and sweep clearances.
Failure: Raise ValueError if the pin does not fit the bore and eraser, or either card reaches the support.
Used by: The shared Blender studio for model checks and illustrated editions of the weather vane.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, length, finish, *, horizontal=False):
    """Add a straight round part or cutter at the specified centre."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=length, location=location, rotation=(0, pi / 2 if horizontal else 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    if finish is not None:
        obj.data.materials.append(finish)
    return obj


def _bore(body, cutter):
    """Remove a cylindrical opening from the straw and discard its cutter."""
    modifier = body.modifiers.new(cutter.name, "BOOLEAN")
    modifier.object = cutter
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _card(name, outline, centre_z, thickness, finish):
    """Extrude a thin vertical polygon with visible cut edges."""
    vertices = [(x, y, centre_z + z) for y in (0, thickness) for x, z in outline]
    n = len(outline)
    faces = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, i + n, j + n, j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _tape(name, span, centre_z, straw_radius, half_height, finish):
    """Lay a strip of tape over the front of the straw and down to the card on both sides."""
    reach = straw_radius + 0.02
    arc = [(-reach * cos(a), reach * sin(a)) for a in [pi * i / 16 - pi / 2 for i in range(1, 16)]]
    profile = [(-0.02, -half_height), (-0.02, -reach - 0.12), *arc, (-0.02, reach + 0.12), (-0.02, half_height)]
    vertices = [(x, y, centre_z + z) for x in span for y, z in profile]
    n = len(profile)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)])
    mesh.update()
    mesh.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, mesh))


def assemble() -> None:
    """Check that the rotating parts clear the support all the way around."""
    d = dimensions()
    pencil_r, straw_r, pin_r = d["pencil_diameter"] / 2, d["straw_diameter"] / 2, d["pin_diameter"] / 2
    eraser_top = d["pencil_height"]
    straw_z = eraser_top + straw_r
    pin_top = straw_z + straw_r + d["head_clearance"]
    pin_bottom = pin_top - d["pin_length"]
    nose_outer, nose_inner = [x - d["pivot_offset"] for x in d["nose_span"]]
    tail_inner, tail_outer = [x - d["pivot_offset"] for x in d["tail_span"]]
    if not pin_r < d["pivot_hole"] / 2 < straw_r or not eraser_top - d["eraser_height"] < pin_bottom < eraser_top:
        raise ValueError("The pin must turn in the bore and its point must stay inside the eraser")
    if min(-nose_inner, tail_inner) <= pencil_r or d["head_clearance"] <= 0:
        raise ValueError("Both cards and the straw must clear the stationary pencil")
    if not isclose(tail_outer - nose_outer, d["straw_length"], abs_tol=0.0001):
        raise ValueError("The arrow and tail must terminate at the ends of the straw")

    straw_finish = material("Teal paper straw", (0.024, 0.34, 0.29), (14, 14, 3), 0.01)
    straw_midpoint = (-d["pivot_offset"], 0, straw_z)
    straw = _cylinder("Straw", straw_midpoint, straw_r, d["straw_length"], straw_finish, horizontal=True)
    inner_radius = straw_r - d["straw_wall"]
    _bore(straw, _cylinder("Axial opening", straw_midpoint, inner_radius, d["straw_length"] + 1, None, horizontal=True))
    _bore(straw, _cylinder("Pin hole", (0, 0, straw_z), d["pivot_hole"] / 2, 1, None))
    inverse = straw.matrix_world.inverted()
    down = inverse.to_3x3() @ Vector((0, 0, -1))
    bore_centre = inverse @ Vector((0, 0, pin_top + 0.1))
    beside_bore = inverse @ Vector((0, d["pivot_hole"], pin_top + 0.1))
    if straw.ray_cast(bore_centre, down, distance=1)[0] or not straw.ray_cast(beside_bore, down, distance=1)[0]:
        raise ValueError("The evaluated straw must have a clear pivot and an intact wall beside it")

    peach = material("Orange card", (0.84, 0.28, 0.12), (9, 9, 9), 0.011)
    gold = material("Yellow card", (0.95, 0.60, 0.08), (9, 9, 9), 0.011)
    nose_h, tail_h = d["nose_height"] / 2, d["tail_height"] / 2
    _card(
        "Arrow point",
        [(nose_outer, 0), (nose_inner, -nose_h), (nose_inner, nose_h)],
        straw_z,
        d["card_thickness"],
        peach,
    )
    _card(
        "Broad tail",
        [(tail_inner, -tail_h), (tail_outer, -tail_h), (tail_outer, tail_h), (tail_inner, tail_h)],
        straw_z,
        d["card_thickness"],
        gold,
    )
    # Pale strips run over the straw and hold it on each card.
    pale = material("Pale tape", (0.93, 0.84, 0.55), (9, 9, 9), 0.004)
    _tape("Tape on the arrow", (nose_outer + 1.75, nose_outer + 2.65), straw_z, straw_r, 0.85, pale)
    _tape(
        "Tape on the tail",
        ((tail_inner + tail_outer) / 2 - 0.6, (tail_inner + tail_outer) / 2 + 0.6),
        straw_z,
        straw_r,
        1.2,
        pale,
    )

    yellow = material("Pencil lacquer", (0.87, 0.48, 0.10), (4, 4, 4), 0.005)
    rubber = material("Pink eraser", (0.65, 0.32, 0.28), (5, 5, 5), 0.005)
    steel = material("Pin", (0.68, 0.75, 0.78), (1, 1, 1), 0, 0.27)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.72
    wood_top = eraser_top - d["eraser_height"]
    wood_bottom = 0.3
    _cylinder("Unsharpened pencil", (0, 0, (wood_top + wood_bottom) / 2), pencil_r, wood_top - wood_bottom, yellow)
    _cylinder("Ferrule", (0, 0, wood_top - 0.32), pencil_r + 0.03, 0.65, steel)
    _cylinder("Eraser", (0, 0, eraser_top - d["eraser_height"] / 2), pencil_r, d["eraser_height"], rubber)
    _cylinder("Pin shaft", (0, 0, (pin_top + pin_bottom) / 2), pin_r, d["pin_length"], steel)
    _cylinder("Pin head", (0, 0, pin_top + 0.05), 0.15, 0.1, steel)

    clay = material("Blue clay", (0.16, 0.27, 0.49), (7, 5, 9), 0.012, 0.79)
    stand_top = d["stand_height"]
    stand = _cylinder("Clay support", (0, 0, stand_top / 2), d["stand_diameter"] / 2, stand_top, clay)
    edge = stand.modifiers.new("Rounded edge", "BEVEL")
    edge.width, edge.segments = 0.7, 8
    for face in stand.data.polygons:
        face.use_smooth = True
    if not wood_bottom < stand_top < straw_z - tail_h:
        raise ValueError("Embed the pencil in the clay and keep it clear of the vane")
    print(
        f"Pin embedment {eraser_top - pin_bottom:.2f} cm, diametral play {d['pivot_hole'] - 2 * pin_r:.3f} cm, "
        f"head slack {d['head_clearance']:.2f} cm, nearest card {min(-nose_inner, tail_inner) - pencil_r:.2f} cm, "
        f"stake embedment {stand_top - wood_bottom:.2f} cm."
    )

    table = material("Pale cool tabletop", (0.58, 0.69, 0.70), (8, 8, 10), 0.006)
    box("Table", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-20, -23, 36), (0, 0, 9), 11800, 25)
    light((17, 15, 30), (0, 0, 10), 7600, 20)
