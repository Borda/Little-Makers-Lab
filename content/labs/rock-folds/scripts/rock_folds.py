"""Show a possible fold in three strips of modelling clay.

Purpose: Give the child a side view with a bright tracer band between darker layers.
Scope: Make a single illustrative arch at each shortened span, preserving the profile length
    and volume of each strip. Neither the number of folds nor their height is a prediction.
Usage: Run make model rock-folds or make render rock-folds at the repository root.
Outputs: Add the middle trial, a tabletop and lights to the scene saved by the shared studio.
Failure: Raise ValueError for inconsistent dimensions, gaps between layers or failure to
    preserve the original strip length and volume before decorative edge rounding.
Used by: tools/studio.py in the isolated working copy prepared by tools/build.py.
"""

from itertools import pairwise
from math import hypot, isclose, pi, sin

import bmesh
import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _profile(length: float, span: float) -> list[tuple[float, float]]:
    """Fit a smooth arch with horizontal ends and the specified path length."""
    if span == length:
        return [(-span / 2, 0), (span / 2, 0)]
    samples = 80
    curve = [sin(pi * i / samples) ** 2 for i in range(samples + 1)]
    # Increasing the peak always lengthens the path at a fixed span.
    low, high = 0.0, length / 2
    for _ in range(24):
        peak = (low + high) / 2
        distance = sum(hypot(span / samples, peak * (b - a)) for a, b in pairwise(curve))
        if distance < length:
            low = peak
        else:
            high = peak
    return [(span * (i / samples - 0.5), high * z) for i, z in enumerate(curve)]


def _layer(profile, width, thickness, index, clay):
    """Sweep a rectangular cross section along the shared arch."""
    vertices = [
        (x, y, z + level * thickness)
        for x, z in profile
        for y, level in ((-width / 2, index), (width / 2, index), (width / 2, index + 1), (-width / 2, index + 1))
    ]
    faces = [(3, 2, 1, 0), tuple(range(len(vertices) - 4, len(vertices)))]
    for start in range(0, len(vertices) - 4, 4):
        for side in range(4):
            a, b = start + side, start + (side + 1) % 4
            faces.append((a, b, b + 4, a + 4))
    mesh = bpy.data.meshes.new(clay.name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new(clay.name, mesh)
    bpy.context.collection.objects.link(strip)
    mesh.materials.append(clay)
    return strip


def _check_fit(layers, span, length, width, thickness):
    """Measure raw clay geometry before rounding the exposed edges for the picture."""

    def check(label, actual, expected):
        """Allow for Blender's single-precision mesh coordinates."""
        if not isclose(actual, expected, abs_tol=0.0001):
            raise ValueError(f"{label}: measured {actual}, expected {expected}")

    previous = None
    for layer in layers:
        vertices = [v.co for v in layer.data.vertices]
        edge = vertices[::4]
        check("Span", edge[-1].x - edge[0].x, span)
        check("Path length", sum((a - b).length for a, b in pairwise(edge)), length)
        for a, b in zip(edge, vertices[1::4]):
            check("Strip width", (b - a).length, width)
        if previous is None:
            check("Left end on table", edge[0].z, 0)
            check("Right end on table", edge[-1].z, 0)
        else:
            for a, b in zip(previous, vertices[::4] + vertices[1::4], strict=True):
                check("Layer contact", (b - a).length, 0)
        previous = vertices[3::4] + vertices[2::4]
        mesh = bmesh.new()
        mesh.from_mesh(layer.data)
        volume = mesh.calc_volume(signed=True)
        mesh.free()
        check("Strip volume", volume, length * thickness * width)
    print(f"Fold fit: span {span:g} cm, each strip {length:g} cm along profile, {volume:.3f} cm³, contacts checked")


def assemble() -> None:
    """Check all three stages and photograph the middle one."""
    d = dimensions()
    length, middle, final = d["spans"]
    width, base, thicker = d["width"], d["thickness"], d["challenge_thickness"]
    if not length > middle > final > 0 or width <= 0 or not thicker > base > 0:
        raise ValueError("Use three decreasing positive spans and positive strip dimensions")
    colours = [
        material("Indigo clay", (0.055, 0.10, 0.39), (8, 8, 8), 0.014),
        material("Sunflower clay", (1.0, 0.7, 0.035), (7, 7, 7), 0.014),
        material("Terracotta clay", (0.72, 0.085, 0.025), (6, 6, 6), 0.014),
    ]
    for span, thickness in ((length, base), (final, base), (final, thicker), (middle, base)):
        profile = _profile(length, span)
        # With width fixed, extra vertical thickness preserves the volume as the span shrinks.
        layers = [_layer(profile, width, thickness * length / span, i, clay) for i, clay in enumerate(colours)]
        _check_fit(layers, span, length, width, thickness)
        for layer in layers:
            if span != middle:
                bpy.data.objects.remove(layer, do_unlink=True)
                continue
            bevel = layer.modifiers.new("Soft clay edges", "BEVEL")
            bevel.width = 0.045
            bevel.segments = 4

    surface = material("Pale mint table", (0.55, 0.76, 0.74), (2, 8, 8), 0.006)
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    target = Vector((0, 0, 1.4))
    light((-8, -5, 13), target, 1250, 9)
    light((9, 2, 8), target, 620, 7)
