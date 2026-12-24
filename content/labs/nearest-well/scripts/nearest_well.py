"""Build the pencil map and verify its three nearest-well comparisons.

Purpose: Model a real-sized sheet with three houses and three wells for the opening illustration.
Scope: Read the grid, plotted centres and paper dimensions in centimetres from out/geometry.json.
    Reuse the shared tabletop and lighting, drawing each symbol as flat ink so its centre is the measurement point.
Usage: Run make model nearest-well or make render nearest-well from the repository root.
Outputs: Add the paper, grid and measured location marks to Blender and report every distance, also after well C moves, on standard output.
Failure: Raise an error if the assembled geometry is out of place or a house has the wrong or ambiguous nearest well.
Used by: The lab builder via the local studio runner for model preparation and both rendered opening views.
"""

from math import dist, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ink(name, points, z, pigment):
    """Place a simple flat mark just above the paper surface."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(*point, 0) for point in points], [], [tuple(range(len(points)))])
    mesh.update()
    mark = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(mark)
    mark.location.z = z
    mark.data.materials.append(pigment)
    return mark


def _label(text, x, y, z, pigment):
    """Write the same location identifier used on the worksheet."""
    glyph = bpy.data.curves.new(text, "FONT")
    glyph.body = text
    glyph.size = 0.78
    glyph.offset = 0.012
    glyph.align_x = "CENTER"
    label = bpy.data.objects.new(text, glyph)
    bpy.context.collection.objects.link(label)
    label.location = (x, y, z)
    glyph.materials.append(pigment)


def _grid(width, height, cell, half, z, pigment):
    """Rule the printed squares or the traced map lines across the whole map."""
    for i in range(round(width / cell) + 1):
        x = i * cell - width / 2
        points = [(x - half, -height / 2), (x + half, -height / 2), (x + half, height / 2), (x - half, height / 2)]
        _ink("Vertical grid line", points, z, pigment)
    for i in range(round(height / cell) + 1):
        y = i * cell - height / 2
        points = [(-width / 2, y - half), (width / 2, y - half), (width / 2, y + half), (-width / 2, y + half)]
        _ink("Horizontal grid line", points, z + 0.0005, pigment)


def _compare(wells, houses, expected, gap) -> None:
    """Report the distances and reject a map whose nearest well is wrong or too close to call."""
    for number, (house, letter) in enumerate(zip(houses, expected, strict=True), 1):
        lengths = dict(zip("ABC", (dist(house, well) for well in wells), strict=True))
        first, second = sorted(lengths, key=lengths.__getitem__)[:2]
        if first != letter or lengths[second] - lengths[first] < gap:
            raise ValueError(f"House {number} has the wrong nearest well or an indistinct result")
        print(
            f"House {number} distances (cm): " + ", ".join(f"{name} {length:.3f}" for name, length in lengths.items())
        )


def assemble() -> None:
    """Check symbol centres from the finished meshes and compare measured distances."""
    d = dimensions()
    width, height, cell = d["width"], d["height"], d["cell"]
    margin, thickness = d["margin"], d["paper_thickness"]
    paper = material("Ivory scrap paper", (0.95, 0.91, 0.82), (18, 18, 15), 0.003)
    faint = material("Printed squares", (0.36, 0.52, 0.62), (15, 15, 15), 0.001)
    grid = material("Pale blue grid", (0.07, 0.13, 0.17), (15, 15, 15), 0.001)
    ink = material("Graphite", (0.035, 0.045, 0.055), (14, 14, 14), 0.001)
    slate = material("Slate desktop", (0.17, 0.31, 0.36), (5, 5, 10), 0.015)
    sheet = box("Map sheet", (0, 0, thickness / 2), (width + 2 * margin, height + 2 * margin, thickness), paper, 0)
    box("Desktop", (0, 0, -0.5), (70, 60, 1), slate, 0.1)
    z = thickness + 0.003
    _grid(width, height, d["paper_square"], 0.008, z - 0.001, faint)
    _grid(width, height, cell, 0.020, z, grid)

    well_points = []
    house_points = []
    for label, colour, (x, y) in zip(
        "ABC", [(0.01, 0.29, 0.55), (0.68, 0.20, 0.055), (0.44, 0.16, 0.61)], d["wells"], strict=True
    ):
        x, y = x - width / 2, y - height / 2
        pigment = material(f"Crayon {label}", colour, (18, 18, 18), 0.002)
        bpy.ops.mesh.primitive_circle_add(vertices=40, radius=0.31, fill_type="NGON", location=(x, y, z + 0.002))
        ring = bpy.context.object
        ring.name = f"Well {label}"
        ring.data.materials.append(pigment)
        _label(label, x + 0.60, y + 0.10, z + 0.006, ink)
        well_points.append((x, y))
    for label, (x, y) in zip("123", d["houses"], strict=True):
        x, y = x - width / 2, y - height / 2
        silhouette = [
            (-0.25, -0.20),
            (0.25, -0.20),
            (0.25, 0.07),
            (0.32, 0.07),
            (0, 0.35),
            (-0.32, 0.07),
            (-0.25, 0.07),
        ]
        _ink(f"House {label}", [(x + dx, y + dy) for dx, dy in silhouette], z + 0.002, paper)
        outline = bpy.data.curves.new(f"House {label} outline", "CURVE")
        outline.dimensions = "3D"
        outline.bevel_depth = 0.032
        line = outline.splines.new("POLY")
        line.points.add(len(silhouette) - 1)
        for point, (dx, dy) in zip(line.points, silhouette, strict=True):
            point.co = (x + dx, y + dy, z + 0.004, 1)
        line.use_cyclic_u = True
        stroke = bpy.data.objects.new(outline.name, outline)
        bpy.context.collection.objects.link(stroke)
        outline.materials.append(ink)
        _label(label, x + 0.60, y + 0.10, z + 0.006, ink)
        house_points.append((x, y))

    # Read the positions back from the central dot meshes; the icons surround those measuring points.
    actual = []
    for x, y in well_points + house_points:
        dot = _ink("Centre dot", [(x - 0.075, y), (x, y - 0.075), (x + 0.075, y), (x, y + 0.075)], z + 0.006, ink)
        point = dot.data.polygons[0].center
        actual.append((point.x, point.y))
        if not (isclose(point.x, x, abs_tol=0.00001) and isclose(point.y, y, abs_tol=0.00001)):
            raise ValueError(f"Marker centre differs from its grid point {(x, y)}")
        if abs(point.x) > width / 2 or abs(point.y) > height / 2:
            raise ValueError("A location lies outside the paper grid")

    if not (
        isclose(sheet.dimensions.x, width + 2 * margin, abs_tol=0.00001)
        and isclose(sheet.dimensions.y, height + 2 * margin, abs_tol=0.00001)
    ):
        raise ValueError("The paper does not enclose the grid with the required margin")

    _compare(actual[:3], actual[3:], d["nearest"], d["readable_gap"])
    print("With well C moved:")
    moved = (d["moved_well_c"][0] - width / 2, d["moved_well_c"][1] - height / 2)
    _compare([*actual[:2], moved], actual[3:], d["nearest_after_move"], d["readable_gap"])

    target = Vector((0, 0, 0))
    light((-12, -9, 20), target, 4300, 18)
    light((10, 8, 15), target, 1600, 15)
