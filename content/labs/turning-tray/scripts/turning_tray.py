"""Assemble the tabletop marble bearing and check its clearance in both trials.

Purpose: Give the illustration a consistent box lid, card disc and round tray over six loose marbles.
Scope: Dimensions are nominal centimetres. The static model checks room for the cage and marbles and the two
    tray support heights. It describes fit and leaves friction and wobble to the tabletop comparison.
Usage: Run make model turning-tray or make render turning-tray from the repository root.
Outputs: Populate the shared Blender scene with the full bearing and a contrasting tabletop.
Failure: Insufficient spacing, an overlapping part or invalid mesh setup stops generation before saving.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _disc(name, radius, depth, base, finish=None):
    """Make a round plate with its bottom on the stated support height."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(0, 0, base + depth / 2))
    part = bpy.context.object
    part.name = name
    if finish is not None:
        part.data.materials.append(finish)
    return part


def _limits(part):
    """Measure the lower and upper Z surfaces of a mesh in world coordinates."""
    z = [(part.matrix_world @ vertex.co).z for vertex in part.data.vertices]
    return min(z), max(z)


def assemble() -> None:
    """Check that the tray rests on the marbles and has room to slide without them."""
    d = dimensions()
    side, floor, wall = d["lid_inside"], d["lid_floor"], d["wall"]
    radius, orbit = d["marble_radius"], d["orbit_radius"]
    hole, count = d["hole_radius"], d["count"]
    kraft = material("Ochre carton lid", (0.50, 0.27, 0.105), (12, 12, 12), 0.02)
    card = material("Reused amber card", (0.83, 0.66, 0.23), (20, 20, 20), 0.014)
    tray_finish = material("Clear aqua plastic", (0.69, 0.90, 0.96), (1, 1, 1), 0, 0.18)
    surface = tray_finish.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Transmission Weight"].default_value = 0.93
    surface.inputs["IOR"].default_value = 1.47
    glass = material("Blue glass marbles", (0.04, 0.34, 0.68), (1, 1, 1), 0, 0.18)
    yellow = material("Lemon masking tape", (0.95, 0.67, 0.025), (6, 6, 6), 0.009)

    base = box("Box lid floor", (0, 0, floor / 2), (side + 2 * wall, side + 2 * wall, floor), kraft, 0.06)
    z = floor + d["wall_height"] / 2
    border = (side + wall) / 2
    for direction in (-1, 1):
        box("Side rim", (direction * border, 0, z), (wall, side, d["wall_height"]), kraft, 0.045)
        box("End rim", (0, direction * border, z), (side + 2 * wall, wall, d["wall_height"]), kraft, 0.045)

    cage = _disc("Card disc", d["disc_radius"], d["disc_thickness"], floor, card)
    marbles = []
    for i in range(count):
        angle = 2 * pi * i / count
        x, y = orbit * cos(angle), orbit * sin(angle)
        cutter = _disc("Hole cutter", hole, d["disc_thickness"] + 0.2, floor - 0.1)
        cutter.location.x, cutter.location.y = x, y
        bpy.context.view_layer.objects.active = cage
        cut = cage.modifiers.new("Loose marble seat", "BOOLEAN")
        cut.object = cutter
        cut.operation = "DIFFERENCE"
        bpy.ops.object.modifier_apply(modifier=cut.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=(x, y, floor + radius))
        marble = bpy.context.object
        marble.name = "Glass marble"
        marble.data.materials.append(glass)
        for face in marble.data.polygons:
            face.use_smooth = True
        marbles.append(marble)

    tray_base = floor + 2 * radius
    tray = _disc("Flat plastic tray", d["tray_radius"], d["tray_thickness"], tray_base, tray_finish)
    bevel = tray.modifiers.new("Moulded tray edge", "BEVEL")
    bevel.width = 0.06
    bevel.segments = 4
    box(
        "Tray witness mark",
        (0, -d["tray_radius"] + 0.56, tray_base + d["tray_thickness"] + 0.014),
        (0.62, 1.08, 0.028),
        yellow,
        0.01,
    )
    box("Lid witness mark", (0, -border, floor + d["wall_height"] + 0.014), (0.62, 0.24, 0.028), yellow, 0.01)

    # Check the measured support planes before moving the same tray to its slide position.
    bpy.context.view_layer.update()
    top = _limits(base)[1]
    measured_tray_base, _ = _limits(tray)
    for marble in marbles:
        contact, support = _limits(marble)
        if not (isclose(contact, top, abs_tol=0.00001) and isclose(support, measured_tray_base, abs_tol=0.00001)):
            raise ValueError("Every marble must touch the lid floor and tray")
    lip_clearance = side / 2 - d["tray_radius"]
    if not (
        radius < hole < orbit * sin(pi / count)
        and orbit + hole < d["disc_radius"] < d["tray_radius"] < side / 2
        and _limits(cage)[1] < measured_tray_base
    ):
        raise ValueError("The tray, holes and card disc need clearance to turn")
    tray.location.z -= 2 * radius
    bpy.context.view_layer.update()
    if not isclose(_limits(tray)[0], top, abs_tol=0.00001):
        raise ValueError("Control tray must sit on the same lid floor")
    tray.location.z += 2 * radius
    print(
        f"Tray fit verified: {count} loose marble seats, {2 * radius:g} cm rolling lift, "
        f"{lip_clearance:g} cm minimum centred side clearance"
    )

    background = material("Pale blue worktop", (0.40, 0.58, 0.71), (11, 11, 11), 0.008)
    box("Table", (0, 0, -0.5), (100, 100, 1), background, 0.08)
    light((-20, -14, 33), (0, 0, 1), 11500, 25)
    light((17, 7, 24), (0, 0, 1), 7000, 18)
