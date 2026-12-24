"""Fold three square foil boats and check where the cargo rests.

Purpose: Give the family a consistent view of the middle trial and verify the dimensions of all three hulls.
Scope: Use the centimetres in out/geometry.json to build thin foil surfaces. The chosen draft illustrates
    the waterline in the drawing. No flotation, material deformation or tipping is simulated.
Usage: Run make model foil-boat or make render foil-boat from the project root.
Outputs: Add the basin, water, middle boat and three coins to the studio and print the measured clearances.
Failure: Raise ValueError on an invalid fold, misplaced load or interference with the basin before saving.
Used by: The shared tools/studio.py Blender entry point for the lab and chapter openings.
"""

from math import isclose

import bpy
from basin import molded_basin, rounded_perimeter
from geometry import mesh_bounds, smooth_cylinder
from liquids import liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _surface(name, vertices, faces, finish):
    """Build an open surface for either thin metal or the exposed water."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _check_fit(d, sheet, hull, coins, floor, water):
    """Check that the measured base matches the folded sheet and holds every pictured coin flat."""
    boat, pool = map(mesh_bounds, (hull, water))
    bottom, top = boat[2]
    level = pool[2][1]
    clearance = bottom - floor
    if not clearance > 0 or not bottom < level < top:
        raise ValueError("The bottom must clear the basin and the rim must clear the water")
    if not isclose(top - bottom, d["rim"], abs_tol=1e-5) or not isclose(level - bottom, d["draft"], abs_tol=1e-5):
        raise ValueError("Check the fold height and waterline")
    for coin in coins:
        load = mesh_bounds(coin)
        if not isclose(load[2][0], bottom, abs_tol=1e-4) or load[2][1] >= top:
            raise ValueError("Each coin must rest on the bottom below the rim")
    for (low, high), (near, far) in zip(boat[:2], pool[:2]):
        if not near < low < high < far:
            raise ValueError("Leave space between the rim and basin")
        spans = [mesh_bounds(coin)[boat.index((low, high))] for coin in coins] if sheet == d["squares"][1] else []
        if any(not low < start < end < high for start, end in spans):
            raise ValueError("Keep each coin inside the boat")
        if not isclose(high - low + 2 * (top - bottom), sheet, abs_tol=1e-5):
            raise ValueError("Fold both edges from the same square")
    width = boat[0][1] - boat[0][0]
    print(f"Foil {sheet} cm: base {width:g} cm, rim {top - bottom:g} cm, floor gap {clearance:g} cm")


def _water_around_hull(length, width, corner, level, half, bottom, finish):
    """Build a closed water volume with an opening that follows the square foil hull."""
    outer = rounded_perimeter(length - 0.004, width - 0.004, corner, level)
    # Pin the midpoint of each rounded corner to the corresponding square corner.
    # This leaves the straight sections aligned with the foil sides.
    right_top = [(half, half - (4 - i) * 0.08) for i in range(5)]
    right_top.extend((half - i * 0.08, half) for i in range(1, 5))
    opening = right_top + [(-y, x) for x, y in right_top]
    opening += [(-x, -y) for x, y in opening]
    floor = [(x, y, 0.002) for x, y, _ in outer]
    surface = [(x, y, level) for x, y in opening]
    underside = [(x, y, bottom) for x, y in opening]
    stride = len(outer)
    vertices = floor + outer + surface + underside
    faces = [tuple(reversed(range(stride))), tuple(range(3 * stride, 4 * stride))]
    for offset in range(0, 3 * stride, stride):
        for i in range(stride):
            a, b = offset + i, offset + (i + 1) % stride
            faces.append((a, b, b + stride, a + stride))
    return _surface("Water around the foil hull", vertices, faces, finish)


def assemble() -> None:
    """Check three hulls in one basin and keep the middle one for the illustration."""
    d = dimensions()
    length, width, height = d["basin"]
    level, rim = d["water_depth"], d["rim"]
    across, thick = d["coin"]
    small, middle, large = d["squares"]
    if not 0 < level < height or not 0 < rim * 2 < small < middle < large:
        raise ValueError("Check the basin depth and the three increasing square sizes")
    plastic = material("Dark teal molded plastic", (0.014, 0.25, 0.37), (3, 3, 3), 0.001, 0.22)
    corner = 1.8
    basin = molded_basin(length, width, 0.2, 0.25, height, corner, plastic)
    basin.location.z = -0.2
    hits_floor, floor, _, _ = basin.ray_cast((0, 0, level), (0, 0, -1))
    if not hits_floor:
        raise ValueError("The basin must have a floor under the boat")
    floor_z = floor.z + basin.location.z
    bottom = level - d["draft"]
    gold = material("Brass coins", (0.85, 0.55, 0.12), (12, 12, 12), 0.004, 0.3)
    coins = [
        smooth_cylinder(f"Coin {i + 1}", (x, y, bottom + thick / 2), across / 2, thick, gold, sides=64)
        for i, (x, y) in enumerate(d["coins"])
    ]
    for i, (x, y) in enumerate(d["coins"]):
        if any((x - u) ** 2 + (y - v) ** 2 < across**2 for u, v in d["coins"][:i]):
            raise ValueError("The coins must not overlap")
    foil = material("Creased foil", (0.6, 0.64, 0.68), (2.2, 1.8, 2.2), 0.07, 0.34)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.75
    water = material("Water", (0.035, 0.48, 0.68), (0.65, 0.72, 1), 0.06, 0.17)
    liquid(water)

    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    walls = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    for sheet in (small, large, middle):
        half = sheet / 2 - rim
        vertices = [(x * half, y * half, z) for z in (bottom, bottom + rim) for x, y in corners]
        hull = _surface("Folded boat", vertices, [(0, 3, 2, 1), *walls], foil)
        pool = _water_around_hull(length, width, corner, level, half, bottom, water)
        _check_fit(d, sheet, hull, coins, floor_z, pool)
        if sheet != middle:
            for part in (hull, pool):
                bpy.data.objects.remove(part, do_unlink=True)

    # Each pinched corner lies doubled against a wall. Show its outer face just clear of that wall.
    half = middle / 2 - rim
    for x, y in corners:
        outer = y * (half + 0.006)
        flap = [(x * half, outer, bottom), (x * half, outer, bottom + rim), (x * (half - rim), outer, bottom + rim)]
        _surface("Corner pleat", flap, [(0, 1, 2)], foil)
    # A slim bright line shows the cut edge of the foil around the open top.
    edge = material("Bright foil", (0.9, 0.92, 0.94), (2, 2, 2), 0, 0.5)
    for x, y, long, wide in ((0, half, middle - 2 * rim, 0.06), (half, 0, 0.06, middle - 2 * rim)):
        for side in (-1, 1):
            box("Cut edge", (side * x, side * y, bottom + rim), (long, wide, 0.06), edge, 0.02)
    table = material("Pale oak", (0.75, 0.57, 0.38), (0.2, 5, 6), 0.018)
    box("Table", (0, 0, -1.2), (110, 110, 2), table, 0.1)
    target = Vector((0, 0, level))
    light((-9, -10, 21), target, 5600, 13)
    light((12, 8, 16), target, 3100, 8)
