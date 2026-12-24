"""Check the starting layout and cargo space for the mitt comparison.

Purpose: Model the tabletop transfer station and verify that both surfaces hold the same five lids.
Scope: Dimensions supplied through the studio are in centimetres. The mitt is a resting cloth shape for scale.
    The model does not simulate a child's hand, the grip, timing or the settling of dropped lids.
Usage: Run make model spacesuit-gloves from the repository root.
Outputs: Save a scene showing the paper, lids, mitt and cargo bay. Print the fit margins on both surfaces.
Failure: Raise if any lid is unsupported, the layouts overlap, or the open cargo bay cannot hold all five lids.
Used by: The shared Blender studio and the illustrated opening for Working in a spacesuit.
"""

from itertools import combinations
from math import cos, hypot, sin, tau

import bpy
from studio import box, dimensions, light, material


def _lid(diameter: float, height: float, finish: bpy.types.Material) -> bpy.types.Mesh:
    """Shape a screw lid with a shallow inset and fine edge ridges."""
    r = diameter / 2
    rings = [
        (r - 0.1, 0),
        (r, 0.1),
        (r, height - 0.13),
        (r - 0.08, height),
        (r - 0.27, height),
        (r - 0.32, height - 0.1),
    ]
    count = 96
    vertices = []
    faces = [tuple(reversed(range(count))), tuple(range((len(rings) - 1) * count, len(rings) * count))]
    for ring, (radius, z) in enumerate(rings):
        for i in range(count):
            angle = tau * i / count
            radial = radius - (0.036 if ring in (1, 2) and i % 2 else 0)
            vertices.append((radial * cos(angle), radial * sin(angle), z))
            if ring:
                a = ring * count + i
                b = ring * count + (i + 1) % count
                faces.append((a - count, b - count, b, a))
    mesh = bpy.data.meshes.new("Ribbed lid")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    return mesh


def _smooth(outline: list[list[float]], parts: int = 6) -> list[tuple[float, float]]:
    """Round the corners of a closed outline with a curve through all its points."""
    points = []
    for i in range(len(outline)):
        a, b, c, d = (outline[(i + k) % len(outline)] for k in (-1, 0, 1, 2))
        if i == len(outline) - 1:  # keep the straight wrist opening
            points.append((b[0], b[1]))
            continue
        if i == 0:
            a = b
        if i == len(outline) - 2:
            d = c
        for step in range(parts):
            t = step / parts
            x, y = (
                0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t**2 + (3 * q - p - 3 * r + s) * t**3)
                for p, q, r, s in zip(a, b, c, d, strict=True)
            )
            points.append((x, y))
    return points


def _mitt(
    outline: list[list[float]], origin: list[float], finish: bpy.types.Material, seam: bpy.types.Material
) -> None:
    """Show the padded mitt with its thumb and stitched perimeter."""
    curve = _smooth(outline)
    size = len(curve)
    rings = [(0.92, 0.05), (1.0, 0.45), (1.0, 0.72), (0.96, 1.15), (0.87, 1.62), (0.69, 1.90)]
    vertices = [(x * scale, y * scale, z) for scale, z in rings for x, y in curve]
    faces = [tuple(reversed(range(size))), tuple(range((len(rings) - 1) * size, len(rings) * size))]
    for ring in range(1, len(rings)):
        for i in range(size):
            start = ring * size
            a, b = start + i, start + (i + 1) % size
            faces.append((a - size, b - size, b, a))
    mesh = bpy.data.meshes.new("Padded cloth")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    mesh.materials.append(seam)
    for polygon in mesh.polygons[2:]:
        polygon.use_smooth = True
        if size + 2 <= polygon.index < 2 * size + 2:
            polygon.material_index = 1
    glove = bpy.data.objects.new("Oven mitt", mesh)
    glove.location = (*origin, 0)
    bpy.context.collection.objects.link(glove)
    bevel = glove.modifiers.new("Soft perimeter", "BEVEL")
    bevel.width = 0.09
    bevel.segments = 3

    # A ribbed binding at the wrist adds the recognizable edge of the opening.
    box("Wrist binding", (origin[0] - 8.6, origin[1], 0.93), (1.4, 6.35, 1.75), seam, 0.21)


def assemble() -> None:
    """Build the work station and measure lid clearance at the start and in the bay."""
    d = dimensions()
    table = material("Pale blue tabletop", (0.36, 0.48, 0.56), (10, 10, 10), 0.017)
    paper = material("Natural paper", (0.74, 0.70, 0.58), (35, 36, 36), 0.009)
    bay = material("Blue cargo box", (0.09, 0.42, 0.45), (20, 21, 21), 0.014)
    cloth = material("Saffron woven cotton", (0.72, 0.31, 0.066), (25, 30, 21), 0.09)
    seam = material("Russet binding", (0.34, 0.09, 0.043), (21, 21, 27), 0.044)
    lids = material("Blue plastic", (0.06, 0.25, 0.58), (28, 29, 29), 0.006, 0.29)
    box("Table", (0, 0, -0.5), (110, 90, 1), table, 0.12)
    start_x, bay_x = d["start_x"], d["bay_x"]
    paper_w, paper_l, paper_h = d["paper"]
    floor = box("Marked starting sheet", (start_x, 1, paper_h / 2), tuple(d["paper"]), paper, 0.007)
    width, length, height = d["cargo_bay"]
    wall = d["wall"]
    box("Cargo floor", (bay_x, 1, wall / 2), (width + 2 * wall, length + 2 * wall, wall), bay, 0.13)
    for side in (-1, 1):
        z = wall + height / 2
        box("Box end", (bay_x + side * (width + wall) / 2, 1, z), (wall, length, height), bay, 0.12)
        box("Box side", (bay_x, 1 + side * (length + wall) / 2, z), (width + 2 * wall, wall, height), bay, 0.12)

    lid_diameter, lid_thickness = d["lid"]
    mesh = _lid(lid_diameter, lid_thickness, lids)
    cargo = []
    for index, (x, y) in enumerate(d["positions"], 1):
        obj = bpy.data.objects.new(f"Cargo lid {index}", mesh)
        obj.location = (start_x + x, 1 + y, floor.dimensions.z)
        bpy.context.collection.objects.link(obj)
        cargo.append(obj)
    bpy.context.view_layer.update()
    radius = cargo[0].dimensions.x / 2
    lid_height = cargo[0].dimensions.z
    if len(cargo) != 5 or any(
        hypot(a.location.x - b.location.x, a.location.y - b.location.y) <= 2 * radius for a, b in combinations(cargo, 2)
    ):
        raise ValueError("Set out five lids without overlap")

    for label, w, l in [("Marked paper", paper_w, paper_l), ("Cargo bay", width, length)]:
        # The same five centres are possible at both stations. A successful timed run can leave them elsewhere inside.
        margin = min(
            min(w / 2 - abs(obj.location.x - start_x), l / 2 - abs(obj.location.y - 1)) - radius for obj in cargo
        )
        if margin <= 0 or height < lid_height:
            raise ValueError(f"{label} cannot hold all five lids")
        print(f"{label}: 5 lids of {2 * radius:.2f} cm diameter fit, with {margin:.2f} cm minimum edge clearance")
    _mitt(d["mitt_outline"], d["mitt_origin"], cloth, seam)
    light((-20, -17, 26), (0, -2, 0), 5200, 21)
    light((22, 14, 23), (0, -2, 0), 3600, 18)
