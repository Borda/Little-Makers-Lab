"""Assemble the tabletop feeding comparison and check the paper and tool geometry.

Purpose: Give the bird beaks card a dimensioned view of the shared start arrangement.
Scope: Read centimetres from the geometry prepared by the lab builder. Model the shallow tray, folded paper strips,
    receiving bowl, clothes peg and tablespoon as separate parts. The finished meshes establish placement only.
Usage: Run make model bird-beaks or make render bird-beaks from the repository root.
Outputs: Populate the Blender scene for export and print the measurements used to check the arrangement.
Failure: Reject overlapping strips, inconsistent dimensions or a receiving bowl that is too narrow before scene export.
Used by: The Little Makers Lab Blender studio when building the standalone card or its chapter opening.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, surface):
    """Place an inspectable part in the active scene collection."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(surface)
    return obj


def _dish(name, center, size, profile, surface):
    """Build a continuous shell from a radial section, including a flat outer base and inner floor."""
    segments = 48
    angles = [i * 2 * pi / segments for i in range(segments)]
    x, y = center
    width, depth = size
    vertices = [
        (x + radius * width * cos(angle) / 2, y + radius * depth * sin(angle) / 2, z)
        for radius, z in profile
        for angle in angles
    ]
    faces = [tuple(reversed(range(segments)))]
    for ring in range(len(profile) - 1):
        offset = ring * segments
        for i in range(segments):
            end = (i + 1) % segments
            faces.append((offset + i, offset + end, offset + end + segments, offset + i + segments))
    faces.append(tuple(range(len(vertices) - segments, len(vertices))))
    dish = _mesh(name, vertices, faces, surface)
    for face in dish.data.polygons[1:-1]:
        face.use_smooth = True
    return dish


def _strip(x, y, base, d, paper):
    """Fold a strip at the midpoint without changing its cut length."""
    rise = d["strip_rise"]
    run = sqrt((d["strip_length"] / 2) ** 2 - rise**2)
    width = d["strip_width"] / 2
    thickness = d["paper_thickness"]
    vertices = [
        (x + side, y + offset, base + z + delta)
        for delta in (0, thickness)
        for offset, z in ((-run, 0), (0, rise), (run, 0))
        for side in (-width, width)
    ]
    faces = [
        (0, 2, 3, 1),
        (2, 4, 5, 3),
        (6, 7, 9, 8),
        (8, 9, 11, 10),
        (0, 1, 7, 6),
        (5, 4, 10, 11),
        (0, 6, 8, 2),
        (2, 8, 10, 4),
        (1, 3, 9, 7),
        (3, 5, 11, 9),
    ]
    return _mesh("Folded paper worm", vertices, faces, paper)


def _peg(x, y, length, wood, steel):
    """Build the two closed wooden jaws and the metal spring visible from above."""
    profile = [
        (0, 0),
        (0.18, 0),
        (0.34, 0.13),
        (0.50, 0.38),
        (1, 0.84),
        (1, 1.35),
        (0.50, 0.98),
        (0.22, 0.64),
        (0, 0.38),
    ]
    jaws = []
    for side in (-1, 1):
        vertices = [(x + fraction * length, y + side * offset, z) for z in (0, 1) for fraction, offset in profile]
        count = len(profile)
        faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
        faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
        if side < 0:
            faces = [tuple(reversed(face)) for face in faces]
        jaw = _mesh("Wooden peg jaw", vertices, faces, wood)
        bevel = jaw.modifiers.new("Soft edges", "BEVEL")
        bevel.width = 0.045
        bevel.segments = 3
        jaws.append(jaw)
    for z in (0.45, 0.65, 0.85):
        bpy.ops.mesh.primitive_torus_add(location=(x + 0.40 * length, y, z), major_radius=0.46, minor_radius=0.11)
        bpy.context.object.name = "Steel spring coil"
        bpy.context.object.data.materials.append(steel)
    return jaws


def _bounds(obj):
    """Read the centimetre limits of the final mesh after bevels."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_fit(d, tray, strips, bowl, jaws, spoon, handle):
    """Verify distinct setup pieces and their shared size and contact constraints."""

    def equal(label, actual, expected):
        """Allow for Blender's single-precision mesh coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    (left, right), (front, back), (_, floor) = _bounds(tray)
    rim = d["tray_rim"]
    if len(strips) != 30:
        raise ValueError("The tray must hold the 30 strips used by the card")
    boxes = []
    for strip in strips:
        x, y, z = bounds = _bounds(strip)
        if not left + rim < x[0] < x[1] < right - rim or not front + rim < y[0] < y[1] < back - rim:
            raise ValueError("A paper worm crosses the tray rim")
        if any(x[0] < px[1] and x[1] > px[0] and y[0] < py[1] and y[1] > py[0] for px, py, _ in boxes):
            raise ValueError("Paper worms overlap in the starting setup")
        boxes.append(bounds)
        equal("Worm feet on tray", z[0], floor)
        equal("Strip width", x[1] - x[0], d["strip_width"])
        equal(
            "Folded strip cut length",
            (strip.data.vertices[2].co - strip.data.vertices[0].co).length * 2,
            d["strip_length"],
        )
        equal("Strip rise", z[1] - floor - d["paper_thickness"], d["strip_rise"])

    bowl_x, _, bowl_z = _bounds(bowl)
    equal("Bowl base on table", bowl_z[0], 0)
    equal("Bowl diameter", bowl_x[1] - bowl_x[0], d["bowl_diameter"])
    bowl_opening = (bowl.data.vertices[4 * 48].co - bowl.data.vertices[4 * 48 + 24].co).length
    if bowl_x[0] <= right or bowl_opening < d["strip_length"]:
        raise ValueError("The receiving bowl must stand clear of the tray and admit a whole strip")

    for jaw in jaws:
        jaw_x, jaw_y, jaw_z = _bounds(jaw)
        equal("Peg length", jaw_x[1] - jaw_x[0], d["peg_length"])
        equal("Peg resting on table", jaw_z[0], 0)
        if jaw_y[1] >= front:
            raise ValueError("The peg crosses the tray in the resting arrangement")
    equal("Closed jaws touch", _bounds(jaws[1])[1][0], _bounds(jaws[0])[1][1])
    head_x, head_y, head_z = _bounds(spoon)
    equal("Spoon head length", head_x[1] - head_x[0], d["spoon_head"][0])
    equal("Spoon head width", head_y[1] - head_y[0], d["spoon_head"][1])
    equal("Spoon resting on table", head_z[0], 0)
    if _bounds(handle)[0][0] >= head_x[1] or head_y[1] >= front:
        raise ValueError("The spoon handle must join the head and the spoon must sit clear of the tray")
    print(
        f"Beak setup verified: {len(strips)} folded strips, {d['strip_length']:g} × {d['strip_width']:g} cm, "
        f"{bowl_opening:g} cm bowl opening, {d['peg_length']:g} cm peg and "
        f"{d['spoon_head'][0]:g} × {d['spoon_head'][1]:g} cm spoon head"
    )


def assemble() -> None:
    """Arrange the tabletop and use the same source dimensions to verify its meshes."""
    d = dimensions()
    teal = material("Teal tray", (0.025, 0.37, 0.33), (9, 9, 9), 0.004)
    paper = material("Orange paper", (0.91, 0.26, 0.062), (25, 25, 25), 0.004)
    yellow = material("Golden stoneware", (0.92, 0.55, 0.093), (10, 10, 10), 0.006, 0.30)
    wood = material("Beech peg", (0.60, 0.32, 0.14), (3, 35, 35), 0.012)
    steel = material("Brushed steel", (0.57, 0.67, 0.73), (3, 96, 96), 0.003, 0.24)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.68
    tabletop = material("Blue tabletop", (0.31, 0.55, 0.70), (8, 8, 8), 0.008)

    x = -6
    width, depth = d["tray"]
    floor, rim = d["tray_floor"], d["tray_rim"]
    tray = box("Shallow tray floor", (x, 0, floor / 2), (width, depth, floor), teal, 0.14)
    for side in (-1, 1):
        box("Long tray rim", (x, side * (depth - rim) / 2, floor + rim / 2), (width, rim, rim), teal, 0.19)
        box("Short tray rim", (x + side * (width - rim) / 2, 0, floor + rim / 2), (rim, depth - rim, rim), teal, 0.19)
    columns, rows = d["strip_grid"]
    strips = [
        _strip(x + (column - (columns - 1) / 2) * 2.15, (row - (rows - 1) / 2) * 5.85, floor, d, paper)
        for row in range(rows)
        for column in range(columns)
    ]
    height = d["bowl_height"]
    bowl = _dish(
        "Receiving bowl",
        (13.5, 1.5),
        (d["bowl_diameter"],) * 2,
        [(0.62, 0), (0.75, 0.16), (0.90, 0.85), (1, height), (0.94, height), (0.84, 0.92), (0.62, 0.35)],
        yellow,
    )
    jaws = _peg(-16.5, -12.4, d["peg_length"], wood, steel)
    spoon_x, spoon_y = 0, -13.1
    spoon = _dish(
        "Tablespoon head",
        (spoon_x, spoon_y),
        d["spoon_head"],
        [(0.14, 0), (0.54, 0.16), (0.82, 0.36), (1, 0.70), (0.96, 0.77), (0.77, 0.42), (0.15, 0.14)],
        steel,
    )
    handle = box(
        "Tablespoon handle", (spoon_x + d["spoon_head"][0] / 2 + 5.2, spoon_y, 0.70), (11.8, 0.9, 0.18), steel, 0.08
    )
    _check_fit(d, tray, strips, bowl, jaws, spoon, handle)
    box("Tabletop", (0, 0, -1), (160, 160, 2), tabletop, 0.20)
    for position, power, size in [((-20, -12, 35), 15500, 25), ((22, 14, 28), 7000, 18)]:
        light(position, (0, 0, 0), power, size)
