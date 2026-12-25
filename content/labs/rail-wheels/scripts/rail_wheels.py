"""Build a pair of paper cups and the folded card rails under them.

Purpose: Give the lab a measured model of the cup roller, fixed rail gauge, starting line and soft stop.
Scope: Read centimetres from out/geometry.json. The two hollow cups meet at their wide rims. Their tapered
    surfaces represent the rolling geometry without modelling paper deformation, sliding or rolling dynamics.
Usage: Run make model rail-wheels or make render rail-wheels from the repository root.
Outputs: Add the cups, folded rails and leg, board, guide lines and towel to the shared studio scene and report fit.
Failure: Raise ValueError if the cups cannot engage both rails within their tapered sides, the folded strips do not
    match the rail height and the rise, or the bounds of the run fail.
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
    edges = [abs(rail.location.y) for rail in rails]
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
    drop = d["rim_radius"] - _radius_at(d, d["rail_gauge"] / 2 + d["challenge_offset"])
    if d["rail_height"] - drop < 0.5:
        raise ValueError("The wide rims must clear the board")
    print(f"Wide rims pass at least {d['rail_height'] - drop:.2f} cm above the board")
    print(f"Joined rims checked. Parallel rails {gauge:g} cm apart over {d['rail_length']:g} cm")


def _radius_at(d: dict, section: float) -> float:
    """Find the radius of the joined cups at a distance from the seam."""
    return d["rim_radius"] + (d["base_radius"] - d["rim_radius"]) * abs(section) / d["cup_height"]


def _radius_at_centre(d: dict) -> float:
    """Find the rolling radius of the cup section over either rail when centred."""
    return _radius_at(d, d["rail_gauge"] / 2)


def _lines(d, ink):
    """Draw the guide lines, the lines for the feet and the start line on the board."""
    length, width = d["board_length"], d["board_width"]
    for y in (*d["start_offsets"], -d["foot_line"], d["foot_line"]):
        box("Guide line", (0, y, 0.004), (length, 0.13 if y == 0 else 0.06, 0.008), ink, 0)
    box("Start line", (d["start_x"], 0, 0.004), (0.06, 2 * d["foot_line"], 0.008), ink, 0)
    if d["foot_line"] >= width / 2:
        raise ValueError("The feet must stay on the board")
    print(f"Start line {length / 2 + d['start_x']:g} cm from the end of the board")


def _profile(name, middle, along, length, up, d, finish):
    """Fold one strip into a double upright between two feet.

    Return the upright.
    """
    panel = d["rail_strip"] / 4
    if not isclose(panel, d["rail_height"], abs_tol=0.0001) or not isclose(panel, d["rise"], abs_tol=0.0001):
        raise ValueError("Folding the strip into quarters must give the rail height and the rise")
    x, y, z = middle
    thick = d["rail_width"]
    size = (length, thick, panel) if along == "x" else (thick, length, panel)
    upright = box(name, (x, y, z + up * panel / 2), size, finish, 0)
    for side in (-1, 1):
        shift = side * (panel + thick) / 2
        place = (x, y + shift, z + up * 0.025) if along == "x" else (x + shift, y, z + up * 0.025)
        box(f"{name} foot", place, (length, panel, 0.05) if along == "x" else (panel, length, 0.05), finish, 0)
    return upright


def assemble() -> None:
    """Place the assembled setup on a shallow ramp and light the contact shadows."""
    d = dimensions()
    blue = material("Blue paper cup", (0.03, 0.30, 0.55), (12, 12, 12), 0.01)
    jade = material("Jade paper cup", (0.035, 0.58, 0.44), (12, 12, 12), 0.01)
    plastic = material("Purple printed card", (0.42, 0.30, 0.78), (9, 9, 24), 0.004)
    ink = material("Pencil line", (0.03, 0.05, 0.08), (12, 12, 12), 0.0)
    cardboard = material("Corrugated cardboard", (0.62, 0.42, 0.23), (4, 20, 28), 0.014)
    tape = material("Yellow masking tape", (0.96, 0.61, 0.025), (18, 18, 18), 0.004)
    fabric = material("Warm orange cotton", (0.67, 0.14, 0.04), (19, 18, 32), 0.055)
    background = material("Pale blue stone", (0.68, 0.77, 0.81), (7, 9, 8), 0.012)
    before = set(bpy.context.scene.objects)
    board = d["board_length"]
    box("Ramp board", (0, 0, -d["board_depth"] / 2), (board, d["board_width"], d["board_depth"]), cardboard, 0.08)
    rails = [
        _profile("Folded rail", (0, side * d["rail_gauge"] / 2, 0), "x", d["rail_length"], 1, d, plastic)
        for side in (-1, 1)
    ]
    if not isclose(d["foot_line"], (d["rail_gauge"] + d["rail_strip"] / 2) / 2, abs_tol=0.0001):
        raise ValueError("The outer edges of the feet must meet their lines")
    leg_x = d["leg_inset"] - board / 2
    _profile("Folded leg", (leg_x, 0, -d["board_depth"]), "y", d["leg_length"], -1, d, plastic)
    _lines(d, ink)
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
    angle = asin(d["rise"] / (board - d["leg_inset"]))
    transform = Matrix.Translation(Vector((0, 0, (board / 2) * sin(angle) + d["board_depth"] * cos(angle))))
    transform = transform @ Matrix.Rotation(angle, 4, "Y")
    bpy.context.view_layer.update()
    for obj in set(bpy.context.scene.objects) - before:
        obj.matrix_world = transform @ obj.matrix_world
    box("Table", (0, 0, -0.75), (160, 140, 1.5), background, 0.15)
    for pos, power, size in [((-21, -19, 35), 10000, 25), ((11, 24, 30), 6500, 23)]:
        light(pos, (0, 0, 4), power, size)
