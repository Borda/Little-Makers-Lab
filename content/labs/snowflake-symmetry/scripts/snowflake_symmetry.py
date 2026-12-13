"""Build the cut paper shapes and measure how the rim notches repeat.

Purpose: Model how the same notch unfolds into different numbers of repeats on a paper circle.
Scope: Read centimetres from out/geometry.json and model the opened paper after each trial. A slight lift at each
    paper crease represents the material in the finished view and leaves the plan dimensions unchanged.
Usage: Run make model snowflake-symmetry or make lab snowflake-symmetry from the repository root.
Outputs: Verify the measured cuts and remaining paper, then leave the eight-notch flake in the illustration scene.
Failure: Raise an error for an invalid notch, a wrong repeat count or any misplaced cut.
Used by: The local Blender geometry and opening render for the snowflake lab.
"""

from math import asin, cos, dist, hypot, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _flake(radius, depth, half_mouth, count, thickness, paper):
    """Build the rim as connected sectors with one calibrated V in each sector."""
    angle = tau / count
    vertices = [(0.0, 0.0, thickness)]
    for index in range(count):
        start = index * angle
        middle = start + angle / 2
        arc = angle / 2 - half_mouth
        # The crease at the boundary and the notch at the centre remain connected in the radial mesh.
        left = [(start + arc * step / 14, radius) for step in range(15)]
        right = [(middle + half_mouth + arc * step / 14, radius) for step in range(14)]
        for bearing, reach in [*left, (middle, radius - depth), *right]:
            lift = 0.06 * (1 + cos(tau * (bearing - start) / angle))
            vertices.append((reach * cos(bearing), reach * sin(bearing), thickness + lift))

    mesh = bpy.data.meshes.new(f"{count} repeated notches")
    faces = [(0, i, 1 + i % (len(vertices) - 1)) for i in range(1, len(vertices))]
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper_flake = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(paper_flake)
    mesh.materials.append(paper)
    sheet = paper_flake.modifiers.new("Paper thickness", "SOLIDIFY")
    sheet.thickness = thickness
    return paper_flake


def _check_fit(flake, count, radius, depth, width):
    """Measure all tips and mouths on the connected paper mesh."""
    rim = [tuple(vertex.co.xy) for vertex in flake.data.vertices[1:]]
    tips = [index for index, (x, y) in enumerate(rim) if hypot(x, y) < radius - 1e-4]
    if len(tips) != count:
        raise ValueError(f"{count} layers produced {len(tips)} notches")
    spacing = 2 * (radius - depth) * sin(tau / (2 * count))
    for tip, following in zip(tips, tips[1:] + tips[:1]):
        actual = (
            radius - hypot(*rim[tip]),
            dist(rim[tip - 1], rim[(tip + 1) % len(rim)]),
            dist(rim[tip], rim[following]),
        )
        expected = (depth, width, spacing)
        if not all(isclose(a, b, abs_tol=1e-5) for a, b in zip(actual, expected)):
            raise ValueError(f"Notch dimensions or spacing changed: measured {actual}, expected {expected}")
    print(f"{count} layers: {len(tips)} notches, {depth:g} cm deep and {width:g} cm wide, tips {spacing:.2f} cm apart")


def assemble() -> None:
    """Check all the trial flakes and keep the three-fold result for the camera."""
    d = dimensions()
    radius, depth, width = d["diameter"] / 2, d["notch_depth"], d["notch_width"]
    if not (0 < depth < radius and 0 < width < 2 * radius):
        raise ValueError("The V must fit in the circle and preserve a connected centre")
    half_mouth = asin(width / (2 * radius))
    counts = [2**folds for folds in d["folds"]]
    if half_mouth >= tau / (2 * max(counts)):
        raise ValueError("The V would cross a straight fold boundary")
    paper = material("Frost white copy paper", (0.87, 0.94, 1.0), (12, 12, 17), 0.005)
    for count in counts:
        flake = _flake(radius, depth, half_mouth, count, d["paper_thickness"], paper)
        _check_fit(flake, count, radius, depth, width)
        if count != counts[-1]:
            bpy.data.objects.remove(flake, do_unlink=True)

    table = material("Dark petrol craft mat", (0.025, 0.18, 0.265), (8, 8, 8), 0.004)
    box("Table", (0, 0, -0.5), (140, 120, 1), table, 0.08)
    light((-12, -13, 16), (0, 0, 0), 3000, 11)
    light((11, 6, 12), (0, 0, 0), 1000, 16)
