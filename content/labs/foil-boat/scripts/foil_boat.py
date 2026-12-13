"""Fold three square foil boats and check where the cargo rests.

Purpose: Give the family a consistent view of the middle trial and verify the dimensions of all three hulls.
Scope: Use the centimetres in out/geometry.json to build thin foil surfaces. The chosen draft illustrates
    the waterline in the drawing. No flotation, material deformation or tipping is simulated.
Usage: Run make model foil-boat or make render foil-boat from the project root.
Outputs: Add the basin, water, middle boat and wooden cube to the studio and print the measured clearances.
Failure: Raise ValueError on an invalid fold, misplaced load or interference with the basin before saving.
Used by: The shared tools/studio.py Blender entry point for the lab and chapter openings.
"""

from math import isclose

import bpy
from basin import molded_basin, rounded_perimeter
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


def _bounds(part):
    """Measure world extents of the finished mesh, including rounded edges."""
    obj = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, sheet, hull, cube, floor, water):
    """Check that the measured base matches the folded sheet and supports a centred block."""
    boat, load, pool = map(_bounds, (hull, cube, water))
    bottom, top = boat[2]
    level = pool[2][1]
    clearance = bottom - floor
    if not clearance > 0 or not bottom < level < top:
        raise ValueError("The bottom must clear the basin and the rim must clear the water")
    if not isclose(top - bottom, d["rim"], abs_tol=1e-5) or not isclose(level - bottom, d["draft"], abs_tol=1e-5):
        raise ValueError("Check the fold height and waterline")
    if not isclose(load[2][0], bottom, abs_tol=1e-5):
        raise ValueError("The cube must rest on the bottom")
    for (low, high), (start, end), (near, far) in zip(boat[:2], load[:2], pool[:2]):
        if not near < low < start < end < high < far:
            raise ValueError("Leave space between the load, rim and basin")
        if not isclose(start + end, low + high, abs_tol=1e-5):
            raise ValueError("Centre the cube in the boat")
        if not isclose(high - low + 2 * (top - bottom), sheet, abs_tol=1e-5):
            raise ValueError("Fold both edges from the same square")
    width = boat[0][1] - boat[0][0]
    print(f"Foil {sheet} cm: base {width:g} cm, rim {top - bottom:g} cm, floor gap {clearance:g} cm, centred cube")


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
    level, rim, edge = d["water_depth"], d["rim"], d["cube"]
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
    wood = material("Mandarin beech", (1, 0.19, 0.014), (0.9, 12, 12), 0.017, 0.44)
    cube = box("Cargo", (0, 0, bottom + edge / 2), (edge, edge, edge), wood, 0.16)
    foil = material("Creased foil", (0.81, 0.86, 0.9), (3.4, 1.8, 3.4), 0.16, 0.26)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.86
    water = material("Water", (0.035, 0.48, 0.68), (0.65, 0.72, 1), 0.06, 0.17)
    liquid(water)

    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    walls = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    for sheet in (small, large, middle):
        half = sheet / 2 - rim
        vertices = [(x * half, y * half, z) for z in (bottom, bottom + rim) for x, y in corners]
        hull = _surface("Folded boat", vertices, [(0, 3, 2, 1), *walls], foil)
        pool = _water_around_hull(length, width, corner, level, half, bottom, water)
        _check_fit(d, sheet, hull, cube, floor_z, pool)
        if sheet != middle:
            for part in (hull, pool):
                bpy.data.objects.remove(part, do_unlink=True)

    # Each pinched corner lies doubled against a wall. Show its outer face just clear of that wall.
    half = middle / 2 - rim
    for x, y in corners:
        outer = y * (half + 0.006)
        flap = [(x * half, outer, bottom), (x * half, outer, bottom + rim), (x * (half - rim), outer, bottom + rim)]
        _surface("Corner pleat", flap, [(0, 1, 2)], foil)
    table = material("Pale oak", (0.75, 0.57, 0.38), (0.2, 5, 6), 0.018)
    box("Table", (0, 0, -1.2), (110, 110, 2), table, 0.1)
    target = Vector((0, 0, level))
    light((-9, -10, 21), target, 5600, 13)
    light((12, 8, 16), target, 3100, 8)
