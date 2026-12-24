"""Fit a removable cardboard tube through a mound of damp sand on a tray.

Purpose: Check the sand cover, exposed grips and room for a straight pull towards the child.
Scope: Read the lab's prepared centimetre dimensions. Roughen the sand only after measuring it. Build a hollow tube and a bank with a matching recess.
    Keep the sand fixed while checking the travel, without modelling cohesion, drag or collapse. Each trial
    starts with an identical dry tube, so the three starting assemblies share one model.
Usage: Run make model sand-tunnel or make render sand-tunnel from the project root.
Outputs: Add the loaded tray and lights to the studio and print the measurements before rendering.
Failure: Raise ValueError if the assembled parts or withdrawal path do not fit.
Used by: tools/studio.py for this activity's local model, preview and illustrated opening.
"""

from math import cos, hypot, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _bank(d, centre):
    """Extrude a sand profile around the outside of the cardboard tube."""
    radius = d["diameter"] / 2
    base, crest = d["base_width"] / 2, d["crest_width"] / 2
    half = d["tube_length"] / 2 - d["exposed_end"]
    height = 2 * radius + d["cover"]
    if not (base > crest > radius > d["wall"] > 0 and half > 0 and d["cover"] > 0 and d["exposed_end"] > 0):
        raise ValueError("Leave a roof, two shoulders and an exposed grip at each end")

    # Leave the sliver under the tube empty where the tube rests directly on the tray.
    arc = [(radius * sin(i * tau / 128), radius * (1 + cos(i * tau / 128))) for i in range(-63, 64)]
    profile = [(-base, 0), *arc, (base, 0), (crest, height), (-crest, height)]
    count = len(profile)
    vertices = [(x, y, z) for x in (centre - half, centre + half) for y, z in profile]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((i, j, j + count, i + count))
    mesh = bpy.data.meshes.new("Sand profile")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bank = bpy.data.objects.new("Damp sand", mesh)
    bpy.context.collection.objects.link(bank)
    sand = material("Play sand", (0.78, 0.48, 0.18), (18, 18, 18), 0.12, 0.92)
    bank.data.materials.append(sand)
    return bank


def _roughen(bank):
    """Give the measured bank soft edges and small lumps, so the picture reads as patted sand."""
    rounded = bank.modifiers.new("Soft edges", "REMESH")
    rounded.mode = "VOXEL"
    rounded.voxel_size = 0.09
    rounded.use_smooth_shade = True
    smooth = bank.modifiers.new("Patted surface", "SMOOTH")
    smooth.factor, smooth.iterations = 0.5, 14
    lumps = bpy.data.textures.new("Sand lumps", "CLOUDS")
    lumps.noise_scale = 0.55
    uneven = bank.modifiers.new("Sand lumps", "DISPLACE")
    uneven.texture, uneven.strength, uneven.mid_level = lumps, 0.16, 0.5


def _check_fit(d, tray, bank, tube):
    """Measure the finished opening and test both ends of a straight slide on the flat tray."""
    graph = bpy.context.evaluated_depsgraph_get()

    def points(obj):
        """Read world coordinates after applying the wall thickness and object transforms."""
        obj = obj.evaluated_get(graph)
        return [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    tray_x, tray_y, tray_z = zip(*points(tray))
    bank_x, bank_y, bank_z = zip(*points(bank))
    shell = points(tube)
    tube_x, _, tube_z = zip(*shell)
    radius = d["diameter"] / 2
    radii = [hypot(v.y, v.z - radius) for v in shell]
    check("Tube outer radius", max(radii), radius)
    check("Tube inner radius", min(radii), radius - d["wall"])
    check("Tube length", max(tube_x) - min(tube_x), d["tube_length"])
    check("Tube contact", min(tube_z), max(tray_z))
    check("Bank contact", min(bank_z), max(tray_z))
    check("Sand cover", max(bank_z) - max(tube_z), d["cover"])
    check("Bore radius", min(hypot(y, z - radius) for y, z in zip(bank_y, bank_z)), max(radii))
    check("Rear grip", min(bank_x) - min(tube_x), d["exposed_end"])
    check("Front grip", max(tube_x) - max(bank_x), d["exposed_end"])
    check("Space in front", max(tray_x) - max(tube_x), d["pull_space"])
    travel = max(bank_x) - min(tube_x)
    spare = max(tray_x) - max(tube_x) - travel
    if min(bank_y) < min(tray_y) or max(bank_y) > max(tray_y) or min(tube_x) < min(tray_x) or spare <= 0:
        raise ValueError("The tray must hold the whole bank and allow the tube to slide clear")
    print(
        f"Sand tunnel: {2 * max(radii):g} cm across, {max(bank_z) - max(tube_z):g} cm cover, "
        f"{d['exposed_end']:g} cm grips, {travel:g} cm pull, {spare:g} cm to spare"
    )


def assemble() -> None:
    """Place the supported tunnel towards the back of a shallow blue tray."""
    d = dimensions()
    length, width = d["tray_length"], d["tray_width"]
    blue = material("Blue enamel", (0.032, 0.26, 0.44), (8, 8, 8), 0.002, 0.36)
    tray = box("Tray", (0, 0, -0.15), (length, width, 0.3), blue, 0.08)
    for side in (-1, 1):
        box("Lip", (side * (length / 2 + 0.15), 0, 0.22), (0.3, width + 0.6, 1.04), blue, 0.12)
        box("Lip", (0, side * (width / 2 + 0.15), 0.22), (length, 0.3, 1.04), blue, 0.12)

    centre = (length - d["tube_length"]) / 2 - d["pull_space"]
    bank = _bank(d, centre)
    radius = d["diameter"] / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=128,
        radius=radius,
        depth=d["tube_length"],
        end_fill_type="NOTHING",
        rotation=(0, pi / 2, 0),
        location=(centre, 0, radius),
    )
    tube = bpy.context.object
    tube.name = "Cardboard tube"
    tube.data.materials.append(material("Kraft card", (0.40, 0.19, 0.075), (12, 12, 4), 0.025))
    wall = tube.modifiers.new("Cardboard wall", "SOLIDIFY")
    wall.thickness = d["wall"]
    wall.offset = -1
    _check_fit(d, tray, bank, tube)
    _roughen(bank)
    table = material("Pale blue table", (0.53, 0.69, 0.79), (2, 12, 12), 0.007)
    box("Table", (0, 0, -1.3), (120, 120, 2), table, 0.1)
    light((17, -19, 24), (centre, 0, 2), 6700, 15)
    light((-21, 12, 20), (centre, 0, 2), 4500, 20)
