"""Build the box and spool and measure the cord paths for a fixed rise.

Purpose: Give the illustrator the reference assembly and confirm the two lengths a child will compare.
Scope: Read centimetres from the studio geometry. Check the fit of the drilled cardboard, the pencil and the
    empty spool. Compare taut vertical cord paths with an ideal centred spool. The static scene leaves the
    slack beyond each grip out of view, and does not model grip, friction or the strength of the card.
Usage: Run make model movable-pulley or make lab movable-pulley from the repository root.
Outputs: Add the box, spool, axle, lifting cord, worktop and lights to the scene used for the lab and chapter.
Failure: Raise ValueError when the spool cannot fit or the lift would consume the available cord.
Used by: tools/studio.py during preparation of the block and tackle lab.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _axle_wall(x, d, z, kraft):
    """Shape a rectangle with a through-hole around the pencil."""
    height = d["box_height"]
    half_width = d["box_size"] / 2
    radius = d["hole_diameter"] / 2
    count = 64
    corners = []
    for side in (-1, 1):
        for rim in (False, True):
            for i in range(count):
                y_dir, z_dir = cos(2 * pi * i / count), sin(2 * pi * i / count)
                z_edge = height - z if z_dir > 0 else z - d["board"]
                edge = min(half_width / max(abs(y_dir), 1e-8), z_edge / max(abs(z_dir), 1e-8))
                r = edge if rim else radius
                corners.append((x + side * d["board"] / 2, r * y_dir, z + r * z_dir))
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, count + j, count + i),
                (2 * count + j, 2 * count + i, 3 * count + i, 3 * count + j),
                (j, i, 2 * count + i, 2 * count + j),
                (count + i, count + j, 3 * count + j, 3 * count + i),
            ]
        )
    mesh = bpy.data.meshes.new("Side wall")
    mesh.from_pydata(corners, [], faces)
    wall = bpy.data.objects.new("Drilled cardboard", mesh)
    bpy.context.collection.objects.link(wall)
    wall.data.materials.append(kraft)


def _spool(d, z, finish):
    """Revolve the curved cord seat, rims and continuous axle bore."""
    half = d["spool_width"] / 2
    flange, bore, hub, rim = d["flange"], d["spool_bore"], d["spool_hub"], d["spool_radius"]
    profile = [
        (-half, bore),
        (-half, rim),
        (-half + flange, rim),
        (-half + flange, hub),
        (half - flange, hub),
        (half - flange, rim),
        (half, rim),
        (half, bore),
    ]
    n = 64
    vertices = [
        (x, radius * cos(2 * pi * i / n), z + radius * sin(2 * pi * i / n)) for x, radius in profile for i in range(n)
    ]
    faces = []
    for ring in range(len(profile)):
        start = ring * n
        next_start = (ring + 1) % len(profile) * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((start + i, start + j, next_start + j, next_start + i))
    mesh = bpy.data.meshes.new("Hollow spool")
    mesh.from_pydata(vertices, [], faces)
    spool = bpy.data.objects.new("Wooden spool", mesh)
    bpy.context.collection.objects.link(spool)
    spool.data.materials.append(finish)
    bevel = spool.modifiers.new("Soft rim", "BEVEL")
    bevel.width = 0.045
    bevel.segments = 4


def _check_routes(d, axle_z):
    """Check that the rise leaves room for both paths and their stationary grip."""
    cord_radius = d["string_diameter"] / 2
    axle_radius = d["axle_diameter"] / 2
    wheel_clearance = (d["box_size"] - d["spool_width"]) / 2 - d["board"]
    hole_clearance = d["hole_diameter"] / 2 - axle_radius
    bore_clearance = d["spool_bore"] - axle_radius
    if min(wheel_clearance, hole_clearance, bore_clearance) <= 0 or d["axle_length"] <= d["box_size"]:
        raise ValueError("The axle must span both walls and the spool must spin freely")
    radius = d["spool_hub"] + cord_radius
    if (
        d["spool_radius"] + cord_radius >= min(axle_z - d["board"], d["box_size"] / 2 - d["board"])
        or radius + cord_radius >= d["spool_radius"]
        or d["axle_inset"] <= d["hole_diameter"] / 2
        or d["spool_width"] - 2 * d["flange"] <= 2 * cord_radius
    ):
        raise ValueError("The cord needs space inside the box and between the spool flanges")

    grip = d["grip_height"]
    rise = d["rise"]
    arc = [(0, radius * cos(pi * i / 64), -radius * sin(pi * i / 64)) for i in range(65)]
    wrap = sum(dist(a, b) for a, b in pairwise(arc))
    start_direct = grip - axle_z - radius
    start_pulley = 2 * (grip - axle_z) + wrap
    if max(start_pulley, start_direct) >= d["string"] - 4:
        raise ValueError("Allow 2 cm of slack beyond each grip")
    for up in (0, rise / 2, rise):
        z = axle_z + up
        fixed_leg = grip - z
        if fixed_leg < 2:
            raise ValueError("The stationary grip must clear the spool through the stroke")
        direct_grip = z + radius + start_direct
        moving_grip = z + start_pulley - fixed_leg - wrap
        if not (isclose(direct_grip - grip, up, abs_tol=1e-8) and isclose(moving_grip - grip, 2 * up, abs_tol=1e-8)):
            raise ValueError("Unexpected grip travel")
        print(
            f"Box rise {up:g} cm, tied pull {direct_grip - grip:.2f} cm, pulley pull {abs(moving_grip - grip):.2f} cm"
        )
    print(
        f"Radial clearances: card {hole_clearance:.3f} cm, bore {bore_clearance:.2f} cm, "
        f"axial spool clearance {wheel_clearance:.2f} cm per side"
    )
    return [(0, radius, grip), *((x, y, z + axle_z) for x, y, z in arc), (0, -radius, grip)]


def assemble() -> None:
    """Show the moving pulley at its starting point."""
    d = dimensions()
    size, height, board = d["box_size"], d["box_height"], d["board"]
    axle_z = height - d["axle_inset"]
    route = _check_routes(d, axle_z)
    kraft = material("Warm cardboard", (0.66, 0.41, 0.20), (8, 18, 30), 0.017)
    wood = material("Pale beech", (0.87, 0.71, 0.40), (1, 18, 18), 0.018)
    lacquer = material("Jade lacquer", (0.015, 0.34, 0.28), (14, 14, 14), 0.003, 0.33)
    cord = material("Coral cotton", (0.75, 0.055, 0.028), (30, 30, 24), 0.007)
    box("Box bottom", (0, 0, board / 2), (size, size, board), kraft, 0.035)
    for side in (-1, 1):
        offset = side * (size - board) / 2
        box("Card wall", (0, offset, (height + board) / 2), (size - 2 * board, board, height - board), kraft, 0.035)
        _axle_wall(offset, d, axle_z, kraft)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=d["axle_diameter"] / 2,
        depth=d["axle_length"],
        location=(0, 0, axle_z),
        rotation=(0, pi / 2, 0),
    )
    bpy.context.object.name = "Blunt pencil"
    bpy.context.object.data.materials.append(lacquer)
    _spool(d, axle_z, wood)

    curve = bpy.data.curves.new("Loaded path of the cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["string_diameter"] / 2
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(route) - 1)
    for point, position in zip(spline.points, route):
        point.co = (*position, 1)
    string = bpy.data.objects.new("Two supporting strands", curve)
    bpy.context.collection.objects.link(string)
    string.data.materials.append(cord)

    surface = material("Blue tabletop", (0.28, 0.52, 0.69), (8, 8, 8), 0.007)
    box("Table", (0, 0, -1), (240, 240, 2), surface, 0.2)
    light((-20, -14, 31), (0, 0, 5), 9600, 18)
    light((19, -3, 26), (0, 0, 5), 4500, 24)
