"""Model the paper lock on a shoebox and check which settings let the key fall inside.

Purpose: Give the cover artist a dimensioned assembly and verify the four settings used in the guide.
Scope: Dimensions are centimetres from the isolated lab's out/geometry.json. A card mat lies on a shoebox lid over one
    square opening. Two card bolts cross above it, each held by two glued straps and stopped by its folded handles.
    A flat key travels vertically. The fit checks cover the rigid mesh and the intended straight path. They do not
    model bending, friction or hand placement.
Usage: Run make model paper-lock or make lab paper-lock from the repository root.
Outputs: Populate the shared Blender studio with the checked box, lock and key, and report passage by setting.
Failure: Invalid dimensions, a bolt that misses its stop or an unexpected obstruction stop the build.
Used by: The local paper-lock model and illustrated export workflows.
"""

from itertools import product
from math import isclose, pi

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, stock, level=0.0):
    """Turn points and faces into one part of the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location.z = level
    obj.data.materials.append(stock)
    return obj


def _plate(name, sides, width, opening, thickness, level, stock):
    """Make a sheet with a cut-through square opening at the origin.

    sides gives the distance from the opening's centre to the left and right edge.
    """
    half = opening / 2
    if not 0 < half < min(*sides, width / 2):
        raise ValueError(f"{name} opening must fit inside the sheet.")
    outer = [(-sides[0], -width / 2), (sides[1], -width / 2), (sides[1], width / 2), (-sides[0], width / 2)]
    inner = [(-half, -half), (half, -half), (half, half), (-half, half)]
    vertices = [(x, y, z) for z in (0, thickness) for ring in (outer, inner) for x, y in ring]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.extend(
            [
                (j, i, 4 + i, 4 + j),
                (8 + i, 8 + j, 12 + j, 12 + i),
                (i, j, 8 + j, 8 + i),
                (4 + j, 4 + i, 12 + i, 12 + j),
            ]
        )
    return _mesh(name, vertices, faces, stock, level)


def _prism(name, outline, depth, stock):
    """Extrude an outline in the x-z plane into a flat part of the given depth."""
    count = len(outline)
    vertices = [(x, y, z) for y in (-depth / 2, depth / 2) for x, z in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    return _mesh(name, vertices, faces, stock)


def _strap(name, d, rise, stock):
    """Bend one card strip over a bolt: two flat feet and a raised middle."""
    half, inner, t = d["strap"][0] / 2, d["strap"][0] / 2 - d["strap_foot"], d["thickness"]
    edge = (d["bolt_width"] / 2 + inner) / 2
    lower = [(-half, 0), (-inner, 0), (-edge, rise), (edge, rise), (inner, 0), (half, 0)]
    return _prism(name, lower + [(x, z + t) for x, z in reversed(lower)], d["strap"][1], stock)


def _bounds(obj):
    """Measure world bounds from the current evaluated mesh."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners, strict=True))


def _apart(first, second):
    """Return the largest gap between two parts along one axis.

    A negative value means that they overlap.
    """
    return max(max(a[0] - b[1], b[0] - a[1]) for a, b in zip(_bounds(first), _bounds(second), strict=True))


def _letter(body, center, size, stock, rotation=(0, 0, 0), parent=None):
    """Mark a card part and return the mark, so that it can move with the part."""
    text = bpy.data.curves.new(body, "FONT")
    text.body = body
    text.size = size
    text.align_x = "CENTER"
    text.align_y = "CENTER"
    obj = bpy.data.objects.new(body, text)
    bpy.context.collection.objects.link(obj)
    obj.location = center
    obj.rotation_euler = rotation
    obj.parent = parent
    obj.data.materials.append(stock)
    return obj


def _bolt(name, marks, d, level, stock, ink):
    """Make one bolt with its window at the origin, the short side to the right and a raised handle at each end."""
    short, long = d["bolt_sides"]
    t, tall = d["thickness"], d["bolt_handle"]
    plate = _plate(f"Bolt {name}", (long, short), d["bolt_width"], d["bolt_window"], t, level, stock)
    handles = []
    for side, reach, mark in ((-1, long, marks[0]), (1, short, marks[1])):
        x = side * (reach + t / 2)
        handle = box(f"Card handle {mark}", (x, 0, tall / 2), (t, d["bolt_width"], tall), stock, 0)
        handle.parent = plate
        handles.append(handle)
        for face in (-1, 1):
            spot = (x + face * (t / 2 + 0.004), 0, tall / 2)
            _letter(mark, spot, 0.95, ink, (pi / 2, 0, face * pi / 2), plate)
    # The letter sits where the bolt stays in view at setting 1: outside the strap at the end with handle 2.
    outside = d["strap_offset"] + d["strap"][1] / 2 + d["bolt_travel"] / 2
    spot = (d["bolt_travel"] / 2 - long if name == "A" else outside - d["bolt_travel"], 0, t + 0.004)
    _letter(name, spot, 1.4, ink, (0, 0, pi / 2 if name == "B" else 0), plate)
    return plate, handles


def _settings(d, sheets, bolts, straps, key):
    """Check every stop and clearance, then follow the straight path of the key for each pair of settings."""
    (across, across_handles), (along, along_handles) = bolts
    lip = _bounds(along)[2][1]
    half, slim = d["key"][0] / 2, d["thickness"] / 2
    down = Vector((0, 0, -1))
    for a, b in product((1, 2), repeat=2):
        across.location.x = d["bolt_travel"] if a == 2 else 0
        along.location.y = -d["bolt_travel"] if b == 1 else 0
        bpy.context.view_layer.update()
        # Handle A1 is on the right and B1 is far from the child. The handle named by the setting touches its strap.
        stops = (
            (across_handles[1 if a == 1 else 0], straps[1 if a == 1 else 0]),
            (along_handles[0 if b == 1 else 1], straps[3 if b == 1 else 2]),
        )
        for handle, strap in stops:
            if not isclose(_apart(handle, strap), 0, abs_tol=0.001):
                raise ValueError(f"{handle.name} must stop at its strap for A{a}/B{b}: {_apart(handle, strap)}")
        for strap in straps[:2]:
            if _apart(along, strap) < 0.1:
                raise ValueError(f"Bolt B touches a strap of bolt A for A{a}/B{b}.")
        for strap in straps[2:]:
            if _apart(across, strap) < 0.1:
                raise ValueError(f"Bolt A touches a strap of bolt B for A{a}/B{b}.")
        # The fourth challenge turns the key by a quarter, so both directions are followed.
        for wide, deep in ((half, slim), (slim, half)):
            rays = [Vector((x, y, lip + 0.1)) for x, y in product((-wide, wide), (-deep, deep))]
            for plate, blocked in ((sheets[0], False), (sheets[1], False), (across, a == 2), (along, b == 1)):
                evaluated = plate.evaluated_get(bpy.context.evaluated_depsgraph_get())
                inverse = evaluated.matrix_world.inverted()
                hits = [evaluated.ray_cast(inverse @ ray, down, distance=1)[0] for ray in rays]
                if hits != [blocked] * len(rays):
                    raise ValueError(f"{plate.name} has unexpected key clearance for A{a}/B{b}: {hits}")
        print(f"A{a}/B{b}: {'pass' if (a, b) == (1, 2) else 'blocked'}")
    across.location.x = along.location.y = 0
    bpy.context.view_layer.update()
    inside = d["box"][2] - 2 * d["wall"]
    if _bounds(key)[2][1] - _bounds(key)[2][0] >= inside:
        raise ValueError("The whole key must fit upright inside the box.")


def _shoebox(d, kraft, lid_stock):
    """Build an open box and a lid with the opening of the lock, and return the lid sheet."""
    width, depth, height = d["box"]
    wall, rim = d["wall"], d["lid_rim"]
    inner_w, inner_d = width - 2.4 * wall, depth - 2.4 * wall
    tall = height - wall
    box("Cardboard floor", (0, 0, wall / 2), (inner_w, inner_d, wall), kraft, 0)
    for side in (-1, 1):
        box("Cardboard long wall", (0, side * (inner_d - wall) / 2, tall / 2), (inner_w, wall, tall), kraft, 0.03)
        box("Cardboard end wall", (side * (inner_w - wall) / 2, 0, tall / 2), (wall, inner_d, tall), kraft, 0.03)
        y, x = side * (depth - wall) / 2, side * (width - wall) / 2
        box("Cardboard lid rim", (0, y, height - rim / 2), (width, wall, rim), lid_stock, 0.03)
        box("Cardboard lid end", (x, 0, height - rim / 2), (wall, depth, rim), lid_stock, 0.03)
    return _plate("Cardboard lid", (width / 2, width / 2), depth, d["mat_window"], wall, height - wall, lid_stock)


def assemble() -> None:
    """Build and measure a full lock before dressing the tabletop scene."""
    d = dimensions()
    t, height = d["thickness"], d["box"][2]
    kraft = material("Kraft cardboard", (0.55, 0.36, 0.20), (14, 14, 14), 0.004)
    lid_stock = material("Slate cardboard lid", (0.055, 0.25, 0.30), (19, 19, 13), 0.004)
    cream = material("Cream card", (0.89, 0.83, 0.72), (24, 24, 8), 0.004)
    steel = material("Grey card", (0.20, 0.26, 0.30), (24, 24, 8), 0.004)
    honey = material("Honey card", (0.90, 0.34, 0.04), (30, 30, 8), 0.004)
    sky = material("Sky blue card", (0.05, 0.30, 0.58), (30, 30, 8), 0.004)
    clay = material("Rose card", (0.70, 0.16, 0.12), (28, 16, 24), 0.004)
    ink = material("Ink", (0.032, 0.04, 0.053), (20, 20, 13), 0.001)

    lid = _shoebox(d, kraft, lid_stock)
    top = height + t
    half = d["mat"][0] / 2
    mat = _plate("Mat M", (half, half), d["mat"][1], d["mat_window"], t, height, cream)
    # Bolt A stops at A1 on the right. Bolt B is turned, so its short side with B2 points to the child.
    across = _bolt("A", ("A2", "A1"), d, top, honey, ink)
    along = _bolt("B", ("B1", "B2"), d, top + t, sky, ink)
    along[0].rotation_euler.z = -pi / 2
    straps = []
    for level, turned in ((1, True), (2, False)):
        for side in (-1, 1):
            strap = _strap("Card strap", d, level * t + 0.005, steel)
            strap.location = (side * d["strap_offset"], 0, top) if turned else (0, side * d["strap_offset"], top)
            strap.rotation_euler.z = pi / 2 if turned else 0
            straps.append(strap)

    wide, long = d["key"]
    s, c = d["key_shaft"] / 2, wide / 4
    w = wide / 2
    head = long - wide
    outline = [(-s, 0), (s, 0), (s, 0.6), (w, 0.6), (w, 1.2), (s, 1.2), (s, head), (w, head + c), (w, long - c)]
    outline += [(w - c, long), (c - w, long), (-w, long - c), (-w, head + c), (-s, head)]
    key = _prism("Card key", outline, t, clay)
    bpy.context.view_layer.update()
    if not isclose(_bounds(key)[0][1] - _bounds(key)[0][0], wide, abs_tol=0.001):
        raise ValueError("The key must be as wide as its printed outline.")
    _settings(d, (lid, mat), (across, along), straps, key)

    # The opening shows both bolts at setting 1 and the key beside the box, so it does not give a passing pair away.
    along[0].location.y = -d["bolt_travel"]
    _letter("M", (half - 0.7, 0.7 - half, top + 0.004), 0.9, ink)
    mark = _letter("K", (0, -t / 2 - 0.004, long - wide / 2), 0.9, ink, (pi / 2, 0, 0))
    bpy.context.view_layer.update()
    lay = (
        Matrix.Translation((2.5, -11.0, t))
        @ Matrix.Rotation(-0.42 * pi, 4, "Z")
        @ Matrix.Rotation(-pi / 2, 4, "X")
        @ Matrix.Translation((0, 0, -long / 2))
    )
    for part in (key, mark):
        part.matrix_world = lay @ part.matrix_world
    surface = material("Warm grey tabletop", (0.62, 0.60, 0.56), (9, 9, 9), 0.009, 0.87)
    box("Table", (0, 0, -1), (160, 140, 2), surface, 0.1)
    target = Vector((0, 0, height))
    light((-20, -14, 32), target, 16000, 25)
    light((17, 7, 30), target, 8000, 26)
    print(
        f"Paper lock fit verified: windows {d['mat_window']:g}/{d['bolt_window']:g} cm, key {wide:g} cm across, "
        f"{(d['bolt_window'] - wide) / 2:g} cm play each side, {d['bolt_travel']:g} cm travel between the handle stops."
    )
