"""Build the tangram cat and verify three exact tilings on the tabletop.

Purpose: Check that the same seven pieces fill the cut square and form both pictured cats, including the
    reflected tail, without gaps or overlaps. Measure each height before saving the tail-up example.
Scope: Read centimetres from out/geometry.json. All edges follow the axes or the diagonals of the cutting grid.
    The check uses the top faces of the card meshes. The illustrative colours represent pencil shading.
Usage: Run make model tangram-cat or make render tangram-cat from the project root.
Outputs: Create seven solid pieces on a table, set the lights and report measured heights and areas.
Failure: Reject altered pieces, contact errors or a boundary that differs from the intended silhouette.
Used by: The shared Blender studio for chapter and card illustrations.
"""

from collections import Counter
from itertools import combinations
from math import dist, gcd, isclose

import bpy
from studio import box, dimensions, light, material


def _piece(name, points, thickness, colour):
    """Extrude a flat cardboard tile with its underside resting on the table."""
    n = len(points)
    vertices = [(x, y, z) for z in (0, thickness) for x, y in points]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, j + n, i + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tile = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(tile)
    mesh.materials.append(colour)
    return tile


def _edges(points):
    """Split long edges at lattice points so two short joins cancel one opposing long edge."""
    for (x, y), (a, b) in zip(points, points[1:] + points[:1]):
        count = gcd(a - x, b - y)
        dx, dy = (a - x) // count, (b - y) // count
        for _ in range(count):
            yield (x, y), (x + dx, y + dy)
            x, y = x + dx, y + dy


def _check(tiles, d, outline, label):
    """Compare all pair distances and cancel shared edges against the requested outer contour."""
    edge_counts = Counter()
    area = 0.0
    heights = []
    for name, tile in tiles.items():
        mesh = tile.data
        top = mesh.polygons[1]
        z = [v.co.z for v in mesh.vertices]
        if min(z) != 0 or not isclose(max(z), d["thickness"], abs_tol=1e-6) or top.normal.z < 0.999:
            raise ValueError(f"{name} must rest flat and face up")
        points = [tuple(mesh.vertices[i].co.xy) for i in top.vertices]
        distances = sorted(dist(a, b) for a, b in combinations(points, 2))
        expected = sorted(dist(a, b) for a, b in combinations(d["square"][name], 2))
        if distances != expected or any(int(v) != v for xy in points for v in xy):
            raise ValueError(f"{name} does not match the cut piece")
        area += top.area
        heights.extend(y for _, y in points)
        edge_counts.update(_edges([(int(x), int(y)) for x, y in points]))

    # With all faces wound upwards, the oriented boundary counts each covered region once.
    # A missing triangle or an overlap would leave an extra, uncancelled boundary.
    edge_counts.update(_edges(outline[::-1]))
    if any(n != edge_counts[b, a] for (a, b), n in edge_counts.items()) or area != 144:
        raise ValueError(f"{label} does not tile its outline")
    print(f"{label}: {len(tiles)} pieces, {area:g} cm², height {max(heights) - min(heights):g} cm")


def assemble() -> None:
    """Check all three layouts, then centre the cat with its tail up for both cameras."""
    d = dimensions()
    colours = {}
    for name, colour in d["colours"].items():
        rgb = tuple((channel / 255) ** 2.2 for channel in bytes.fromhex(colour[1:]))
        colours[name] = material(name, rgb, (18, 18, 18), 0.012)
    square = [(0, 0), (12, 0), (12, 12), (0, 12)]
    front = [(0, 9), (3, 6), (9, 0), (15, 0)]
    back = [(15, 6), (9, 12), (6, 9), (6, 15), (3, 12), (0, 15)]
    for label, parts, outline in [
        ("Square", d["square"], square),
        ("Tail down", d["cat"] | {"tail": d["lowered_tail"]}, front + [(18, -3), (18, 3)] + back),
        ("Tail up", d["cat"], front + [(18, 3), (18, 9)] + back),
    ]:
        tiles = {name: _piece(name, points, d["thickness"], colours[name]) for name, points in parts.items()}
        _check(tiles, d, outline, label)
        for tile in tiles.values():
            if label == "Tail up":
                tile.location = (-9, -7.5, 0)
            else:
                bpy.data.objects.remove(tile, do_unlink=True)

    table = material("Birch", (0.74, 0.64, 0.49), (0.15, 3, 3), 0.006)
    box("Table", (0, 0, -1), (80, 65, 2), table, 0.25)
    light((-16, -16, 20), (0, 0, 0), 4900, 11)
    light((17, 12, 26), (0, 0, 0), 1600, 20)
