"""Lay out dry, fresh and mystery twigs between a stone and a leaf.

Purpose: Check that two fists fit on a twig with room for a bow and show the setup before any twig is bent.
Scope: Dimensions are nominal centimetres. Four dry, four fresh and one twig of the child's own choice lie apart on a garden
    table. The model has no moisture, stiffness or strength, so it cannot say which twig breaks.
Usage: Run make model twig-snap-test or make render twig-snap-test from the repository root.
Outputs: Add nine twigs, a stone, a leaf, a garden table and daylight to the studio scene.
Failure: A thick or short twig, touching twigs or a stone or leaf under the twigs stops the model.
Used by: The builder that prepares the illustrated image for the twig-snap-test lab.
"""

from math import cos, pi, sin
from random import Random

import bpy
from garden import picnic_table
from studio import dimensions, material


def _tube(name: str, points: list, radii: list, finish: bpy.types.Material) -> None:
    """Sweep a round rod with its own radius at each point."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 1
    curve.bevel_resolution = 5
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position, radius in zip(spline.points, points, radii, strict=True):
        point.co = (*position, 1)
        point.radius = radius
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    curve.materials.append(finish)


def _twig(y: float, d: dict, finish: bpy.types.Material, rng: Random) -> None:
    """Lay one slightly crooked twig with a few short buds on the table."""
    length, thick = d["twig_length"], d["twig_thickness"] / 2
    shift, phase, n = rng.uniform(-0.7, 0.7), rng.uniform(0, 6), 60
    points, radii = [], []
    for i in range(n + 1):
        t = i / n
        radius = thick * (1 - 0.3 * t)
        points.append((shift + length * (t - 0.5), y + 0.22 * sin(7 * t + phase) + 0.07 * sin(23 * t + phase), radius))
        radii.append(radius)
    _tube("Twig", points, radii, finish)
    for i in (9, 24, 38, 50):
        side = rng.choice((-1, 1))
        x, base, radius = points[i]
        _tube(
            "Twig bud",
            [(x, base, radius), (x + 0.35, base + side * 0.32, radius), (x + 0.62, base + side * 0.46, radius + 0.05)],
            [radius * 0.75, radius * 0.6, radius * 0.25],
            finish,
        )


def _stone(x: float, size: list, finish: bpy.types.Material) -> None:
    """Rest a smooth pebble on the table."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.5, location=(x, 0, size[2] / 2))
    part = bpy.context.object
    part.name = "Pebble"
    for vertex in part.data.vertices:
        p = vertex.co
        swell = 1 + 0.07 * sin(5 * p.x + 1) + 0.05 * sin(7 * p.y)
        vertex.co = (p.x * swell * size[0], p.y * swell * size[1], p.z * size[2])
    for face in part.data.polygons:
        face.use_smooth = True
    part.data.materials.append(finish)


def _leaf(x: float, size: list, finish: bpy.types.Material, stalk: bpy.types.Material) -> None:
    """Lay one gently arched fallen leaf with its stalk on the table."""
    n, m = 40, 12
    length, width = size
    vertices, faces = [], []
    for i in range(n + 1):
        t = i / n
        half = width / 2 * sin(pi * t**0.8) ** 0.8 if 0 < i < n else 0.01
        for j in range(m + 1):
            s = 2 * j / m - 1
            vertices.append((x + length * (t - 0.5), s * half, 0.08 + 0.45 * sin(pi * t) * (0.35 + 0.65 * s * s)))
    for i in range(n):
        for j in range(m):
            a = i * (m + 1) + j
            faces.append((a, a + m + 1, a + m + 2, a + 1))
    mesh = bpy.data.meshes.new("Yellow leaf")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    part = bpy.data.objects.new("Yellow leaf", mesh)
    bpy.context.collection.objects.link(part)
    part.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.04
    rib = [(x + length * (i / 20 - 0.5), 0, 0.14 + 0.45 * sin(pi * i / 20) * 0.35) for i in range(20)]
    start = [(x - length / 2 - 1.8 * (1 - i / 6), 0.3 * cos(pi * i / 12), 0.1) for i in range(6)]
    _tube("Leaf stalk", start + rib, [0.09] * 6 + [0.07 * (1 - i / 24) for i in range(20)], stalk)


def assemble() -> None:
    """Check the bow, the thickness and the free table round every part, then lay the setup out."""
    d = dimensions()
    count, step, half = d["twigs"], d["spacing"], d["twig_length"] / 2
    free = d["twig_length"] - 2 * d["fist"]
    if not 0 < d["twig_thickness"] < d["pencil"]:
        raise ValueError("The twigs must be thinner than a pencil")
    if free < 12:
        raise ValueError("Two fists leave too little of the twig to bend")
    if step < d["twig_thickness"] + 1:
        raise ValueError("Neighbouring twigs or their buds touch")
    stone_x, leaf_x = -23.5, 23.5
    if stone_x + d["stone"][0] / 2 * 1.12 > -half - 1 or leaf_x - d["leaf"][0] / 2 - 1.8 < half + 1:
        raise ValueError("The stone or the leaf lies under the twigs")

    dry = material("Dry grey twig", (0.17, 0.085, 0.04), (3, 14, 14), 0.02)
    fresh = material("Fresh green twig", (0.22, 0.42, 0.06), (3, 14, 14), 0.006)
    mystery = material("Reddish twig", (0.33, 0.06, 0.05), (3, 14, 14), 0.01)
    rng = Random(11)
    for i in range(count):
        _twig((i + 1.2) * step, d, dry, rng)
        _twig(-(i + 0.2) * step, d, fresh, rng)
    _twig(-(count + 0.2) * step - d["mystery_gap"], d, mystery, rng)
    _stone(stone_x, d["stone"], material("Grey pebble stone", (0.5, 0.54, 0.58), (3, 3, 3), 0.01))
    _leaf(
        leaf_x,
        d["leaf"],
        material("Yellow leaf", (0.95, 0.55, 0.04), (6, 6, 6), 0.004),
        material("Leaf stalk wood", (0.45, 0.22, 0.05), (6, 6, 6), 0.004),
    )
    picnic_table(0, 22)
    print(f"{count} dry and {count} fresh twigs and 1 mystery twig, {free:g} cm of each free between two fists")
