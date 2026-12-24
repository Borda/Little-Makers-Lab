"""Build a pair of paper cups and the narrow rails under them.

Purpose: Give the lab a measured model of the cup roller, fixed rail gauge, starting line and soft stop.
Scope: Read centimetres from out/geometry.json. The two hollow cups meet at their wide rims. Their tapered
    surfaces represent the rolling geometry without modelling paper deformation, sliding or rolling dynamics.
Usage: Run make model rail-wheels or make render rail-wheels from the repository root.
Outputs: Add the cups, rails, ramp, start mark, book and towel to the shared studio scene and report fit.
Failure: Raise ValueError if the cups cannot engage both rails within their tapered sides or the bounds of the run fail.
Used by: tools/studio.py during local model generation and illustrated publication builds.
"""

from math import asin, cos, isclose, sin, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _cup(name, origin, side, height, radii, wall, finish):
    """Build a hollow frustum with a closed base and an open, joined rim."""
    rim, base = radii
    profile = [(0, rim), (height, base), (height, 0), (height - wall, 0), (height - wall, base - wall), (0, rim - wall)]
    return _ring_mesh(name, origin, side, profile, finish)


def _ring_mesh(name, origin, side, profile, finish):
    """Sweep a cup wall or a tape cross-section around the same rolling axis."""
    count = 96
    vertices = [
        (r * sin(tau * i / count), side * offset, r * cos(tau * i / count))
        for offset, r in profile
        for i in range(count)
    ]
    faces = [
        (
            ring * count + i,
            ring * count + (i + 1) % count,
            ((ring + 1) % len(profile)) * count + (i + 1) % count,
            ((ring + 1) % len(profile)) * count + i,
        )
        for ring in range(len(profile))
        for i in range(count)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(cup)
    cup.location = origin
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = face.index // count in (0, 4)
    return cup


def _check_fit(d, cups, rails, origin):
    """Measure the shell profile and the rolling radii available at each release."""
    bpy.context.view_layer.update()
    edges = [abs(rail.location.y) + rail.dimensions.y / 2 for rail in rails]
    gauge = sum(edges)
    if not isclose(gauge, d["rail_gauge"], abs_tol=0.0001):
        raise ValueError(f"Rail gauge measured {gauge:g} cm")
    profiles = []
    for cup in cups:
        points = [cup.matrix_world @ vertex.co - Vector(origin) for vertex in cup.data.vertices]
        length = max(abs(p.y) for p in points)
        rim = max(p.xz.length for p in points if abs(p.y) < 0.0001)
        base = max(p.xz.length for p in points if isclose(abs(p.y), length, abs_tol=0.0001))
        if not isclose(length, d["cup_height"], abs_tol=0.0001) or not isclose(rim, d["rim_radius"], abs_tol=0.0001):
            raise ValueError("Cup length or rim radius differs from the measured design")
        profiles.append((rim, base, length))
    for offset in (*d["start_offsets"], d["challenge_offset"]):
        sections = [abs(-edges[0] - offset), abs(edges[1] - offset)]
        radii = []
        for section, (rim, base, length) in zip(sections, profiles):
            if not d["rail_width"] < section < length:
                raise ValueError("The rail must contact the taper between the seam and base")
            radii.append(rim + (base - rim) * section / length)
        if offset == 0 and not isclose(*radii, abs_tol=0.0001) or offset and (radii[1] - radii[0]) * offset <= 0:
            raise ValueError("The radii must be equal at centre and larger on the offset side")
        print(f"Offset {offset:g} cm: local radii {radii[0]:.3f}, {radii[1]:.3f} cm")
    if not isclose(origin[2] - _radius_at_centre(d), d["rail_height"], abs_tol=0.0001):
        raise ValueError("Centred taper must meet both rail edges at their top")
    if not -d["rail_length"] / 2 < d["start_x"] < d["towel_x"] - d["towel_length"] / 2 < d["rail_length"] / 2:
        raise ValueError("The release and soft stop must bound a run on both rails")
    print(f"Joined rims checked. Parallel rails {gauge:g} cm apart over {d['rail_length']:g} cm")


def _radius_at_centre(d: dict) -> float:
    """Find the rolling radius of the cup section over either rail when centred."""
    return d["rim_radius"] + (d["base_radius"] - d["rim_radius"]) * d["rail_gauge"] / (2 * d["cup_height"])


def _strip(d, paper, ink, tape):
    """Lay the folded paper strip with its guide lines between the rails and tape down both ends."""
    length, width = d["strip_length"], d["strip_width"]
    if width >= d["rail_gauge"] - 2 * d["rail_width"] - 1 or width / 2 <= d["challenge_offset"]:
        raise ValueError("The strip must fit between the taped rails and hold the challenge start")
    box("Folded strip", (0, 0, 0.02), (length, width, 0.04), paper, 0.01)
    for y in d["start_offsets"]:
        box("Guide line", (0, y, 0.041), (length, 0.06 if y else 0.13, 0.006), ink, 0)
    box("Start line", (d["start_x"], 0, 0.041), (0.06, width, 0.006), ink, 0)
    for end in (-1, 1):
        box("Strip tape", (end * (length / 2 - 0.25), 0, 0.045), (1.2, 10.8, 0.02), tape, 0.005)
    print(f"Strip {width:g} x {length:g} cm. Start line {d['rail_length'] / 2 + d['start_x']:g} cm from the rail end")


def assemble() -> None:
    """Place the assembled setup on a shallow ramp and light the contact shadows."""
    d = dimensions()
    blue = material("Blue paper cup", (0.03, 0.30, 0.55), (12, 12, 12), 0.01)
    jade = material("Jade paper cup", (0.035, 0.58, 0.44), (12, 12, 12), 0.01)
    plastic = material("Purple plastic rulers", (0.42, 0.30, 0.78), (12, 12, 12), 0.004)
    ink = material("Pencil line", (0.03, 0.05, 0.08), (12, 12, 12), 0.0)
    paper = material("White paper strip", (0.90, 0.91, 0.90), (12, 12, 12), 0.004)
    cardboard = material("Board", (0.48, 0.30, 0.16), (4, 20, 28), 0.018)
    tape = material("Yellow masking tape", (0.96, 0.61, 0.025), (18, 18, 18), 0.004)
    fabric = material("Warm orange cotton", (0.67, 0.14, 0.04), (19, 18, 32), 0.055)
    background = material("Pale blue stone", (0.68, 0.77, 0.81), (7, 9, 8), 0.012)
    before = set(bpy.context.scene.objects)
    board = d["board_length"]
    box("Ramp board", (0, 0, -d["board_depth"] / 2), (board, d["board_width"], d["board_depth"]), cardboard, 0.08)
    rails = [
        box(
            "Straightedge rail",
            (0, side * (d["rail_gauge"] - d["rail_width"]) / 2, d["rail_height"] / 2),
            (d["rail_length"], d["rail_width"], d["rail_height"]),
            plastic,
            0,
        )
        for side in (-1, 1)
    ]
    for rail in rails:
        for i in range(29):
            length = 0.5 if i % 5 == 4 else 0.24
            box(
                "Graduation",
                (i - 14, rail.location.y - d["rail_width"] / 2 - 0.002, d["rail_height"] - length / 2),
                (0.03, 0.003, length),
                ink,
                0,
            )
        # Tape each foot inside and outside so the rail cannot lean either way.
        for x in d["tape_feet"]:
            for face in (-1, 1):
                foot = rail.location.y + face * (d["rail_width"] + d["tape_foot"]) / 2
                box("Tape foot", (x, foot, 0.022), (1.8, d["tape_foot"], 0.042), tape, 0.018)
                upstand = rail.location.y + face * (d["rail_width"] / 2 + 0.02)
                box("Tape upstand", (x, upstand, 0.45), (1.8, 0.04, 0.9), tape, 0.012)
    _strip(d, paper, ink, tape)
    origin = (d["start_x"], 0, _radius_at_centre(d) + d["rail_height"])
    radii = (d["rim_radius"], d["base_radius"])
    cups = [
        _cup("Paper cup", origin, side, d["cup_height"], radii, d["cup_wall"], finish)
        for side, finish in ((-1, blue), (1, jade))
    ]
    _check_fit(d, cups, rails, origin)
    rim = radii[0]
    _ring_mesh(
        "Bright seam tape",
        origin,
        1,
        [(-0.4, rim - 0.05), (0, rim + 0.015), (0.4, rim - 0.05), (0.4, rim - 0.07), (0, rim), (-0.4, rim - 0.07)],
        tape,
    )
    for layer in range(3):
        box(
            "Folded tea towel",
            (d["towel_x"], 0, d["rail_height"] + layer * 0.38 + 0.21),
            (d["towel_length"] - layer * 0.24, 17.5, 0.45),
            fabric,
            0.20,
        )
    # Tilt the entire assembly together to preserve the measured contact and gauge.
    angle = asin(d["rise"] / board)
    transform = Matrix.Translation(Vector((0, 0, (board / 2) * sin(angle) + d["board_depth"] * cos(angle))))
    transform = transform @ Matrix.Rotation(angle, 4, "Y")
    bpy.context.view_layer.update()
    for obj in set(bpy.context.scene.objects) - before:
        obj.matrix_world = transform @ obj.matrix_world
    box("Thin book", (-board / 2 + 2.0, 0, (d["rise"] - 0.22) / 2), (6.2, 22, d["rise"] - 0.22), blue, 0.075)
    box("Table", (0, 0, -0.75), (160, 140, 1.5), background, 0.15)
    for pos, power, size in [((-21, -19, 35), 10000, 25), ((11, 24, 30), 6500, 23)]:
        light(pos, (0, 0, 4), power, size)
