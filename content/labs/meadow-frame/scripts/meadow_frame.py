"""Build two examples of equal-area plant samples for the meadow frame activity.

Purpose: Show the same string loop on a lawn and on the ground beneath a tree.
Scope: Make two representations of plant cover and measure the final square cord meshes in
    centimetres. The stylised specimen shapes illustrate what to observe; their mix is an example.
Usage: Run make model meadow-frame or make lab meadow-frame from the repository root.
Outputs: Add the string, vegetation, textured ground and area lights to the shared studio. Report
    the side and area of each square, spacing and minimum leaf margin in the Blender log.
Failure: Raise ValueError if either square has an unexpected mesh dimension or if plants
    cross the frame in the model example.
Used by: tools/studio.py prepares the two opening views for the meadow frame card.
"""

from math import cos, isclose, pi, sin, tau
from random import Random

import bpy
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, mat):
    """Add a single coloured mesh for a group of similar plant parts."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(mat)
    return obj


def _leaf(vertices, faces, x, y, angle, reach, width, rise, height=0.0):
    """Append a tapered blade that arches away from the stem."""
    first = len(vertices)
    for i, t in enumerate((0.0, 0.25, 0.57, 0.8, 1.0)):
        spread = width * sin(pi * t)
        for offset in (-spread, spread):
            vertices.append(
                (
                    x + reach * t * cos(angle) - offset * sin(angle),
                    y + reach * t * sin(angle) + offset * cos(angle),
                    height + 0.1 + rise * (0.32 * t + sin(pi * t) * 0.68),
                )
            )
        if i:
            j = first + i * 2
            faces.append((j - 2, j - 1, j + 1, j))


def _sample(name, center_x, side, margin, grass, broad, roundleaf, seed):
    """Create distinct grass and broadleaf profiles using a reproducible layout."""
    rng = Random(seed)
    near = side / 2 - margin
    margins = []
    for mat, groups, blades, length, width, height in (
        (grass, 220 if seed == 18 else 75, 4, 3.8, 0.29, 6.2),
        (broad, 11, 6, 3.5, 1.85, 2.8),
        (roundleaf, 8 if seed == 18 else 0, 5, 2.4, 1.12, 4.0),
    ):
        if not groups:
            continue
        vertices: list[tuple[float, float, float]] = []
        faces: list[tuple[int, int, int, int]] = []
        for _ in range(groups):
            x = center_x + rng.uniform(-near, near)
            y = rng.uniform(-near, near)
            direction = rng.uniform(0, tau)
            for i in range(blades):
                _leaf(vertices, faces, x, y, direction + i * tau / blades, length * rng.uniform(0.66, 1), width, height)
        obj = _mesh(f"{name} {mat.name}", vertices, faces, mat)
        margins.append(side / 2 - max(max(abs(v.co.x - center_x), abs(v.co.y)) for v in obj.data.vertices))
    if min(margins) <= 0:
        raise ValueError(f"{name} has a model leaf outside the frame")
    print(f"{name} leaves: {min(margins):.2f} cm minimum margin to the cord centre line")


def assemble() -> None:
    """Place two copies of the reference square and check the sampled areas."""
    d = dimensions()
    side, spacing, diameter = d["side"], d["centre_spacing"], d["cord_diameter"]
    if spacing <= side + diameter or d["leaf_margin"] <= diameter:
        raise ValueError("The two squares need separate samples and room for the cord")
    earth = material("Dark earth", (0.19, 0.115, 0.038), (0.6, 0.55, 1), 0.52)
    moss = material("Short lawn", (0.18, 0.24, 0.046), (0.7, 0.9, 1), 0.48)
    cord = material("Coral cotton cord", (0.83, 0.14, 0.041), (8, 8, 13), 0.065)
    grass = material("Slender grass blades", (0.28, 0.43, 0.06), (3, 5, 3), 0.052)
    broad = material("Broad ground leaves", (0.10, 0.36, 0.065), (3, 6, 6), 0.085)
    roundleaf = material("Rounded leaves", (0.36, 0.53, 0.11), (4, 5, 4), 0.069)
    for name, center_x, ground, seed in (("Lawn", -spacing / 2, moss, 18), ("Under tree", spacing / 2, earth, 73)):
        box(f"{name} terrain", (center_x, 0, -2), (spacing, side + 15, 4), ground, 0)
        _sample(name, center_x, side, d["leaf_margin"], grass, broad, roundleaf, seed)
        data = bpy.data.curves.new(f"{name} string", "CURVE")
        data.dimensions = "3D"
        data.bevel_depth = diameter / 2
        data.materials.append(cord)
        spline = data.splines.new("POLY")
        spline.points.add(3)
        spline.use_cyclic_u = True
        half = side / 2
        for point, (dx, dy) in zip(
            spline.points, [(-half, -half), (half, -half), (half, half), (-half, half)], strict=True
        ):
            point.co = (center_x + dx, dy, diameter / 2, 1)
        loop = bpy.data.objects.new(f"{name} loop", data)
        bpy.context.collection.objects.link(loop)
        bpy.context.view_layer.update()
        evaluated = loop.evaluated_get(bpy.context.evaluated_depsgraph_get())
        points = [evaluated.matrix_world @ vertex.co for vertex in evaluated.to_mesh().vertices]
        evaluated.to_mesh_clear()
        size = side + diameter / 2**0.5
        width = max(v.x for v in points) - min(v.x for v in points)
        depth = max(v.y for v in points) - min(v.y for v in points)
        if not (isclose(width, size, abs_tol=0.005) and isclose(depth, size, abs_tol=0.005)):
            raise ValueError(f"{name} frame measures {width:.2f} × {depth:.2f} cm outside the cord")
        if not isclose(min(v.z for v in points), 0, abs_tol=0.005):
            raise ValueError(f"{name} cord must rest on the ground")
        print(f"{name}: {side:g} × {side:g} cm cord centre lines; {side**2:g} cm²; {width:.2f} × {depth:.2f} cm outer")

    light((-55, -65, 123), (0, 0, 0), 75_000, 105)
    light((70, 53, 101), (0, 0, 2), 38_000, 80)
