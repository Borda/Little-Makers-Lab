"""Build the tabletop dam and check all three sluice openings.

Purpose: Give the illustrator the complete upstream tub, sliding plate, its two pegs and the downstream tray at their assembled scale.
Scope: Read centimetres from out/geometry.json and show the middle opening and a leaf at the start of its observation.
Usage: Run make model sluice-gate or make render sluice-gate from the project root.
Outputs: Add the dam and paper-thin leaf geometry to the studio and print the opening areas and tray reserve.
Failure: Raise ValueError if the plate fails to block the outlet at the closed setting, a lift produces the wrong open
    area, the pegs miss the gate or reach the water, the floating marker cannot fit in the downstream reach or the tray cannot contain the available water.
Used by: The shared Blender studio for geometric checks and the illustrated edition.
"""

import bpy
from basin import molded_basin, shallow_fill
from geometry import smooth_cylinder
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _subtract(part, cutter):
    """Apply a measured cut and discard its construction solid."""
    cut = part.modifiers.new("Opening", "BOOLEAN")
    cut.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _check_opening(front, gate, view_x, floor, outlet_width, gaps):
    """Probe the real front-wall and gate meshes at and beside each opening."""
    along = Vector((-1, 0, 0))
    travel = 1.0
    gate_center = gate.location.z
    for gap in gaps:
        gate.location.z = gate_center + gap
        bpy.context.view_layer.update()
        # A horizontal ray below a raised plate reaches the tub, while one above must hit the plate.
        for point_z, expect_gate in [(max(gap / 2, 0.01), gap == 0), (gap + 0.08, True)]:
            start = Vector((view_x, 0, floor + point_z))
            gate_hit = gate.ray_cast(gate.matrix_world.inverted() @ start, along, distance=travel)[0]
            if gate_hit != expect_gate:
                raise ValueError(f"Gate mesh produced the wrong gap at {gap:g} cm")
        side = Vector((view_x, outlet_width / 2 + 0.03, floor + 0.1))
        if not front.ray_cast(front.matrix_world.inverted() @ side, along, distance=travel)[0]:
            raise ValueError("The opening mesh must preserve the frame on both sides")
    gate.location.z = gate_center + gaps[1]
    bpy.context.view_layer.update()


def _leaf(x, height, size, green, rib):
    """Shape a shallow folded leaf so its central vein is visible from above."""
    vertices = [
        (0.56, 0, 0.01),
        (0.25, 0.24, 0.04),
        (-0.12, 0.27, 0),
        (-0.42, 0.12, 0),
        (-0.52, -0.02, 0.01),
        (-0.26, -0.17, 0.014),
        (0.05, -0.23, 0.025),
        (0.32, -0.16, 0.09),
        (0.07, 0, 0.10),
    ]
    mesh = bpy.data.meshes.new("Leaf blade")
    mesh.from_pydata(
        [(x + size * a, size * b, height + size * c) for a, b, c in vertices],
        [],
        [(i, (i + 1) % 8, 8) for i in range(8)],
    )
    mesh.update()
    blade = bpy.data.objects.new("Floating leaf", mesh)
    bpy.context.collection.objects.link(blade)
    mesh.materials.append(green)
    vein = box("Leaf vein", (x + 0.04, 0, height + 0.107 * size), (0.81 * size, 0.03, 0.028), rib, 0.012)
    vein.rotation_euler.y = 0.025


def _pegs(d, wall_x, rim, water):
    """Clip a peg over the wall and each long edge of the gate, clear of the water and of the fingers."""
    wide, long = d["peg"]
    grip, offset = d["peg_grip"], d["peg_offset"]
    clamp = (d["tub_wall"] + d["gate"][2]) / 2
    free = 2 * offset - wide
    hold = d["gate"][0] / 2 - offset + wide / 2
    dry = rim - grip - water
    if free < 3 or hold < 0.5 or dry < 0.5:
        raise ValueError("The pegs must hold the gate, leave room for the fingers and stay above the water")
    if offset + wide / 2 > d["tub"][1] / 2 - d["tub_wall"]:
        raise ValueError("The pegs must fit on the short wall")
    wood = material("Peg wood", (0.80, 0.55, 0.30), (3, 12, 3), 0.012)
    steel = material("Peg spring", (0.56, 0.60, 0.63), (4, 4, 4), 0.003, 0.25)
    side = [(clamp, 0), (0.55, 0.1), (0.62, 1.5), (0.75, 2.6), (1.25, 0.94 * long), (1.1, long), (0.72, long)]
    side += [(clamp + 0.04, 2.7), (clamp, 1.6)]
    count = len(side)
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    for middle in (-offset, offset):
        for sign in (-1, 1):
            mesh = bpy.data.meshes.new("Peg leg")
            mesh.from_pydata(
                [(wall_x + sign * a, middle + y, rim - grip + b) for y in (-wide / 2, wide / 2) for a, b in side],
                [],
                faces,
            )
            mesh.materials.append(wood)
            leg = bpy.data.objects.new("Peg leg", mesh)
            bpy.context.collection.objects.link(leg)
            bevel = leg.modifiers.new("Rounded edges", "BEVEL")
            bevel.width = 0.05
            bevel.segments = 3
        spring = smooth_cylinder("Peg spring", (wall_x, middle, rim - grip + 2.3), 0.38, wide + 0.2, steel, sides=48)
        spring.rotation_euler.x = 1.5708
    print(f"Pegs: {hold:.2f} cm on the gate, {free:.2f} cm for the fingers, {dry:.2f} cm above the water.")


def assemble() -> None:
    """Check all settings and display the leaf downstream of the raised gate held by its two pegs."""
    d = dimensions()
    tray_l, tray_w, tray_h = d["tray"]
    tub_l, tub_w, tub_h = d["tub"]
    wall, shell, base = d["wall"], d["tub_wall"], d["tub_floor"]
    opening_w, opening_h = d["outlet"]
    gate_w, gate_h, gate_t = d["gate"]
    upper, lower, gaps = d["upstream_depth"], d["downstream_depth"], d["gaps"]
    left, right = -tray_l / 2 + wall, tray_l / 2 - wall
    tub_left = left + 1
    tub_face = tub_left + tub_l
    floor_z = wall + base
    leaf_x = tub_face + d["leaf_start"]
    downstream = right - tub_face
    reach = right - leaf_x - d["leaf_length"] / 2
    if not (0 == gaps[0] < gaps[1] < gaps[2] < opening_h < upper < tub_h - base < gate_h):
        raise ValueError("Gate settings must fit inside the outlet and starting water depth")
    if not opening_w < gate_w < tub_w - 2 * shell or reach < 10:
        raise ValueError("The plate must cover the outlet and the leaf needs a downstream reach")
    wet_area = (tray_l - 2 * wall) * (tray_w - 2 * wall) - tub_l * tub_w
    drain_volume = upper * (tub_l - 2 * shell) * (tub_w - 2 * shell)
    reserve = tray_h - wall - lower - drain_volume / wet_area
    if reserve <= 0 or downstream <= 0:
        raise ValueError("The tray must hold all of the water if the tub drains")

    teal = material("Dark teal catch tray", (0.037, 0.27, 0.26), (6, 6, 6), 0, 0.19)
    honey = material("Clear plastic reservoir", (0.77, 0.89, 0.91), (1, 1, 1), 0, 0.18)
    clear_wall(honey)
    gold = material("Ochre gate", (0.92, 0.48, 0.09), (9, 9, 9), 0.01, 0.33)
    water = material("Water surface", (0.20, 0.56, 0.72), (8, 8, 0.6), 0.009, 0.17)
    liquid(water, ripple=0.02)
    green = material("Leaf green", (0.22, 0.40, 0.055), (14, 8, 3), 0.015)
    rib = material("Leaf vein", (0.72, 0.80, 0.32), (9, 9, 9), 0.006)
    ink = material("Marker black", (0.12, 0.095, 0.065), (1, 1, 1), 0)

    tray_length, tray_width = tray_l - 2 * wall, tray_w - 2 * wall
    molded_basin(tray_length, tray_width, wall, wall, tray_h - wall, 1.15, teal)
    tub_x = (tub_face + tub_left) / 2
    tub_front = tub_face - shell / 2
    tub_length, tub_width = tub_l - 2 * shell, tub_w - 2 * shell
    tub = molded_basin(tub_length, tub_width, base, shell, tub_h - base, 0.6, honey)
    tub.location = (tub_x, 0, wall)
    opening = box("Outlet cut", (tub_front, 0, floor_z + opening_h / 2), (3 * shell, opening_w, opening_h), honey, 0)
    _subtract(tub, opening)
    tub_from_world = tub.matrix_world.inverted()
    lower_probe = tub_from_world @ Vector((tub_face + 0.2, 0, floor_z + opening_h - 0.01))
    upper_probe = tub_from_world @ Vector((tub_face + 0.2, 0, floor_z + opening_h + 0.01))
    direction = Vector((-1, 0, 0))
    if tub.ray_cast(lower_probe, direction, distance=1)[0] or not tub.ray_cast(upper_probe, direction, distance=1)[0]:
        raise ValueError("The upper crosspiece must meet the specified outlet height")
    gate_x = tub_face - shell - gate_t / 2
    gate = box("Sliding plate", (gate_x, 0, floor_z + gate_h / 2), (gate_t, gate_w, gate_h), gold, 0.03)
    _check_opening(tub, gate, tub_face + 0.2, floor_z, opening_w, gaps)
    for gap in gaps:
        height = wall + tub_h + gaps[1] - gap
        box("Lift mark", (gate_x + gate_t / 2, 0, height), (0.012, 0.8, 0.035), ink, 0.004)

    _pegs(d, tub_face - (shell + gate_t) / 2, wall + tub_h, wall + base + upper)

    reservoir = shallow_fill(tub_length - gate_t, tub_width, floor_z, upper, 0.6, water)
    reservoir.location.x = tub_x - gate_t / 2
    downstream_water = shallow_fill(tray_length, tray_width, wall, lower, 1.15, water)
    reservoir_footprint = box(
        "Reservoir footprint", (tub_x, 0, wall + lower / 2), (tub_l, tub_w, lower + 0.1), water, 0.035
    )
    _subtract(downstream_water, reservoir_footprint)
    box(
        "Water under gate",
        (tub_face, 0, floor_z + gaps[1] / 2),
        (shell + 0.45, opening_w - 0.045, gaps[1]),
        water,
        0.035,
    )
    _leaf(leaf_x, wall + lower, d["leaf_length"], green, rib)

    table = material("Pale clay tabletop", (0.76, 0.63, 0.52), (5, 5, 5), 0.011)
    box("Table", (0, 0, -0.5), (300, 300, 1), table, 0)
    light((-20, -26, 42), (0, 0, 3), 11300, 25)
    light((25, 15, 41), (0, 0, 2), 6700, 22)
    print(
        f"Clear outlet heights {[round(g * 10) for g in gaps]} mm, areas {[g * opening_w for g in gaps]} cm². "
        f"Full-drain tray reserve {reserve:.2f} cm. Leaf travel before rim {reach:.1f} cm."
    )
