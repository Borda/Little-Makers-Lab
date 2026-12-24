"""Build and measure a campsite tile beside its paper plan, turned as at the start of a trial.

Purpose: Give the illustrator a model of the two landmarks, stationary target and common viewpoint.
Scope: Dimensions are centimetres. The target stays put through the three starting rotations of the sheet.
Usage: Run make model landmark-map or make render landmark-map from the repository root.
Outputs: Populate the shared Blender studio with a miniature campsite and a paper plan.
Failure: Out-of-bounds features, incorrect bearings and mesh placement errors stop the build before publication.
Used by: The workspace's model and lab builders. This static scene checks a plan's geometry and fit for the
    depicted trial. How well a child can draw and orient a plan stays a family trial question.
"""

from itertools import combinations
from math import atan2, dist, isclose, radians

import bpy
from garden import picnic_table
from mathutils import Matrix
from studio import box, dimensions, material


def _bounds(obj):
    """Measure the horizontal footprint of a placed mesh."""
    vertices = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*vertices, strict=True))[:2]


def _center(bounds):
    """Return a feature location at the midpoint of its footprint."""
    return tuple((low + high) / 2 for low, high in bounds)


def _place(center, offset):
    """Place a point relative to the centre of its ground tile or sheet."""
    return tuple(base + delta for base, delta in zip(center, offset, strict=True))


def _pitch(location, size, base, canvas, trim):
    """Model the canopy as a triangular prism with a contrasting entry flap."""
    x, y = location
    width, length, height = size
    corners = [(-width / 2, 0), (width / 2, 0), (0, height)]
    mesh = bpy.data.meshes.new("Canvas canopy")
    mesh.from_pydata(
        [(x + dx, y + end, base + z) for end in (-length / 2, length / 2) for dx, z in corners],
        [],
        [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (0, 3, 5, 2), (1, 2, 5, 4)],
    )
    mesh.update()
    tent = bpy.data.objects.new("A-frame tent", mesh)
    bpy.context.collection.objects.link(tent)
    mesh.materials.append(canvas)
    mesh.materials.append(trim)
    mesh.polygons[0].material_index = 1
    return tent


def _check_fit(tile, sheet, features, symbols, ratio):
    """Match measured feature bearings and check spacing on both surfaces."""
    for substrate, items in ((tile, features), (sheet, symbols)):
        frame = _bounds(substrate)
        footprints = [_bounds(item) for item in items]
        for footprint in footprints:
            if not all(
                edge_low <= low < high <= edge_high
                for (low, high), (edge_low, edge_high) in zip(footprint, frame, strict=True)
            ):
                raise ValueError(f"{substrate.name}: a feature extends outside its surface")
        for first, second in combinations(footprints, 2):
            if all(a <= d and c <= b for (a, b), (c, d) in zip(first, second, strict=True)):
                raise ValueError(f"{substrate.name}: feature footprints overlap")

    real_station, *real = (_center(_bounds(obj)) for obj in features)
    plan_station, *plan = (_center(_bounds(obj)) for obj in symbols)
    bearings = []
    for a, b in zip(real, plan, strict=True):
        real_angle = atan2(a[1] - real_station[1], a[0] - real_station[0])
        plan_angle = atan2(b[1] - plan_station[1], b[0] - plan_station[0])
        if not isclose(real_angle, plan_angle, abs_tol=0.00001):
            raise ValueError("The footprint and plan symbol point in different directions")
        if not isclose(dist(b, plan_station), ratio * dist(a, real_station), abs_tol=0.00001):
            raise ValueError("The plan symbol is the wrong distance from the station")
        bearings.append(f"{real_angle:.2f} rad")
    if _bounds(tile)[0][1] >= _bounds(sheet)[0][0]:
        raise ValueError("The ground tile and plan sheet overlap")
    print(f"Landmark fit verified: three bearings {', '.join(bearings)}, plan scale {ratio:g}, separate footprints")


def assemble() -> None:
    """Check the plan at the orientation of the campsite, then turn it about its dot."""
    d = dimensions()
    grass = material("Short grass", (0.11, 0.23, 0.055), (14, 14, 17), 0.045)
    paper = material("Sketch paper", (0.91, 0.83, 0.67), (18, 18, 18), 0.005)
    wood = material("Bench wood and brown pencil", (0.36, 0.13, 0.045), (2, 14, 17), 0.013)
    blue = material("Blue trail sign", (0.035, 0.24, 0.48), (15, 15, 15), 0.006)
    yellow = material("Tent canvas", (0.86, 0.46, 0.07), (16, 16, 16), 0.01)
    trim = material("Dark tent flap", (0.43, 0.17, 0.045), (16, 16, 16), 0.01)
    chalk = material("Station mark", (0.91, 0.90, 0.77), (12, 12, 12), 0.008)
    tile_center, plan_center = d["ground_center"], d["plan_center"]
    tile_height, paper_height = d["ground"][2], d["plan"][2]
    tile = box("Campsite tile", (*tile_center, tile_height / 2), d["ground"], grass, 0.08)

    # Show the pale path as a continuous strip over the miniature grass tile.
    gravel = material("Sandy footpath", (0.58, 0.38, 0.17), (20, 20, 20), 0.022)
    route = [(-9.9, -4.6), (-8, -3), (-5, -1), (-1, 0), (3, 0.6), (6, 1), (9.9, 1.8)]
    vertices = [
        (*_place(tile_center, (x, y + offset)), tile_height + 0.003) for x, y in route for offset in (-0.62, 0.62)
    ]
    path_mesh = bpy.data.meshes.new("Footpath surface")
    path_mesh.from_pydata(vertices, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)])
    path_mesh.update()
    path = bpy.data.objects.new("Gravel footpath", path_mesh)
    bpy.context.collection.objects.link(path)
    path_mesh.materials.append(gravel)

    sheet = box("Paper campsite plan", (*plan_center, paper_height / 2), d["plan"], paper, 0)
    station = _place(tile_center, d["station"])
    bench_at = _place(tile_center, d["bench"])
    post_at = _place(tile_center, d["signpost"])
    target = _place(tile_center, d["target"])

    marker = box("Observer station mark", (*station, tile_height + 0.015), (0.9, 0.9, 0.03), chalk, 0.01)
    seat = box("Bench seat", (*bench_at, tile_height + 0.88), d["bench_seat"], wood, 0.04)
    for dx in (-1.35, 1.35):
        box("Bench leg", (bench_at[0] + dx, bench_at[1], tile_height + 0.39), (0.27, 1.08, 0.78), wood, 0.04)
    box("Bench back", (bench_at[0], bench_at[1] + 0.55, tile_height + 1.48), (4, 0.16, 0.66), wood, 0.05)
    pole = box("Signpost", (*post_at, tile_height + d["post"][2] / 2), d["post"], wood, 0.025)
    box("Trail sign", (post_at[0], post_at[1] - 0.12, tile_height + 2.71), (2.1, 0.17, 0.65), blue, 0.05)
    tent = _pitch(target, d["tent"], tile_height, yellow, trim)

    symbols, lines = [], []
    ratio = d["symbol_scale"]
    plan_station = _place(plan_center, [ratio * value for value in d["station"]])
    for key, width, length, ink in (
        ("station", 0.66, 0.66, trim),
        ("bench", 3.2, 1.12, wood),
        ("signpost", 1.2, 0.65, blue),
        ("target", 2.88, 2.55, yellow),
    ):
        location = _place(plan_center, [ratio * value for value in d[key]])
        symbols.append(
            box(key.title() + " pencil mark", (*location, paper_height + 0.003), (width, length, 0.002), ink, 0)
        )
        if key == "station":
            continue
        dx, dy = location[0] - plan_station[0], location[1] - plan_station[1]
        line = box(
            "Ruled pencil line",
            (plan_station[0] + dx * 0.4, plan_station[1] + dy * 0.4, paper_height + 0.0007),
            (0.8 * dist(location, plan_station), 0.09, 0.001),
            trim,
            0,
        )
        line.rotation_euler.z = atan2(dy, dx)
        lines.append(line)

    picnic_table(0, 10, cool=True)
    bpy.context.view_layer.update()
    _check_fit(tile, sheet, (marker, seat, pole, tent), symbols, ratio)

    pivot = Matrix.Translation((*plan_station, 0))
    turn = pivot @ Matrix.Rotation(radians(d["plan_turn"]), 4, "Z") @ pivot.inverted()
    for part in (sheet, *symbols, *lines):
        part.matrix_world = turn @ part.matrix_world
    bpy.context.view_layer.update()
    gap = _bounds(sheet)[0][0] - _bounds(tile)[0][1]
    if gap <= 0:
        raise ValueError("The turned plan overlaps the ground tile")
    print(f"Turned plan verified: {d['plan_turn']:g} degrees about the dot, {gap:.2f} cm clear of the tile")
