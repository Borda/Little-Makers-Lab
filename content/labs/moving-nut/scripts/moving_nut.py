"""Assemble the card stand, the bolt and the travelling nut for the opening illustration.

Purpose: Show a bolt that cannot turn in its slot and a nut with a visible mark that counts full turns along a scale.
Scope: Use nominal M10 dimensions in centimetres and check the available axial travel against the rendered thread and
    the folded card stand. The nut bore uses a reference envelope. The mesh does not reproduce manufactured internal
    thread tolerances, card stiffness or glue.
Usage: Run make model moving-nut or make render moving-nut from the repository root.
Outputs: Populate the shared Blender scene with the marked fastener in its stand, with the nut at zero.
Failure: Input geometry outside the thread, a head that can turn in its slot or a nut that meets the stand stops
    generation before saving.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from math import acos, cos, degrees, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _axial_hardware(name, left, depth, width, bore, axis, finish, phase=pi / 6):
    """Build a closed hexagonal prism, hollow when a shaft passes through it."""
    radius = width / sqrt(3)
    rings = [(left, radius), (left + depth, radius)]
    if bore:
        rings.extend([(left + depth, bore), (left, bore)])
    vertices = [
        (x, sin(i * pi / 3 + phase) * r, axis + cos(i * pi / 3 + phase) * r) for x, r in rings for i in range(6)
    ]
    faces = [
        (
            ring * 6 + i,
            ((ring + 1) % len(rings)) * 6 + i,
            ((ring + 1) % len(rings)) * 6 + (i + 1) % 6,
            ring * 6 + (i + 1) % 6,
        )
        for ring in range(len(rings) if bore else 1)
        for i in range(6)
    ]
    if not bore:
        faces.extend([tuple(range(6)), tuple(reversed(range(6, 12)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Soft galvanised edges", "BEVEL")
    bevel.width = 0.035
    bevel.segments = 3
    return part


def _bolt_thread(left, axis, length, pitch, root, crest, finish):
    """Sweep a single triangular ridge along the cylindrical bolt shank."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=80, radius=root, depth=length, location=(left + length / 2, 0, axis), rotation=(0, pi / 2, 0)
    )
    shaft = bpy.context.object
    shaft.name = "Bolt shank"
    shaft.data.materials.append(finish)
    ridge_length = length - pitch
    count = round(ridge_length / pitch * 36)
    vertices = []
    for i in range(count + 1):
        advance = ridge_length * i / count
        angle = 2 * pi * advance / pitch
        for offset, radius in ((0, root), (pitch / 2, crest), (pitch, root)):
            vertices.append((left + advance + offset, cos(angle) * radius, axis + sin(angle) * radius))
    faces = [(3 * i + j, 3 * (i + 1) + j, 3 * (i + 1) + j + 1, 3 * i + j + 1) for i in range(count) for j in (0, 1)]
    mesh = bpy.data.meshes.new("Helical ridge")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ridge = bpy.data.objects.new("Helical ridge", mesh)
    bpy.context.collection.objects.link(ridge)
    ridge.data.materials.append(finish)
    return shaft, ridge


def _slotted_wall(d, name, x, slot, finish):
    """Stand a wall across the bolt with a slot open at the top."""
    card, across, height = d["card"], d["tray"][1], d["end_height"]
    wide, deep = slot
    low, arm = height - deep, (across - wide) / 2
    box(f"{name} below the slot", (x, 0, low / 2), (card, across, low), finish, 0)
    for side in (-1, 1):
        box(f"{name} arm", (x, side * (wide + arm) / 2, low + deep / 2), (card, arm, deep), finish, 0)


def _stand(d, blue, orange):
    """Fold the tray and tie the head wall round it on the plate."""
    card, (length, across) = d["card"], d["tray"]
    wall = length + d["lock_gap"]
    plate_long, plate_wide = d["plate"]
    box("Plate", (wall - plate_long / 2, 0, -card), (plate_long, plate_wide, card), orange, 0)
    box("Tray floor", (length / 2, 0, 0), (length, across, card), blue, 0)
    for x in (-card / 2, length + card / 2):
        _slotted_wall(d, "Tray end", x, d["shank_slot"], blue)
    _slotted_wall(d, "Head wall", wall + card / 2, d["head_slot"], orange)
    flap_long, flap_high = d["flap"]
    for side in (-1, 1):
        y = side * (across + card) / 2
        box("Tray side", (length / 2, y, d["side_height"] / 2), (length, card, d["side_height"]), blue, 0)
        for x in (1.5 * card, length - 1.5 * card):
            tab = (x, side * (across - d["tab"]) / 2, d["side_height"] / 2)
            box("Glued tab", tab, (card, d["tab"], d["side_height"]), blue, 0)
        flap = (wall - flap_long / 2, y + side * card, flap_high / 2)
        box("Flap round the tray", flap, (flap_long, card, flap_high), orange, 0)


def _scale(d, paper, ink):
    """Glue the millimetre scale with its zero under the left side of the nut."""
    long, high = d["strip"]
    y = -d["tray"][1] / 2 - 3 * d["card"]
    top, zero = d["side_height"], d["start"]
    box("Paper scale", (zero - d["strip_zero"] + long / 2, y, top - high / 2), (long, d["card"], high), paper, 0)
    front, marks = y - d["card"] / 2, []
    for mm in range(31):
        size = 0.42 if mm % 10 == 0 else 0.3 if mm % 5 == 0 else 0.2
        spot = (zero + mm / 10, front - 0.002, top - size / 2)
        marks.append(box(f"Mark {mm} mm", spot, (0.022, 0.004, size), ink, 0))
    for mm in range(0, 31, 10):
        bpy.ops.object.text_add()
        digit = bpy.context.object
        digit.name = f"Number {mm}"
        digit.data.body = str(mm)
        digit.data.size = 0.5
        digit.data.materials.append(ink)
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        digit.rotation_euler.x = pi / 2
        digit.location = (zero + mm / 10, front - 0.003, top - 0.73)
    return marks


def _limits(part, axis):
    """Return the lowest and highest corner of a placed mesh along one axis."""
    values = [(part.matrix_world @ vertex.co)[axis] for vertex in part.data.vertices]
    return min(values), max(values)


def _check_hold(d, head):
    """Show that the slot carries the head and stops it from turning."""
    wide, corners = d["head_slot"][0], d["head_width"] * 2 / sqrt(3)
    left, right = _limits(head, 0)
    wall = d["tray"][0] + d["lock_gap"]
    if not d["head_width"] < wide < corners:
        raise ValueError("The slot must take two flat sides of the head and stop its corners")
    if not left < wall < wall + d["card"] < right:
        raise ValueError("The head must reach through the head wall")
    if _limits(head, 2)[0] < d["end_height"] - d["head_slot"][1]:
        raise ValueError("The head must not sit on the bottom of its slot, because the shank carries the bolt")
    lash = 30 - degrees(acos(wide / corners))
    print(f"Head slot: {wide:g} cm for {d['head_width']:g} cm, the head can rock {lash:.1f} degrees at most")
    print(f"That moves the nut by {10 * d['pitch'] * lash / 360:.2f} mm")


def _check_travel(d, nut, ridge, marks):
    """Compare every whole-turn reading with the thread, the stand and the printed scale."""
    length, across = d["tray"]
    start, end = _limits(ridge, 0)
    left, right = _limits(nut, 0)
    corner = d["nut_width"] / sqrt(3)
    if d["axis_height"] - corner < d["card"] or corner > across / 2:
        raise ValueError("The nut needs room to turn in the tray")
    if not _limits(nut, 2)[0] < d["side_height"] < d["axis_height"]:
        raise ValueError("The scale must meet the side of the nut and leave the nut in view")
    if length + d["card"] - d["shortest_thread"] >= -d["card"]:
        raise ValueError("The shortest bolt must reach through the left slot")
    for turns in (0, *d["turns"], d["station"] / d["pitch"]):
        way = turns * d["pitch"]
        if not max(start, 2 * d["card"]) < left + way < right + way < min(end, length - 2 * d["card"]):
            raise ValueError(f"Nut leaves the thread or meets the stand at {turns:g} turns")
        if length - left - way > d["shortest_thread"]:
            raise ValueError(f"Nut leaves the shortest thread at {turns:g} turns")
        print(f"Nut fit verified: {turns:.4g} turns, {10 * way:g} mm travel, {length - right - way:.2f} cm to the end")
    zero = sum(_limits(marks[0], 0)) / 2
    if not isclose(zero, left, abs_tol=0.0001):
        raise ValueError("Zero must lie under the left side of the nut")
    print(
        f"Clearance: nut corner {d['axis_height'] - corner:.2f} cm above the tray, {across / 2 - corner:.2f} cm to the scale wall"
    )


def assemble() -> None:
    """Show the nut at zero, before the child has turned it."""
    d = dimensions()
    length, pitch, axis = d["thread_length"], d["pitch"], d["axis_height"]
    head_left = d["tray"][0] + d["card"]
    left = head_left - length
    root, crest = d["root_radius"], d["crest_radius"]
    grain = (15, 16, 31)
    steel = material("Galvanised steel", (0.50, 0.56, 0.61), (32, 32, 32), 0.006, 0.30)
    steel.metallic = 0.7
    brass = material("Yellow zinc coated steel", (0.80, 0.52, 0.12), (32, 32, 32), 0.004, 0.32)
    brass.metallic = 0.6
    red = material("Red washable ink", (0.62, 0.05, 0.02), (1, 1, 1), 0)
    ink = material("Black printed ink", (0.02, 0.05, 0.09), (1, 1, 1), 0)
    paper = material("White scrap paper", (0.93, 0.92, 0.86), (15, 15, 15), 0.004)
    _stand(
        d,
        material("Blue cardstock", (0.09, 0.42, 0.72), grain, 0.006),
        material("Orange cardstock", (0.92, 0.38, 0.09), grain, 0.006),
    )
    marks = _scale(d, paper, ink)
    head = _axial_hardware("Bolt head", head_left, d["head_depth"], d["head_width"], 0, axis, steel, 0)
    shaft, ridge = _bolt_thread(left, axis, length, pitch, root, crest, steel)
    bore = crest * 2 / sqrt(3)
    nut = _axial_hardware("Travelling nut", d["start"], d["nut_depth"], d["nut_width"], bore, axis, brass)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=1, location=(d["start"] + d["nut_depth"] / 2, 0, axis + d["nut_width"] / 2)
    )
    dot = bpy.context.object
    dot.name = "Turn-count dot"
    dot.scale = (0.2, 0.2, 0.028)
    dot.data.materials.append(red)

    bpy.context.view_layer.update()
    shaft_left, shaft_right = _limits(shaft, 0)
    if not (root < bore * cos(pi / 6) < d["nut_width"] / 2 and isclose(shaft_right - shaft_left, length, abs_tol=1e-5)):
        raise ValueError("The chosen nut envelope or shank does not match the bolt")
    rest = d["end_height"] - d["shank_slot"][1] + crest
    if not (isclose(rest, axis) and 2 * crest < d["shank_slot"][0] < d["head_width"]):
        raise ValueError("The shank must rest in both narrow slots and the head must stay outside")
    _check_hold(d, head)
    _check_travel(d, nut, ridge, marks)

    surface = material("Muted aubergine worktop", (0.28, 0.21, 0.34), (11, 11, 11), 0.008)
    box("Table", (1.5, 0, -0.5 - 1.5 * d["card"]), (80, 60, 1), surface, 0.04)
    light((-4, -5, 9), (1.5, 0, 1), 1120, 7)
    light((6, 4, 6), (1.5, 0, 1), 650, 6)
