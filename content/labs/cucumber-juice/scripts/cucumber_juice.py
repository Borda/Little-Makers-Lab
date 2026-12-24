"""Build the paired cucumber comparison and verify that each slice rests on a separate saucer.

Purpose: Give the opening illustration an editable model of the six samples before the timed wait.
Scope: Read centimetres from the geometry prepared by the shared studio. The salt grains and the bowl beside
    them identify the treated column. The grains are illustrative, since the trial uses pinches rather than a counted number of grains.
Usage: Run make model cucumber-juice or make lab cucumber-juice from the repository root.
Outputs: Add the six checked assemblies, tabletop and lamps to the current Blender scene.
Failure: Raise ValueError if slice dimensions, support or clearances disagree with the setup.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, sin, sqrt, tau

import bpy
from studio import box, dimensions, light, material


def _profile(name, x, y, profile, finish):
    """Turn a radial cross-section into a smooth solid centred on a table position."""
    segments = 96
    angles = [tau * index / segments for index in range(segments)]
    vertices = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = []
    for ring in range(len(profile) - 1):
        for index in range(segments):
            start = ring * segments
            adjacent = (index + 1) % segments
            faces.append((start + index, start + adjacent, start + adjacent + segments, start + index + segments))
    faces.extend([tuple(reversed(range(segments))), tuple(range(len(vertices) - segments, len(vertices)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (x, y, 0)
    return mesh.vertices


def assemble() -> None:
    """Check all six equal slices and show the salt treatment before any liquid appears."""
    d = dimensions()
    r, floor, rim = d["saucer_radius"], d["saucer_floor"], d["saucer_height"]
    radius, thickness = d["slice_radius"], d["slice_thickness"]
    spacing_x, spacing_y = d["spacing_x"], d["spacing_y"]
    if not 0 < radius < r - 0.8 or not 0 < floor < rim or min(spacing_x, spacing_y) <= 2 * r:
        raise ValueError("The slices must fit on the inner floors and each saucer needs clear space around it")

    glaze = material("White china saucer", (0.86, 0.88, 0.9), (3, 3, 3), 0.005, 0.25)
    teal = material("Teal china bowl", (0.05, 0.42, 0.38), (3, 3, 3), 0.005, 0.25)
    rind = material("Dark cucumber rind", (0.049, 0.21, 0.023), (13, 13, 19), 0.019, 0.49)
    flesh = material("Cut cucumber", (0.36, 0.58, 0.1), (10, 10, 5), 0.014, 0.37)
    core = material("Seed core", (0.52, 0.7, 0.2), (10, 10, 5), 0.009, 0.4)
    seed = material("Flat cucumber seeds", (0.95, 0.91, 0.69), (16, 16, 9), 0.004)
    salt = material("Salt crystals", (0.98, 0.96, 0.9), (16, 16, 16), 0.004, 0.29)
    top = floor + thickness

    for side in (-1, 1):
        x = side * spacing_x / 2
        for row in (-1, 0, 1):
            y = row * spacing_y
            dish = _profile(
                "Saucer",
                x,
                y,
                [(r - 1, 0), (r - 0.5, 0.16), (r, rim - 0.1), (r - 0.12, rim), (r - 0.8, floor)],
                glaze,
            )
            skin = _profile(
                "Slice rind", x, y, [(radius - 0.06, floor), (radius, top - 0.05), (radius - 0.04, top)], rind
            )
            _profile("Slice flesh", x, y, [(radius - 0.11, top), (radius - 0.1, top + 0.012)], flesh)
            _profile("Faint seed core", x, y, [(1.37, top + 0.012), (1.36, top + 0.016)], core)
            for index in range(9):
                angle = tau * index / 9 + row * 0.2
                cx, cy = cos(angle), sin(angle)
                kernel = box(
                    "Cucumber seed", (x + 0.91 * cx, y + 0.91 * cy, top + 0.029), (0.38, 0.13, 0.032), seed, 0.014
                )
                kernel.rotation_euler.z = angle

            # Scatter the pinch over the whole cut with the even spiral of a sunflower head.
            for index in range(26 if side == 1 else 0):
                angle, reach = index * 2.4 + row, 2.2 * sqrt((index + 0.5) / 26)
                grain = box(
                    "Salt grain",
                    (x + reach * cos(angle), y + reach * sin(angle), top + 0.09),
                    (0.17, 0.16, 0.15),
                    salt,
                    0.02,
                )
                grain.rotation_euler.z = 2 * angle

            # Check the measured bounds of the separate supporting and supported meshes.
            low, high = min(v.co.z for v in skin), max(v.co.z for v in skin)
            clearance = dish[-1].co.xy.length - max(v.co.xy.length for v in skin)
            if not isclose(low, dish[-1].co.z, abs_tol=0.00001) or not isclose(high - low, thickness, abs_tol=0.00001):
                raise ValueError("Each slice must sit on its saucer at the specified thickness")
            if clearance <= 0 or min(spacing_x, spacing_y) <= 2 * max(v.co.xy.length for v in dish):
                raise ValueError("Neither the slice nor the saucer may extend into a neighbouring setup")

    bowl_x, bowl_r, bowl_top = d["bowl_x"], d["bowl_radius"], d["bowl_height"]
    bowl = _profile(
        "Salt bowl",
        bowl_x,
        0,
        [
            (bowl_r * 0.55, 0),
            (bowl_r * 0.85, bowl_top * 0.35),
            (bowl_r, bowl_top),
            (bowl_r - 0.25, bowl_top),
            (bowl_r * 0.72, bowl_top * 0.45),
            (bowl_r * 0.45, bowl_top * 0.3),
        ],
        teal,
    )
    _profile("Salt crystals in the bowl", bowl_x, 0, [(1.25, 0.88), (1.1, 1.0), (0.6, 1.12), (0.2, 1.15)], salt)
    gap = bowl_x - max(v.co.xy.length for v in bowl) - spacing_x / 2 - r
    if gap <= 0:
        raise ValueError("The salt bowl must stand clear of the salted saucers")

    print(
        f"Six slices measured {high - low:g} cm thick with {clearance:.2f} cm to their inner rims; "
        f"saucers at least {min(spacing_x, spacing_y) - 2 * r:.2f} cm apart; "
        f"salt bowl {gap:.2f} cm from the nearest saucer"
    )
    table = material("Warm wooden tabletop", (0.42, 0.28, 0.17), (8, 8, 4), 0.008)
    box("Tabletop", (0, 0, -0.5), (140, 120, 1), table, 0.12)
    light((-19, -11, 24), (4, 0, 0), 6600, 15)
    light((22, 10, 19), (4, 0, 0), 4200, 12)
