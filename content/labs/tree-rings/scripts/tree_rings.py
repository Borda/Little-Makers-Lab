"""Model a small stump with an aligned paper strip.

Purpose: Show how a paper edge picks up the spacing of successive annual boundaries.
Scope: Read the three sets of radial distances in centimetres from out/geometry.json. Interpolate between
    those directions for a continuous, deliberately simplified sample. The data describe an illustration
    of uneven growth and do not estimate the growth of a particular tree.
Usage: Run make model tree-rings or make render tree-rings from the project root.
Outputs: Add wood, bark and one blank strip to the shared studio and print the measured gaps on each ray.
Failure: Raise ValueError if boundaries cross, paper misses the wood or marks do not line up with the rings.
Used by: tools/studio.py during model preparation and illustrated publication.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material

SAMPLES = 192


def _stump(d):
    """Join alternating bands of earlywood and latewood into one flat face above ridged bark."""
    wood = material("Earlywood", (0.89, 0.56, 0.23), (2, 20, 2), 0.013)
    late = material("Latewood", (0.37, 0.13, 0.04), (3, 18, 3), 0.008)
    bark = material("Bark", (0.16, 0.066, 0.027), (5, 5, 0.6), 0.11)
    height = d["height"]
    vertices = []
    faces = []
    bands = []
    boundaries = []
    angles = [tau * i / SAMPLES for i in range(SAMPLES)]

    def loop(radii, z, colour):
        """Close the central disc or bridge a new perimeter to the previous one."""
        start = len(vertices)
        vertices.extend((r * cos(a), r * sin(a), z) for a, r in zip(angles, radii, strict=True))
        if not start:
            faces.append(tuple(range(SAMPLES)))
            bands.append(colour)
            return
        for i in range(SAMPLES):
            j = start + i
            k = start + (i + 1) % SAMPLES
            faces.append((j - SAMPLES, j, k, k - SAMPLES))
            bands.append(colour)

    previous = [0.0] * SAMPLES
    for right, ahead, left in zip(d["right"], d["ahead"], d["left"], strict=True):
        # The small ripples vanish at each measurement direction.
        mean = (right + left) / 2
        radii = [
            mean + (right - mean) * cos(a) + (ahead - mean) * sin(a) + 0.04 * sin(8 * a) + 0.02 * sin(20 * a)
            for a in angles
        ]
        if any(r - d["latewood"] <= old for r, old in zip(radii, previous)):
            raise ValueError("Growth rings must leave room for both light and dark wood")
        loop([r - d["latewood"] for r in radii], height, 0)
        boundaries.append(len(vertices))
        loop(radii, height, 1)
        previous = radii
    outside = [r + d["bark"] + 0.08 * sin(a * 31) + 0.05 * cos(a * 57) for a, r in zip(angles, previous)]
    loop(outside, height, 2)
    loop([r + 0.12 for r in outside], 0, 2)
    faces.append(tuple(reversed(range(len(vertices) - SAMPLES, len(vertices)))))
    bands.append(2)
    mesh = bpy.data.meshes.new("Stump section")
    mesh.from_pydata(vertices, [], faces)
    for surface in (wood, late, bark):
        mesh.materials.append(surface)
    for face, colour in zip(mesh.polygons, bands, strict=True):
        face.material_index = colour
    mesh.update()
    stump = bpy.data.objects.new("Stump", mesh)
    bpy.context.collection.objects.link(stump)
    return mesh, boundaries


def _paper_trials(d, mesh, boundaries):
    """Align the top edge of the strip with three radii in turn, retaining the right-hand trial."""
    paper = material("White paper", (0.99, 0.98, 0.92), (13, 13, 13), 0.002)
    graphite = material("Graphite", (0.024, 0.031, 0.043), (16, 16, 16), 0.001)
    length, width, thickness = d["strip_length"], d["strip_width"], d["paper"]
    top = d["height"] + thickness
    for quarter, direction in ((2, "left"), (1, "ahead"), (0, "right")):
        strip = box("Paper", (length / 2, -width / 2, top - thickness / 2), (length, width, thickness), paper, 0)
        marks = [
            box("Tick", (r, -width / 4, top + 0.002), (0.044, width / 2, 0.004), graphite, 0) for r in d[direction]
        ]
        for obj in [strip, *marks]:
            obj.rotation_euler.z = quarter * pi / 2
            obj.location = obj.rotation_euler.to_matrix() @ obj.location
        bpy.context.view_layer.update()
        corners = [strip.matrix_world @ v.co for v in strip.data.vertices]
        start = min(corners, key=lambda p: p.length)
        if start.xy.length > 1e-5 or not isclose(start.z, d["height"], abs_tol=1e-5):
            raise ValueError("Paper corner must touch the pith")
        end = max(abs(p[quarter % 2]) for p in corners)
        breadth = max(abs(p[1 - quarter % 2]) for p in corners)
        if not isclose(end, length, abs_tol=1e-5) or not isclose(breadth, width, abs_tol=1e-5):
            raise ValueError(f"Incorrect paper dimensions facing {direction}")
        distances = [0.0]
        for offset, mark in zip(boundaries, marks, strict=True):
            edge = mesh.vertices[offset + quarter * SAMPLES // 4].co
            points = [mark.matrix_world @ v.co for v in mark.data.vertices]
            # The two nearest bottom corners straddle the dark edge by half the stroke width.
            first, second = sorted(points, key=lambda p: (p - edge).length)[:2]
            tick = (first + second) / 2
            if (tick.xy - edge.xy).length > 1e-5 or not isclose(tick.z - edge.z, thickness, abs_tol=1e-5):
                raise ValueError(f"Tick misses the {direction} boundary")
            distances.append(edge.xy.length)
        if end <= distances[-1]:
            raise ValueError("Paper must reach beyond the last ring")
        gaps = [round(y - x, 3) for x, y in pairwise(distances)]
        print(f"Growth widths {direction} (cm): {gaps}")
        # The opening keeps only a blank strip, so it does not give the widest ring away.
        for obj in [strip, *marks] if quarter else marks:
            bpy.data.objects.remove(obj, do_unlink=True)


def assemble() -> None:
    """Check all three radial traces and light the retained example."""
    d = dimensions()
    mesh, boundaries = _stump(d)
    _paper_trials(d, mesh, boundaries)
    floor = material("Blue surface", (0.19, 0.51, 0.68), (7, 7, 7), 0.008)
    box("Surface", (0, 0, -0.5), (70, 70, 1), floor, 0)
    light((-12, -9, 18), (0, 0, 1), 3700, 11)
    light((9, 6, 12), (0, 0, 1), 1400, 9)
