"""Build the nested bowls for a chocolate softening test.

Purpose: Check the water level, dry inner bowl and placement of a single chocolate shaving.
Scope: Work in centimetres from dimensions.yaml as prepared by the shared studio. The three
    water temperatures and the shorter wait in the challenge all use the same physical setup.
    A chocolate strip beside the bowls illustrates the source of the shaving.
Usage: Run make model softening-chocolate or make render softening-chocolate at the repository root.
Outputs: Add the bowls, water, chocolate and lighting to the scene and print measured clearances.
Failure: Raise ValueError on an invalid profile, contact error or insufficient clearance.
Used by: tools/studio.py during model preparation and illustrated builds.
"""

from math import cos, hypot, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _vessel(name, profile, finish, *, ring=False):
    """Turn a radial cross-section into a bowl with a base or a closed ring of water."""
    count = 192
    angles = [tau * i / count for i in range(count)]
    points = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = []
    for i in range(len(points) if ring else len(points) - count):
        j = i + 1 if (i + 1) % count else i + 1 - count
        faces.append((i, j, (j + count) % len(points), (i + count) % len(points)))
    if not ring:
        faces.extend([tuple(reversed(range(count))), tuple(range(len(points) - count, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return mesh.vertices


def _shaving(d, floor, chocolate):
    """Curl a thin strip upwards at the edges, keeping its centre on the metal."""
    half = d["shaving_length"] / 2
    width = d["shaving_width"] / 2
    thickness = d["shaving_thickness"]
    points = []
    faces = []
    for i in range(-12, 13):
        t = i / 12
        z = floor + 0.53 * t**2 * (1 + 0.45 * t)
        for y, dz in [(-width, 0), (width, 0), (width, thickness), (-width, thickness)]:
            points.append((half * t, y + 0.12 * t, z + dz))
    for i in range(len(points) - 4):
        j = i + 1 if (i + 1) % 4 else i - 3
        faces.append((i, j, j + 4, i + 4))
    faces.extend([(3, 2, 1, 0), tuple(range(len(points) - 4, len(points)))])
    mesh = bpy.data.meshes.new("Milk chocolate curl")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(chocolate)
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    return mesh.vertices


def assemble() -> None:
    """Check the common setup before placing the remaining strip beside the bath."""
    d = dimensions()
    r, h, t = d["bath_radius"], d["bath_height"], d["bath_wall"]
    s, k, w = d["dish_radius"], d["dish_height"], d["dish_wall"]
    depth = d["water_depth"]
    if not 0 < w < s < r - t or not 0 < max(t, w) < depth < min(h - t, k):
        raise ValueError("Both walls must clear the bath and leave room for water between them")
    ceramic = material("Teal glaze", (0.008, 0.29, 0.35), (4, 4, 4), 0.005, 0.18)
    metal = material("Brushed steel", (0.76, 0.79, 0.81), (24, 24, 3), 0.004, 0.31)
    metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.8
    blue = material("Water", (0.13, 0.68, 0.94), (1, 1, 1), 0.009, 0.07)
    blue.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.73
    chocolate = material("Milk chocolate", (0.25, 0.071, 0.029), (11, 11, 11), 0.008, 0.38)
    bath = _vessel(
        "Bath", [(r - t, 0), (r, t), (r, h - t / 2), (r - t / 2, h), (r - t, h - t / 2), (r - t, t)], ceramic
    )
    dish = _vessel(
        "Metal dish", [(s, t), (s, t + k - w / 2), (s - w / 2, t + k), (s - w, t + k - w / 2), (s - w, t + w)], metal
    )
    water = _vessel("Water bath", [(r - t, t), (r - t, t + depth), (s, t + depth), (s, t)], blue, ring=True)
    curl = _shaving(d, t + w, chocolate)

    # The last ring is the inner floor of each bowl. Check contacts on the meshes.
    low = min(v.co.z for v in water)
    level = max(v.co.z for v in water)
    rim = max(v.co.z for v in dish)
    gap = dish[-1].co.xy.length - max(hypot(v.co.x, v.co.y) for v in curl)
    for actual, expected in (
        (low, bath[-1].co.z),
        (low, min(v.co.z for v in dish)),
        (level - low, depth),
        (max(v.co.xy.length for v in water), bath[-1].co.xy.length),
        (min(v.co.xy.length for v in water), dish[0].co.xy.length),
        (min(v.co.z for v in curl), dish[-1].co.z),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"Bath contact measured {actual:g} cm, expected {expected:g} cm")
    if min(gap, rim - level, rim - max(v.co.z for v in curl), max(v.co.z for v in bath) - level) <= 0:
        raise ValueError("Keep the curl inside the dish and the water below both rims")
    print(f"Water depth {level - low:g} cm, dry rim {rim - level:g} cm above water, curl clearance {gap:.2f} cm")

    # Show the source strip apart from the water, with a scored base and bevelled squares.
    x = -r - 3.4
    box("Scored base", (x, 0, 0.15), (3.4, 10.2, 0.3), chocolate, 0.10)
    for y in (-3.4, 0, 3.4):
        box("Square", (x, y, 0.56), (3.32, 3.32, 0.6), chocolate, 0.28)
        box("Raised centre", (x, y, 0.87), (2.54, 2.54, 0.1), chocolate, 0.047)
    stone = material("Sandstone", (0.85, 0.71, 0.51), (4, 4, 4), 0.012)
    box("Table", (0, 0, -1), (160, 160, 2), stone, 0)
    light((-16, -12, 24), (0, 0, 1), 5200, 12)
    light((10, 14, 17), (0, 0, 1), 4200, 10)
