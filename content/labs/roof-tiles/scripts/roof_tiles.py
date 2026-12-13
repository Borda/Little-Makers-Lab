"""Build the sloping tray and check both ways of overlapping the foil tiles.

Purpose: Give the illustrator a consistent view of the roof and the support beneath it.
Scope: Read centimetres from out/geometry.json. Treat the two strips as flat layers over a paper square,
    ignoring flex outside the joint. The drops mark the application point without simulating water flow.
Usage: Run make model roof-tiles or make render roof-tiles at the repository root.
Outputs: Add the supported tray, paper, foil, water and lighting to the studio. Keep joint A at the main overlap.
Failure: Raise ValueError if either layer order places the joint outside the paper, blocks the drop site or
    fails a dimensional check. Blender errors propagate to the build.
Used by: The shared studio for the roof tiles card and its chapter preview.
"""

from math import asin, cos, isclose, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _bounds(obj, frame):
    """Measure finished mesh vertices along the frame axes in centimetres."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    transform = frame.inverted() @ mesh.matrix_world
    corners = [transform @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check(label, measured, expected):
    """Allow for Blender's single precision when projecting points onto the incline."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured} cm, expected {expected} cm")


def assemble() -> None:
    """Prop up the tray, measure each joint over the paper and keep the first trial on display."""
    d = dimensions()
    length, width, base = d["tray_length"], d["tray_width"], d["tray_base"]
    height, depth = d["block_height"], d["block_length"]
    # The uphill end overhangs the block. Contact is at the downhill edge of its top face.
    support = (length - depth) / 2
    angle = asin(height / (support + length / 2))
    frame = Matrix.Translation((0, 0, length / 2 * sin(angle))) @ Matrix.Rotation(angle, 4, "Y")
    wood = material("Beech", (0.9, 0.41, 0.09), (1, 13, 14), 0.035)
    block = box(
        "Support", (-support * cos(angle) - depth / 2, 0, height / 2), (depth, d["block_width"], height), wood, 0
    )
    teal = material("Enamel", (0.015, 0.26, 0.28), (5, 5, 5), 0.001, 0.34)

    def layer(name, centre, size, finish, bevel=0):
        """Place one part in the common tilted frame."""
        obj = box(name, centre, size, finish, bevel)
        obj.matrix_world = frame @ Matrix.Translation(centre)
        return obj

    tray = layer("Tray", (0, 0, base / 2), (length, width, base), teal)
    world = Matrix.Identity(4)
    _check("Tray foot", _bounds(tray, world)[2][0], 0)
    _check("Support foot", _bounds(block, world)[2][0], 0)
    _check("Support height", _bounds(block, world)[2][1], height)
    _check("Tray contact", _bounds(block, frame)[2][1], _bounds(tray, frame)[2][0])
    rim, high = d["rim"], d["rim_height"]
    for sign in (-1, 1):
        layer("Side", (0, sign * (width - rim) / 2, base + high / 2), (length, rim, high), teal, 0.1)
        layer("End", (sign * (length - rim) / 2, 0, base + high / 2), (rim, width - 2 * rim, high), teal, 0.1)

    side, thickness = d["paper_side"], d["paper_thickness"]
    white = material("Paper towel", (0.95, 0.9, 0.8), (19, 19, 19), 0.015)
    paper = layer("Dry paper", (0, 0, base + thickness / 2), (side, side, thickness), white)
    (left, right), (front, back), (bottom, surface) = _bounds(paper, frame)
    _check("Paper contact", bottom, _bounds(tray, frame)[2][1])
    _check("Paper length", right - left, side)
    _check("Paper width", back - front, side)
    a, b, foil = d["tile_length"], d["tile_width"], d["foil"]
    finishes = []
    for tint in ((0.69, 0.77, 0.85), (0.48, 0.57, 0.66)):
        metal = material("Kitchen foil", tint, (8, 8, 6), 0.025, 0.38)
        metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.78
        finishes.append(metal)

    for overlap in (d["challenge_overlap"], d["overlap"]):
        if not 0 < overlap < a:
            raise ValueError("Each tile needs an exposed section and a shared joint")
        for joint in ("B", "A"):
            tiles = []
            for index, direction in enumerate((-1, 1)):
                on_top = index == (0 if joint == "A" else 1)
                centre = (direction * (a - overlap) / 2, 0, surface + (0.5 + on_top) * foil)
                tiles.append(layer("Roof tile", centre, (a, b, foil), finishes[index]))
            upper, lower = [_bounds(tile, frame) for tile in tiles]
            for (start, end), (near, far), _ in (upper, lower):
                _check("Tile length", end - start, a)
                _check("Tile width", far - near, b)
                if (
                    not -length / 2 + rim < start < end < length / 2 - rim
                    or not -width / 2 + rim < near < front < back < far < width / 2 - rim
                ):
                    raise ValueError("Tiles must cover the paper and clear the rim")
            _check("Overlap", upper[0][1] - lower[0][0], overlap)
            if not upper[0][0] < left < lower[0][0] < upper[0][1] < right < lower[0][1]:
                raise ValueError("Centre the whole joint above the paper")
            top, bottom_tile = (upper, lower) if joint == "A" else (lower, upper)
            _check("Foil contact", top[2][0], bottom_tile[2][1])
            _check("Paper under joint", bottom_tile[2][0], surface)
            target = upper[0][0] + d["drop_from_top"]
            if not upper[0][0] < target < lower[0][0]:
                raise ValueError("Drop water on the exposed upper tile")
            print(f"Joint {joint}: overlap {overlap} cm, target {lower[0][0] - target:g} cm uphill of overlap")
            if joint == "B" or overlap != d["overlap"]:
                for tile in tiles:
                    bpy.data.objects.remove(tile, do_unlink=True)

    water = material("Water", (0.02, 0.37, 0.94), (1, 1, 1), 0, 0.08)
    point = frame @ Vector((target, 0, upper[2][1]))
    for z, radius in ((0.19, 0.19), (1.3, 0.22), (2.6, 0.24)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=point + Vector((0, 0, z)))
        drop = bpy.context.object
        drop.name = "Water drop"
        drop.data.materials.append(water)
        bpy.ops.object.shade_smooth()
    stone = material("Warm tabletop", (0.77, 0.64, 0.52), (4, 4, 4), 0.009)
    box("Table", (0, 0, -1), (140, 140, 2), stone, 0)
    for position, power in (((-19, -20, 32), 9800), ((15, 20, 28), 8400)):
        light(position, Vector((0, 0, 3)), power, 22)
