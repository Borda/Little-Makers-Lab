"""Build the three resealable sound props and check that their contents fit.

Purpose: Let readers see the matching bags and identify the two fillings and the empty reference in the opening view.
Scope: Read centimetres from out/geometry.json and model the powder mound, paper scraps, pouch skins and zipper seams.
    The fillings occupy an illustrative footprint. The scene does not measure sound or model a hand squeezing a bag.
Usage: Run make model movie-footsteps or make render movie-footsteps from the repository root.
Outputs: Populate the shared tabletop scene and print the measurements of the pouch and its closing edge.
Failure: Raise if any two bags overlap, a filling reaches the seal or a zipper fails to span its opening.
Used by: The movie-footsteps model and render workflow.
"""

from math import cos, isclose, pi, sin
from random import Random

import bpy
from studio import box, dimensions, light, material


def _surface(name, centre_x, y_range, width, height, finish):
    """Sample a tabletop surface or a bag skin on a regular grid."""
    divisions = 24
    low_y, high_y = y_range
    vertices = []
    for row in range(divisions + 1):
        y = low_y + (high_y - low_y) * row / divisions
        for column in range(divisions + 1):
            x = width * (column / divisions - 0.5)
            vertices.append((centre_x + x, y, height(x, y)))
    stride = divisions + 1
    faces = [(i, i + 1, i + 1 + stride, i + stride) for i in range(divisions * stride) if i % stride < divisions]
    mesh = bpy.data.meshes.new(f"{name} mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    surface = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(surface)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return surface


def _height(x, y, width, depth, peak):
    """Round the sides of a flat mound where the filling meets the film."""
    distance = (2 * x / width) ** 6 + (2 * y / depth) ** 6
    return peak * max(0, 1 - distance) ** 0.55


def _cornflour(centre, width, depth, base, peak, finish):
    """Shape a low powder mound with an irregular, rounded footprint."""
    count = 48
    rings = (0.25, 0.52, 0.78, 0.91, 1)
    vertices = [(centre[0], centre[1], base + peak)]
    for radius in rings:
        for index in range(count):
            angle = index * 2 * pi / count
            edge = radius * (0.93 + 0.055 * cos(3 * angle) + 0.03 * sin(7 * angle))
            rise = peak * (1 - radius * radius) ** 0.82
            vertices.append(
                (
                    centre[0] + edge * width / 2 * cos(angle),
                    centre[1] + edge * depth / 2 * sin(angle),
                    base + rise * (1 + 0.045 * radius * sin(5 * angle)),
                )
            )
    faces = [(0, 1 + index, 1 + (index + 1) % count) for index in range(count)]
    for ring in range(len(rings) - 1):
        first = 1 + ring * count
        outer = first + count
        for index in range(count):
            next_index = (index + 1) % count
            faces.append((first + index, outer + index, outer + next_index, first + next_index))
    mesh = bpy.data.meshes.new("Cornflour mound mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mound = bpy.data.objects.new("Cornflour mound", mesh)
    bpy.context.collection.objects.link(mound)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return mound


def _paper_scraps(centre, fill_width, fill_depth, fill_y, film, shade):
    """Lay small creased scraps over the mound so each is visible through the film."""
    rng = Random(2401)
    vertices = []
    faces = []
    for _ in range(120):
        radius, angle = rng.uniform(0, 0.77) ** 0.5, rng.uniform(0, 2 * pi)
        x, y = radius * fill_width / 2 * cos(angle), radius * fill_depth / 2 * sin(angle)
        z = film + _height(x, y, fill_width, fill_depth, 0.72)
        turn, length = rng.uniform(0, 2 * pi), rng.uniform(0.19, 0.34)
        dx, dy = length * cos(turn), length * sin(turn)
        start = len(vertices)
        vertices.extend(
            [
                (centre + x - dx, fill_y + y - dy, z),
                (centre + x + dx, fill_y + y + dy, z),
                (centre + x - dy * 0.7, fill_y + y + dx * 0.7, z + 0.09),
                (centre + x + dy, fill_y + y - dx, z - 0.025),
            ]
        )
        faces.extend([(start, start + 1, start + 2), (start + 1, start, start + 3)])
    mesh = bpy.data.meshes.new("Creased paper fragments")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    scraps = bpy.data.objects.new("Torn kraft paper", mesh)
    bpy.context.collection.objects.link(scraps)
    for finish in shade:
        mesh.materials.append(finish)
    for face in mesh.polygons:
        face.material_index = rng.randrange(len(shade))
    return scraps


def assemble() -> None:
    """Check comparable bag dimensions, closing seams and room for each filling."""
    d = dimensions()
    width, depth, spacing = d["width"], d["depth"], d["spacing"]
    film, zip_depth = d["film"], d["zip_depth"]
    fill_width, fill_depth, fill_height, fill_y = (
        d[key] for key in ("fill_width", "fill_depth", "fill_height", "fill_y")
    )
    zip_near = depth / 2 - 0.9 - zip_depth / 2
    if not 0 < fill_width + 0.65 < width < spacing or not 0 < film < 0.1:
        raise ValueError("Provide space around the fill and separate the bags")
    if not -depth / 2 < fill_y - fill_depth / 2 - 0.37 < fill_y + fill_depth / 2 + 0.37 < zip_near:
        raise ValueError("The fill must stay clear of both end seams")
    clear = material("Soft transparent film", (0.50, 0.75, 0.84), (14, 11, 40), 0.007, 0.24)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.27
    seam = material("Blue closing strip", (0.09, 0.47, 0.59), (38, 44, 43), 0.005, 0.36)
    powder = material("Cornflour", (0.92, 0.90, 0.81), (97, 82, 71), 0.027, 0.88)
    kraft = [
        material("Torn tan wrapping paper", (0.67, 0.38, 0.13), (31, 35, 29), 0.015),
        material("Torn ochre wrapping paper", (0.79, 0.54, 0.25), (39, 36, 44), 0.015),
        material("Torn rust packing paper", (0.53, 0.23, 0.055), (42, 44, 40), 0.015),
    ]
    for suffix, x in zip(("A", "B", "C"), (-spacing, 0, spacing), strict=True):
        lift = 0.075 if suffix == "C" else fill_height

        def skin_height(local_x, y, lift=lift):
            """Leave a flat seam around the pocket reserved for a filling."""
            return 2 * film + _height(local_x, y - fill_y, fill_width + 0.65, fill_depth + 0.74, lift)

        box(f"Bag {suffix} bottom film", (x, 0, film / 2), (width, depth, film), clear, 0.016)
        # Welded side and end strips join the two film faces around the pocket.
        for sign in (-1, 1):
            box(
                f"Bag {suffix} side seam",
                (x + sign * (width / 2 - 0.06), 0, film),
                (0.12, depth, 2 * film),
                clear,
                0.012,
            )
            box(f"Bag {suffix} end seam", (x, sign * (depth / 2 - 0.06), film), (width, 0.12, 2 * film), clear, 0.012)
        skin = _surface(f"Bag {suffix} top film", x, (-depth / 2, depth / 2), width, skin_height, clear)
        zipper = box(
            f"Bag {suffix} closed zipper",
            (x, depth / 2 - 0.9, 2 * film + 0.04),
            (width, zip_depth, 0.08),
            seam,
            0.035,
        )
        edge = max(vertex.co.x for vertex in skin.data.vertices) - min(vertex.co.x for vertex in skin.data.vertices)
        depth_actual = max(vertex.co.y for vertex in skin.data.vertices) - min(
            vertex.co.y for vertex in skin.data.vertices
        )
        if not isclose(edge, zipper.dimensions.x, abs_tol=0.00001) or not isclose(depth_actual, depth, abs_tol=0.00001):
            raise ValueError(f"Bag {suffix}: the zipper must span the same sized opening")
        if suffix == "A":
            fill = _cornflour((x, fill_y), fill_width, fill_depth, film, fill_height - 0.12, powder)
        elif suffix == "B":
            fill = _paper_scraps(x, fill_width, fill_depth, fill_y, film, kraft)
        else:
            print(f"Bag {suffix}: {edge:g} x {depth_actual:g} cm; empty reference with full-width seal")
            continue
        if not all(
            abs(vertex.co.x - x) < edge / 2
            and -depth / 2 < vertex.co.y < zip_near
            and film - 0.00001 <= vertex.co.z < skin_height(vertex.co.x - x, vertex.co.y)
            for vertex in fill.data.vertices
        ):
            raise ValueError(f"Bag {suffix}: the filling must fit under the film and away from the seam")
        clearance = zip_near - max(vertex.co.y for vertex in fill.data.vertices)
        print(f"Bag {suffix}: {edge:g} x {depth_actual:g} cm; filling clears seal by {clearance:.2f} cm")
    print(f"Three matching {width:g} cm seals, {spacing - width:g} cm between bags")
    table = material("Muted marine tabletop", (0.20, 0.35, 0.43), (16, 23, 11), 0.013)
    box("Table", (0, 0, -0.5), (95, 84, 1), table, 0.15)
    light((-20, -14, 24), (0, 0, 0), 3500, 15)
    light((17, 7, 18), (0, 0, 0), 1600, 10)
