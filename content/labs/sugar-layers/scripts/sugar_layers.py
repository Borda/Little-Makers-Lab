"""Show equal doses of two coloured liquids in three matching cups.

Purpose: Check the vessel and liquid geometry used to illustrate the sugar-layering comparisons.
Scope: Place two 10 ml doses in each cup. A sharp line, a transition band and a single colour depict three
    possible appearances after pouring. These static examples do not predict how long the colours last.
Usage: Run make model sugar-layers or make render sugar-layers from the project root.
Outputs: Add the cups and illustrative solutions to the shared studio. Log fill depth, dose and rim clearance.
Failure: Raise ValueError when a pair of doses fails to fit or the trial cups overlap.
Used by: tools/studio.py for standalone geometry checks and the illustrated opening views.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from liquids import clear_wall, liquid
from playroom import kitchen_table
from studio import dimensions, light, material


def _vessel(name, x, rings, materials, bands):
    """Turn a radial profile into a smooth vessel with caps at the first and last rings."""
    count = 96
    verts = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in rings for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(len(verts) - count, len(verts)))]
    for start in range(0, len(verts) - count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    obj.location.x = x
    bpy.context.collection.objects.link(obj)
    for finish in materials:
        mesh.materials.append(finish)
    for face in mesh.polygons[2:]:
        face.material_index = bands[(face.index - 2) // count]
        face.use_smooth = abs(face.normal.z) < 0.01
    mesh.polygons[0].material_index = bands[0]
    mesh.polygons[1].material_index = bands[-1]
    return obj


def assemble() -> None:
    """Set up three receiving cups with the same physical liquid volumes."""
    d = dimensions()
    radius, height, base, wall = (d[key] for key in ("cup_radius", "cup_height", "cup_base", "cup_wall"))
    layer = d["layer_ml"] / (pi * radius**2)
    boundary = base + layer
    top = base + 2 * layer
    plastic = material("Clear cups", (0.90, 0.96, 0.98), (1, 1, 1), 0, 0.10)
    clear_wall(plastic)
    yellow = material("Yellow base", (0.89, 0.55, 0.028), (1, 1, 1), 0, 0.14)
    blue = material("Blue top", (0.035, 0.32, 0.72), (1, 1, 1), 0, 0.14)
    green = material("Colours combined", (0.19, 0.54, 0.13), (2, 2, 3), 0, 0.14)

    liquid(yellow, (1.0, 0.65, 0.055), transmission=0.56)
    liquid(blue, (0.055, 0.51, 0.95), transmission=0.64)
    liquid(green, (0.26, 0.78, 0.18), transmission=0.62)
    # The profiles alter only the visible colour bands. The fill height stays the same.
    samples = [
        ([base, boundary, top], (yellow, blue), (0, 1)),
        ([base, boundary - 0.12, boundary + 0.12, top], (yellow, green, blue), (0, 1, 2)),
        ([base, boundary, top], (green,), (0, 0)),
    ]
    for index, (sugar, appearance) in enumerate(zip(d["blue_teaspoons"], samples, strict=True)):
        x = (index - 1) * d["cup_spacing"]
        # Leave optical clearance between dielectric faces without changing either measured dose.
        outer = radius + wall
        cup_rings = [
            (outer, 0),
            (outer, height - 0.12),
            (outer + 0.06, height - 0.07),
            (outer, height),
            (radius + 0.002, height),
            (radius + 0.002, base - 0.002),
        ]
        cup = _vessel("Open cup", x, cup_rings, (plastic,), (0,) * (len(cup_rings) - 1))
        levels, finishes, bands = appearance
        fill = _vessel("Illustrative fill", x, [(radius, level) for level in levels], finishes, bands)
        bpy.context.view_layer.update()
        actual_dose = pi * (fill.dimensions.x / 2) ** 2 * fill.dimensions.z / 2
        headroom = cup.dimensions.z - base - fill.dimensions.z
        if headroom <= 0 or cup.dimensions.x >= d["cup_spacing"] or fill.dimensions.x > 2 * radius + 1e-5:
            raise ValueError(f"The {sugar}-teaspoon sample does not fit its cup")
        if not isclose(actual_dose, d["layer_ml"], abs_tol=0.001):
            raise ValueError(f"Incorrect dose in the {sugar}-teaspoon sample")
        print(
            f"Blue with {sugar} tsp: two {actual_dose:.2f} ml doses, {fill.dimensions.z:.2f} cm fill, {headroom:.2f} cm to rim"
        )

    table = material("Cool slate laminate", (0.48, 0.61, 0.65), (1.4, 1.4, 6), 0.009)
    kitchen_table(17, 11, table)
    light((-8, -9, 14), (0, 0, 2), 2300, 9)
    light((10, 7, 11), (0, 0, 2), 1400, 9)
