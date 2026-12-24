"""Build the mug and numbered paper strip used for the timed capillary-rise card.

Purpose: Check the same strip length and starting waterline used by the child and show the strip crossing the rim.
Scope: Make a clear-sided mug, coloured water, lined paper strip, clothes peg and tray from centimetre dimensions.
    The scene shows the start, so the colour stays at the water and gives nothing away. Capillary flow needs a trial.
Usage: Run make model water-climb or make render water-climb from the repository root.
Outputs: Add the parts and lights to the shared studio and report the measured starting immersion and rise.
Failure: Raise ValueError if the strip misses the water, intersects the mug or is too short to fold and peg.
Used by: The shared Blender studio for model checks and the illustrated opening view.
"""

from itertools import pairwise
from math import cos, dist, hypot, isclose, pi, radians, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Matrix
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


def _pencil_marks(x, near_y, waterline, d, ink):
    """Write the centimetre lines and their numbers on the side of the paper that faces the child."""
    face = near_y - 0.03
    last = d["lines"] - 1
    for number in range(d["lines"]):
        z = waterline + number
        box("Pencil line", (x + 0.24, face, z), (1.48, 0.01, 0.05), ink, 0)
        bpy.ops.object.text_add(location=(x - 0.76, face, z), rotation=(pi / 2, 0, 0))
        digit = bpy.context.object
        digit.name = f"Number {number}"
        digit.data.body = str(number)
        digit.data.align_x = "CENTER"
        digit.data.align_y = "CENTER"
        digit.data.size = 0.72
        digit.data.extrude = 0.004
        digit.data.materials.append(ink)
    clearance = d["mug_height"] - d["peg_bite"] - (waterline + last)
    if clearance < 0.05:
        raise ValueError("The top numbered line must stay visible below the peg")
    print(f"Lines 0 to {last} every 1 cm; the top line sits {clearance:.2f} cm below the peg.")


def _paper_strip(x, d, waterline, dry, wet):
    """Measure the dipped end and over-rim fold using the working strip mesh."""
    radius, height, wall = d["mug_radius"], d["mug_height"], d["wall"]
    length, width, dip = d["strip_length"], d["strip_width"], d["dip"]
    near_y, outside_y = radius - wall - 0.45, radius + 0.04
    crown = height + 0.04
    # The inboard leg sits clear of the wall and the crease crosses over the lip under the peg.
    path = [
        (near_y, waterline - dip),
        (near_y, waterline),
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
    if inboard >= radius - wall or tail < d["peg_bite"] + 1 or not isclose(measured_length, length, abs_tol=0.01):
        raise ValueError("The paper must clear the inner wall and leave a dry tail long enough for the peg")
    if not isclose(measured_dip, dip, abs_tol=0.01) or not dip < d["water_depth"]:
        raise ValueError("Dip the paper up to line 0 without touching the bottom")
    print(
        f"Paper {width:g} × {measured_length:.2f} cm; immersion {measured_dip:.2f} cm; rise to rim {rim_rise:.2f} cm."
    )
    print(f"Paper clearance at inner wall {radius - wall - inboard:.2f} cm; tail {tail:.2f} cm.")
    return near_y


def _peg(x, y, height, bite, wood, steel):
    """Clip a spring clothes peg over the folded paper, legs pointing up."""
    frame = Matrix.Translation((x, y, height)) @ Matrix.Rotation(pi / 2, 4, "Z")
    for side in (-1, 1):
        lean = Matrix.Rotation(radians(6 * side), 4, "Y")
        leg = box("Clothes peg leg", (0, 0, 0), (0.55, 1.0, 6.2), wood, 0.12)
        leg.matrix_world = frame @ Matrix.Translation((side * 0.46, 0, -bite)) @ lean @ Matrix.Translation((0, 0, 3.1))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.42, depth=1.25, vertices=48)
    spring = bpy.context.object
    spring.name = "Clothes peg steel spring"
    spring.data.materials.append(steel)
    spring.matrix_world = frame @ Matrix.Translation((0, 0, 1.5)) @ Matrix.Rotation(pi / 2, 4, "X")


def assemble() -> None:
    """Put the folded strip and a clear side on the tray with a scale beside them."""
    d = dimensions()
    height, radius, wall = d["mug_height"], d["mug_radius"], d["wall"]
    tray_x, tray_y = d["tray"]
    mug_x = -2.0
    waterline = wall + d["water_depth"]
    cup = material("Clear molded plastic", (0.25, 0.66, 0.69), (1, 1, 1), 0)
    # A nearly straight light path through the thin wall keeps the numbers behind it readable.
    liquid(cup, tint=(0.90, 0.97, 1.0), ripple=0, index=1.07, transmission=1)
    lip = material("Clear molded rim", (0.55, 0.80, 0.86), (1, 1, 1), 0)
    clear_wall(lip)
    water = material("Purple coloured water", (0.16, 0.05, 0.42), (1, 1, 1), 0)
    liquid(water, tint=(0.56, 0.38, 0.88))
    wet = material("Wetted paper", (0.34, 0.16, 0.66), (9, 9, 9), 0.016)
    dry = material("Dry paper", (0.97, 0.95, 0.90), (9, 9, 9), 0.016)
    ink = material("Pencil graphite", (0.06, 0.07, 0.09), (1, 1, 1), 0)
    wood = material("Beech wood", (0.80, 0.55, 0.30), (2, 2, 14), 0.01)
    steel = material("Steel spring", (0.62, 0.66, 0.70), (1, 1, 1), 0, 0.3)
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
    for ring_radius, ring_height in ((radius - wall / 2, height - wall / 2), (radius - wall, 0.3)):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=ring_radius, minor_radius=wall / 2, major_segments=96, location=(mug_x, 0, ring_height)
        )
        bpy.context.object.name = "Mug edge"
        bpy.context.object.data.materials.append(lip)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.9, minor_radius=0.36, location=(mug_x + 6.57, 0, 5.35), rotation=(pi / 2, 0, 0)
    )
    handle = bpy.context.object
    handle.name = "Mug handle"
    handle.scale.y = 1.3
    handle.data.materials.append(lip)
    for face in handle.data.polygons:
        face.use_smooth = True

    near_y = _paper_strip(mug_x, d, waterline, dry, wet)
    _pencil_marks(mug_x, near_y, waterline, d, ink)
    _peg(mug_x, radius - wall / 2, height, d["peg_bite"], wood, steel)

    tray = material("Dusty blue molded plastic", (0.20, 0.38, 0.49), (1, 1, 1), 0, 0.18)
    tray_clear_x, tray_clear_y = tray_x - 0.64, tray_y - 0.64
    basin = molded_basin(tray_clear_x, tray_clear_y, 0.46, 0.16, 0.48, 1.25, tray)
    basin.location.z = -0.46
    bpy.context.view_layer.update()
    if 6.57 - 1.9 - 0.36 >= radius or 6.57 - 1.9 - 0.36 < radius - wall or abs(mug_x) + radius >= tray_clear_x / 2:
        raise ValueError("The handle must attach to the mug and the mug must sit completely inside the tray")
    print(f"Water depth {d['water_depth']:g} cm; the mug stands inside the {tray_x:g} × {tray_y:g} cm tray.")
    table = material("Deep teal worktop", (0.05, 0.24, 0.27), (10, 10, 10), 0.008, 0.76)
    box("Table", (0, 0, -0.96), (220, 220, 1), table, 0)
    light((-20, -25, 37), (0, 0, 4), 9_600, 25)
    light((17, 18, 30), (0, 0, 4), 7_000, 20)
