"""Build the mug and paper strip used for the timed capillary-rise card.

Purpose: Check the same strip length and starting waterline used by the child and show the strip crossing the rim.
Scope: Make a clear-sided mug, coloured water, paper strip, ruler and tray from centimetre dimensions. The static
    scene illustrates the measurement and leaves paper properties and capillary flow to the physical experiment.
Usage: Run make model water-climb or make render water-climb from the repository root.
Outputs: Add the parts and lights to the shared studio and report the measured starting immersion and rise.
Failure: Raise ValueError if the strip misses the water, intersects the mug or is too short to fold and tape.
Used by: The shared Blender studio for model checks and the illustrated opening view.
"""

from itertools import pairwise
from math import cos, dist, hypot, isclose, pi, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _mug_surface(name, profile, finish, x, close_top=False):
    """Join circular sections and seal across the bottom and any liquid surface."""
    segments = 72
    vertices = [
        (x + radius * cos(i * tau / segments), radius * sin(i * tau / segments), height)
        for radius, height in profile
        for i in range(segments)
    ]
    faces = [tuple(reversed(range(segments)))]
    for start in range(0, len(vertices) - segments, segments):
        for i in range(segments):
            a, b = start + i, start + (i + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    if close_top:
        faces.append(tuple(range(len(vertices) - segments, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _paper_strip(x, d, waterline, dry, wet):
    """Measure the dipped end and over-rim fold using the working strip mesh."""
    radius, height, wall = d["mug_radius"], d["mug_height"], d["wall"]
    length, width, dip = d["strip_length"], d["strip_width"], d["dip"]
    reading = d["example_marks"][1]
    near_y, outside_y = radius - wall - 0.45, radius + 0.04
    crown = height + 0.10
    start = (near_y, waterline - dip)
    # The inboard leg sits clear of the wall and the crease crosses over the lip.
    path = [
        start,
        (near_y, waterline + reading),
        (near_y, height - 0.20),
        (near_y + 0.14, crown),
        (outside_y, crown),
        (outside_y, height - 0.12),
    ]
    tail = length - sum(dist(a, b) for a, b in pairwise(path))
    path.append((outside_y, path[-1][1] - tail))
    vertices = [(x + sign * width / 2, y, z) for y, z in path for sign in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(path) - 1)]
    mesh = bpy.data.meshes.new("Folded kitchen roll")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(dry)
    mesh.materials.append(wet)
    mesh.polygons[0].material_index = 1
    paper = bpy.data.objects.new("Folded kitchen roll", mesh)
    bpy.context.collection.objects.link(paper)
    paper.modifiers.new("Paper thickness", "SOLIDIFY").thickness = 0.025

    inboard = max(hypot(v.co.x - x, v.co.y) for v in mesh.vertices[:6])
    measured_dip = waterline - mesh.vertices[0].co.z
    measured_length = sum(dist(a.co, b.co) for a, b in pairwise(list(mesh.vertices)[::2]))
    rim_rise = height - waterline
    if inboard >= radius - wall or tail < 2 or not isclose(measured_length, length, abs_tol=0.01):
        raise ValueError("The paper must clear the inner wall and have a dry tail long enough to tape")
    if (
        not isclose(measured_dip, dip, abs_tol=0.01)
        or not 0 < min(d["example_marks"]) <= max(d["example_marks"]) < rim_rise
    ):
        raise ValueError("Start below the water line and keep the sample marks below the bend")
    print(
        f"Paper {width:g} × {measured_length:.2f} cm; immersion {measured_dip:.2f} cm; rise to rim {rim_rise:.2f} cm."
    )
    print(f"Paper clearance at inner wall {radius - wall - inboard:.2f} cm; tail {tail:.2f} cm.")
    return path


def assemble() -> None:
    """Put the folded strip and a clear side on the tray with a scale beside them."""
    d = dimensions()
    height, radius, wall = d["mug_height"], d["mug_radius"], d["wall"]
    tray_x, tray_y = d["tray"]
    mug_x = -2.0
    waterline = wall + d["water_depth"]
    cup = material("Clear molded plastic", (0.25, 0.66, 0.69), (1, 1, 1), 0)
    clear_wall(cup)
    water = material("Plum-coloured water", (0.30, 0.018, 0.23), (1, 1, 1), 0)
    liquid(water, tint=(0.74, 0.30, 0.59))
    wet = material("Wetted paper", (0.58, 0.065, 0.34), (9, 9, 9), 0.016)
    dry = material("Dry paper", (0.96, 0.92, 0.80), (9, 9, 9), 0.016)
    tape = material("Paper tape", (0.97, 0.70, 0.16), (4, 4, 4), 0.004)
    ruler = material("Beech ruler", (0.69, 0.44, 0.24), (5, 3, 8), 0.006)
    ink = material("Ruler graduations", (0.10, 0.049, 0.022), (1, 1, 1), 0)
    _mug_surface(
        "Clear plastic mug",
        [
            (radius - 0.35, 0),
            (radius, 0.6),
            (radius, height - 0.24),
            (radius + 0.03, height - 0.10),
            (radius, height),
            (radius - wall + 0.05, height),
            (radius - wall, height - 0.07),
            (radius - wall, wall),
            (0.02, wall),
        ],
        cup,
        mug_x,
        close_top=True,
    )
    _mug_surface(
        "Coloured water",
        [(radius - wall - 0.02, wall + 0.01), (radius - wall - 0.02, waterline)],
        water,
        mug_x,
        close_top=True,
    )
    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.2, minor_radius=0.44, location=(mug_x + 4.85, 0, 5.35), rotation=(pi / 2, 0, 0)
    )
    handle = bpy.context.object
    handle.name = "Mug handle"
    handle.data.materials.append(cup)
    for face in handle.data.polygons:
        face.use_smooth = True

    path = _paper_strip(mug_x, d, waterline, dry, wet)
    tape_z = path[-1][1] + 0.6
    # Fit the tape around the arc so both ends touch the outer mug wall.
    for index in range(-9, 10):
        dx = index * 0.16
        y = max(path[-1][0] + 0.018 - max(abs(dx) - 0.95, 0) * 0.47, (radius**2 - dx**2) ** 0.5)
        box("Tape", (mug_x + dx, y, tape_z), (0.163, 0.035, 0.77), tape, 0.005)

    ruler_length = d["ruler_length"]
    ruler_y = -6.4
    tray = material("Dusty blue molded plastic", (0.20, 0.38, 0.49), (1, 1, 1), 0, 0.18)
    tray_clear_x, tray_clear_y = tray_x - 0.64, tray_y - 0.64
    basin = molded_basin(tray_clear_x, tray_clear_y, 0.46, 0.16, 0.48, 1.25, tray)
    basin.location.z = -0.46
    scale = box("Ruler", (0, ruler_y, 0.14), (ruler_length, 2.15, 0.28), ruler, 0.07)
    for i in range(29):
        mark = 0.79 if i % 2 == 0 else 0.42
        box("Ruler tick", ((i - 14) / 2, ruler_y + 0.93 - mark / 2, 0.284), (0.046, mark, 0.008), ink, 0)
    bpy.context.view_layer.update()
    if scale.dimensions.x >= tray_clear_x or abs(ruler_y) + 1.075 >= tray_clear_y / 2:
        raise ValueError("The full ruler must lie inside the tray")
    if mug_x + 4.85 - 2.2 - 0.44 >= mug_x + radius or abs(mug_x) + radius >= tray_clear_x / 2:
        raise ValueError("The handle must attach to the mug and the mug must sit completely inside the tray")
    print(f"Water depth {d['water_depth']:g} cm; {scale.dimensions.x:g} cm ruler fits on the tray.")
    table = material("Warm maple table", (0.68, 0.42, 0.23), (3, 8, 4), 0.005)
    box("Table", (0, 0, -0.96), (220, 220, 1), table, 0)
    light((-20, -25, 37), (0, 0, 4), 9_600, 25)
    light((17, 18, 30), (0, 0, 4), 7_000, 20)
