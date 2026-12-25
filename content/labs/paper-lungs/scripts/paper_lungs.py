"""Build the paper-lung pouch and the hand-operated bag bellows.

Purpose: Check the air conduit with its two card collars and show the two bag shapes on the same worktop.
Scope: Read centimetres from the prepared out/geometry.json. The three pairs of bag heights are display geometry.
    The meshes do not predict the pressure, airflow, seam leakage or paper stiffness.
Usage: Run make model paper-lungs or make render paper-lungs at the repository root.
Outputs: Populate the shared Blender scene with the starting arrangement, a full bellows and flat lungs. Report the fit of each connection
    and the silhouette at each stroke before saving the preview.
Failure: Raise ValueError when bag sizes, the conduit, the collars or the contact with the worktop are
    inconsistent.
Used by: The lab builder and its illustrated opening workflow.
"""

from math import asin, cos, isclose, pi, sin, sqrt

import bpy
from geometry import mesh_object
from studio import box, dimensions, light, material


def _pouch(name, edge, side, width, depth, height, port_height, finish):
    """Mesh two curved paper or film surfaces meeting along the sealed outline."""
    steps = 20
    vertices = []
    # The inlet lip rises just enough to wrap around the tube on the tabletop.
    for top in (False, True):
        for row in range(steps + 1):
            v = row / steps
            for col in range(steps + 1):
                u = col / steps
                dome = sin(pi * u) * sin(pi * v)
                lip = port_height * max(0, 1 - u * 5) * max(0, 1 - abs(v - 0.5) * 8)
                z = lip + (height - 0.03) * dome + 0.03 if top else lip * 0.05
                vertices.append((edge + side * width * u, depth * (v - 0.5), z))

    stride = steps + 1
    layer = stride**2
    faces = []
    for row in range(steps):
        for col in range(steps):
            i = row * stride + col
            quad = (i, i + 1, i + stride + 1, i + stride)
            faces.extend((quad[::-1], tuple(j + layer for j in quad)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return part


def _verify(pouch, width, depth, height, side, edge):
    """Check extents from the finished bag mesh and identify the inner lip."""
    points = [v.co for v in pouch.data.vertices]
    for axis, expected in enumerate((width, depth, height)):
        values = [point[axis] for point in points]
        if not isclose(max(values) - min(values), expected, abs_tol=0.00001):
            raise ValueError(f"{pouch.name} does not match the assembled envelope")
    port = max((point for point in points if abs(point.x - edge) < 0.00001), key=lambda point: point.z)
    if not isclose(port.y, 0, abs_tol=0.00001) or not any(side * (p.x - edge) > 0 for p in points):
        raise ValueError("The bag port must face the straw")


def _lung_marks(edge, width, depth, height):
    """Trace two hand-drawn lobes and a windpipe pointing at the straw."""
    ink = material("Dark red pencil", (0.32, 0.045, 0.055), (14, 14, 14), 0.006)
    curve = bpy.data.curves.new("Two drawn lung lobes", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.075
    curve.bevel_resolution = 2
    for side in (-1, 1):
        outline = curve.splines.new("POLY")
        outline.points.add(47)
        outline.use_cyclic_u = True
        for index, point in enumerate(outline.points):
            angle = 2 * pi * index / len(outline.points)
            u = 0.52 + 0.25 * cos(angle)
            v = 0.5 + side * (0.18 + (0.11 - 0.03 * cos(angle)) * sin(angle))
            z = (height - 0.03) * sin(pi * u) * sin(pi * v) + 0.08
            point.co = (edge + width * u, depth * (v - 0.5), z, 1)
    for tip in (0.4, 0.6):
        pipe = curve.splines.new("POLY")
        pipe.points.add(12)
        for index, point in enumerate(pipe.points):
            u = 0.1 + 0.025 * index
            v = 0.5 + (tip - 0.5) * max(0, index - 6) / 6
            z = (height - 0.03) * sin(pi * u) * sin(pi * v) + 0.08
            point.co = (edge + width * u, depth * (v - 0.5), z, 1)
    item = bpy.data.objects.new("Pencil marks on paper lungs", curve)
    bpy.context.collection.objects.link(item)
    curve.materials.append(ink)


def _ridge(y: float, radius: float, pinch: float) -> float:
    """Return how far the pressed card stands off the middle plane at a distance from the straw.

    The card follows the straw up to the tangent and then runs straight down to the pinch line.

    Args:
        y: Distance from the straw axis, across the straw.
        radius: Outer radius of the straw.
        pinch: Distance where the two halves of the card meet.

    Returns:
        Height above the middle plane in centimetres.

    Examples:
        >>> _ridge(0, 0.3, 0.6)
        0.3
        >>> _ridge(2, 0.3, 0.6)
        0.0
    """
    y, touch = abs(y), radius**2 / pinch
    if y <= touch:
        return sqrt(radius**2 - y**2)
    return max(0.0, (pinch - y) * radius / sqrt(pinch**2 - radius**2))


def _collar(name: str, start: float, d: dict, finish: bpy.types.Material) -> None:
    """Fold one card strip round the straw and check its wings, keeping the straw in the middle of each half.

    Args:
        name: Blender object name.
        start: Lower edge of the collar along the straw.
        d: Lab dimensions in centimetres.
        finish: Material for the thin card.

    Raises:
        ValueError: If a wing is too narrow to hold glue and tape.

    Examples:
        >>> _collar("Bellows collar", -3, d, card)  # doctest: +SKIP
    """
    width, strip = d["collar"]
    radius, pinch, t = d["straw_diameter"] / 2, d["collar_pinch"], d["card_thickness"]
    # Going over the straw uses up a little of each half.
    over = 2 * (sqrt(pinch**2 - radius**2) + radius * asin(radius / pinch)) - 2 * pinch
    half = (strip / 2 - over) / 2
    if half - pinch < 1.5:
        raise ValueError("Each wing of the collar needs at least 1.5 cm for glue and tape")
    count = 80
    rows = [-half + 2 * half * i / count for i in range(count + 1)]
    outline = [(y, radius + t + _ridge(y, radius, pinch)) for y in rows]
    outline += [(y, max(0.0, radius - t - _ridge(y, radius, pinch))) for y in reversed(rows)]
    total = len(outline)
    vertices = [(x, y, z) for x in (start, start + width) for y, z in outline]
    faces = [(i, (i + 1) % total, total + (i + 1) % total, total + i) for i in range(total)]
    faces += [(i, i + 1, total - 2 - i, total - 1 - i) for i in range(count)]
    faces += [(total + i, 2 * total - 1 - i, 2 * total - 2 - i, total + i + 1) for i in range(count)]
    mesh_object(name, vertices, faces, finish)
    print(f"{name}: {2 * half:.2f} cm across, wings {half - pinch:.2f} cm flat on each side of the straw")


def _mouth_tape(name: str, side: int, size: tuple, height: float, d: dict, reach: float, finish: tuple) -> None:
    """Lay one tape strip half on the collar and half on the bag, following whichever stands higher.

    Args:
        name: Blender object name.
        side: Minus one for the bellows, one for the paper lungs.
        size: Bag depth across the straw and length along it.
        height: Highest point of the bag in this view.
        d: Lab dimensions in centimetres.
        reach: Half length of the tape across the straw.
        finish: Tape material.

    Examples:
        >>> _mouth_tape("Tape", 1, (12, 16), 0.8, d, 6, tape)  # doctest: +SKIP
    """
    depth, length = size
    radius, pinch, t = d["straw_diameter"] / 2, d["collar_pinch"], d["card_thickness"]
    wing = d["collar"][1] / 4
    edge = side * (d["straw_length"] / 2 - d["insertion"])
    columns, rows = 20, 120
    vertices = []
    for col in range(columns + 1):
        along = d["tape_width"] * (col / columns - 0.5)
        u = max(0.0, along / length)
        for row in range(rows + 1):
            y = -reach + 2 * reach * row / rows
            # Beyond the wings the strip slopes down to the bag lying on the table.
            card = max(0.03, (radius + t) * min(1.0, max(0.0, wing + 1 - abs(y)))) + _ridge(y, radius, pinch)
            dome = sin(pi * u) * sin(pi * min(1.0, max(0.0, y / depth + 0.5)))
            lip = 2 * radius * max(0, 1 - u * 5) * max(0, 1 - abs(y / depth) * 8)
            bag = lip + (height - 0.03) * dome + 0.03 if along >= 0 else 0.0
            vertices.append((edge + side * along, y, max(card, bag) + 0.05))
    stride = rows + 1
    faces = [
        (i, i + 1, i + stride + 1, i + stride)
        for col in range(columns)
        for i in range(col * stride, col * stride + rows)
    ]
    mesh_object(name, vertices, faces, finish)


def assemble() -> None:
    """Check all three stroke shapes and leave the starting arrangement on the worktop."""
    d = dimensions()
    radius = d["straw_diameter"] / 2
    length, insertion = d["straw_length"], d["insertion"]
    gap = length - 2 * insertion
    if not 0.06 < radius < insertion / 2 < gap / 2:
        raise ValueError("Each end of the tube needs room for a sleeve of tape")
    bare = gap - 2 * d["collar"][0]
    if bare < 1:
        raise ValueError("Leave at least 1 cm of bare straw between the collars")

    cream = material("Cream thin paper", (0.90, 0.82, 0.66), (18, 24, 19), 0.015)
    green = material("Mint zip bag", (0.10, 0.50, 0.42), (10, 11, 18), 0.003, 0.31)
    blue = material("Blue paper straw", (0.05, 0.26, 0.63), (15, 20, 19), 0.009)
    seal = material("Dark green zip", (0.01, 0.16, 0.13), (10, 11, 18), 0.003)
    tape = material("Yellow masking tape", (0.86, 0.55, 0.10), (18, 22, 23), 0.008)
    # Four rings retain an open bore throughout the two taped necks.
    steps = 32
    rings = [(end, wall) for end in (-length / 2, length / 2) for wall in (radius, radius - 0.06)]
    vertices = [
        (end, wall * cos(angle), radius + wall * sin(angle))
        for end, wall in rings
        for angle in (2 * pi * index / steps for index in range(steps))
    ]
    faces = []
    for index in range(steps):
        next_index = (index + 1) % steps
        for first, second in ((0, 1), (1, 3), (3, 2), (2, 0)):
            faces.append(
                (first * steps + index, first * steps + next_index, second * steps + next_index, second * steps + index)
            )
    mesh = bpy.data.meshes.new("Open paper straw")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tube = bpy.data.objects.new("Paper straw air path", mesh)
    bpy.context.collection.objects.link(tube)
    tube.data.materials.append(blue)
    extents = [abs((tube.matrix_world @ v.co).x) for v in tube.data.vertices]
    if not isclose(max(extents) - gap / 2, insertion, abs_tol=0.00001):
        raise ValueError("The straw must enter each sleeve")

    for press, (bellows_height, paper_height) in enumerate(zip(d["bellows_heights"], d["paper_heights"])):
        # The flat bag keeps a local inlet bulge around the straw.
        bellows_height = max(bellows_height, 2 * radius + 0.03)
        for name, side, size, height, finish in (
            ("Bellows", -1, d["bellows"], bellows_height, green),
            ("Paper lungs", 1, d["paper_bag"], paper_height, cream),
        ):
            depth, width = size
            pouch = _pouch(name, side * gap / 2, side, width, depth, height, 2 * radius, finish)
            _verify(pouch, width, depth, height, side, side * gap / 2)
            if press != 0:
                bpy.data.objects.remove(pouch, do_unlink=True)
        print(f"Stroke {press}: meshes {bellows_height:g} cm / {paper_height:g} cm, {insertion:g} cm straw overlap")
    paper_depth, paper_width = d["paper_bag"]
    _lung_marks(gap / 2, paper_width, paper_depth, d["paper_heights"][0])
    card = material("Thin brown card", (0.55, 0.33, 0.15), (16, 16, 16), 0.008)
    _collar("Bellows collar", -gap / 2, d, card)
    _collar("Paper collar", gap / 2 - d["collar"][0], d, card)
    print(f"Collars start {insertion:g} cm from each end and leave {bare:g} cm of bare straw between them")
    wing = d["collar"][1] / 4
    _mouth_tape("Tape on the bellows", -1, d["bellows"], d["bellows_heights"][0], d, wing + 0.8, tape)
    _mouth_tape("Tape across the paper mouth", 1, d["paper_bag"], d["paper_heights"][0], d, paper_depth / 2, tape)
    for offset in (0.40, 0.68):
        box(
            "Zip track",
            (-gap / 2 - d["bellows"][1] + offset, 0, 0.19),
            (0.15, d["bellows"][0] - 0.4, 0.18),
            seal,
            0.04,
        )
    table = material("Matte sand", (0.50, 0.43, 0.34), (11, 11, 11), 0.006)
    box("Desk", (0, 0, -0.5), (95, 80, 1), table, 0.05)
    light((-8, -11, 23), (0, 0, 0), 4900, 15)
    light((10, 9, 17), (0, 0, 0), 2350, 11)
