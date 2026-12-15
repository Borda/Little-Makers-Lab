"""Build the sheltered tealight and check the stone ring and the hair dryer positions.

Purpose: Check that the tealight fits the tin dish, the stones close a ring at the stated clearance and stand
    taller than the flame, the lying dryer points at flame height and every marked distance leaves the dryer
    clear of the stones.
Scope: Work in centimetres from the prepared geometry. Model the stones as ellipsoids and the flame as a fixed
    teardrop of the estimated height. The view freezes the set-up. It does not simulate the air stream, the
    flame or heat.
Usage: Run make model campfire-windbreak or make render campfire-windbreak from the project root.
Outputs: Print measurements and leave the ring with the dryer at the shown mark in the shared Blender studio.
Failure: Reject a dish too small, an open or crowded ring, stones lower than the flame, a dryer aimed away from
    the flame or a mark that brings the dryer too close to the stones.
Used by: The studio for the sheltered campfire card and the chapter preview.
"""

from math import cos, pi, sin

import bpy
from geometry import beveled_cylinder, flat_disc, insulated_lead, mesh_bounds
from studio import box, dimensions, light, material

# Small fixed variations so the stones look collected, not cast. Each entry scales length, depth and height.
_SHAPES = [(1.0, 1.0, 1.0), (0.94, 1.05, 0.93), (0.97, 0.92, 0.97), (1.0, 1.04, 0.95)]


def _close(label, measured, expected, tolerance=0.02):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _glow(name, color, strength):
    """Make a self-lit surface for the flame."""
    glow = bpy.data.materials.new(name)
    if glow.node_tree is None:
        glow.use_nodes = True
    shader = glow.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Emission Color"].default_value = (*color, 1)
    shader.inputs["Emission Strength"].default_value = strength
    return glow


def _paving(d):
    """Lay concrete slabs with narrow joints around the test site."""
    size = d["slab"]
    tones = [material("Concrete slab", (0.52, 0.52, 0.5), (0.9, 0.9, 0.9), 0.01, 0.85)]
    tones.append(material("Concrete slab light", (0.6, 0.59, 0.56), (0.9, 0.9, 0.9), 0.01, 0.85))
    box("Joint bed", (40, 0, -2.5), (4 * size, 3 * size, 3), material("Grit", (0.2, 0.2, 0.19), (3, 3, 3), 0), 0)
    for i, x in enumerate((-20, 20, 60, 100)):
        for j, y in enumerate((-size, 0, size)):
            box("Paving slab", (x, y, -2), (size - 0.5, size - 0.5, 4), tones[(i + j) % 2], 0.3)


def _tealight(d):
    """Stand the tealight in the dish and return the flame's lowest and highest points."""
    if d["tealight_radius"] >= d["dish_radius"] - 1:
        raise ValueError("The tealight must stand inside the dish with room around it")
    tin = material("Tin", (0.72, 0.72, 0.7), (20, 20, 20), 0.002, 0.3)
    wall_height = d["dish_height"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=d["dish_radius"],
        depth=wall_height,
        end_fill_type="NOTHING",
        location=(0, 0, wall_height / 2),
    )
    wall = bpy.context.object
    wall.name = "Dish wall"
    wall.data.materials.append(tin)
    shell = wall.modifiers.new("Sheet", "SOLIDIFY")
    shell.thickness = d["dish_wall"]
    floor = d["dish_wall"]
    flat_disc("Dish floor", (0, 0, floor / 2), d["dish_radius"], floor, tin)
    cup = material("Aluminium cup", (0.8, 0.8, 0.82), (30, 30, 30), 0.001, 0.25)
    flat_disc("Tealight cup", (0, 0, floor + d["tealight_height"] / 2), d["tealight_radius"], d["tealight_height"], cup)
    wax = material("Wax", (0.95, 0.94, 0.9), (8, 8, 8), 0.002, 0.5)
    top = floor + d["tealight_height"]
    flat_disc("Wax", (0, 0, top + 0.01), d["tealight_radius"] - 0.1, 0.02, wax)
    wick = material("Wick", (0.08, 0.06, 0.05), (10, 10, 10), 0.001)
    flat_disc("Wick", (0, 0, top + d["wick"] / 2), 0.06, d["wick"], wick, sides=12)
    base = top + d["flame_base"]
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=1, location=(0, 0, base + d["flame_height"] / 2)
    )
    flame = bpy.context.object
    flame.name = "Flame"
    flame.scale = (d["flame_width"] / 2, d["flame_width"] / 2, d["flame_height"] / 2)
    flame.data.materials.append(_glow("Flame", (1.0, 0.55, 0.12), 30))
    (_, _), (_, _), (low, high) = mesh_bounds(flame)
    _close("Flame height", high - low, d["flame_height"])
    print(
        f"Tealight {2 * d['tealight_radius']:g} cm in a {2 * d['dish_radius']:g} cm dish, flame {low:.2f}-{high:.2f} cm"
    )
    return low, high


def _ring(d, flame_top):
    """Close a ring of stones around the dish and check the joints, clearance and cover."""
    n, length, depth, height = d["stones"], d["stone_length"], d["stone_depth"], d["stone_height"]
    radius = d["dish_radius"] + d["clearance"] + depth / 2
    joint = 2 * radius * sin(pi / n) - length
    if not 0 < joint <= d["max_joint"]:
        raise ValueError(f"Stones must close the ring without overlapping, joint {joint:.2f} cm")
    if height - flame_top < d["min_flame_cover"]:
        raise ValueError("The stones must stand taller than the flame")
    stone = material("Field stone", (0.45, 0.4, 0.34), (1.2, 1.2, 1.2), 0.25, 0.9)
    inner = []
    for i in range(n):
        angle = 2 * pi * i / n + pi / n
        sl, sd, sh = _SHAPES[i % len(_SHAPES)]
        h = height * sh
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=32, ring_count=16, radius=1, location=(radius * cos(angle), radius * sin(angle), h / 2)
        )
        part = bpy.context.object
        part.name = "Stone"
        part.scale = (depth * sd / 2, length * sl / 2, h / 2)
        part.rotation_euler = (0, 0, angle)
        part.data.materials.append(stone)
        bpy.context.view_layer.update()
        inner.append(radius - depth * sd / 2)
        if i == 0:
            _close("Full-height stone", mesh_bounds(part)[2][1], height)
    lowest = height * min(shape[2] for shape in _SHAPES)
    if lowest - flame_top < d["min_flame_cover"]:
        raise ValueError("The lowest stone must still cover the flame")
    gap = 2 * radius * sin(2 * pi / n) - length
    print(
        f"Ring of {n} stones at {radius:g} cm: joints {joint:.2f} cm, {min(inner) - d['dish_radius']:.2f} cm from dish, "
        f"lowest stone {lowest:.2f} cm covers the flame top by {lowest - flame_top:.2f} cm, "
        f"one stone removed leaves {gap:.2f} cm"
    )
    return radius + depth / 2


def _dryer(d, distance, outer, flame):
    """Lay the dryer on its side with the nozzle tip at the mark and check its aim and clearance."""
    axis = d["dryer_radius"]
    low, high = flame
    if not low <= axis <= high:
        raise ValueError("The lying dryer must point at flame height")
    if distance - outer < d["min_dryer_gap"]:
        raise ValueError(f"The dryer at {distance:g} cm comes too close to the stones")
    plastic = material("Dryer plastic", (0.05, 0.42, 0.55), (20, 20, 20), 0.003, 0.35)
    nozzle_x = distance + d["nozzle_length"] / 2
    nozzle = beveled_cylinder(
        "Nozzle", (nozzle_x, 0, axis), d["nozzle_radius"], d["nozzle_length"], plastic, horizontal=True
    )
    barrel_x = distance + d["nozzle_length"] + d["dryer_length"] / 2
    beveled_cylinder("Barrel", (barrel_x, 0, axis), d["dryer_radius"], d["dryer_length"], plastic, horizontal=True)
    grip_x = distance + d["nozzle_length"] + 0.6 * d["dryer_length"]
    grip_y = -(d["dryer_radius"] + d["handle_length"] / 2 - 0.5)
    grip_size = (d["handle_width"], d["handle_length"], d["handle_height"])
    box("Handle", (grip_x, grip_y, d["handle_height"] / 2), grip_size, plastic, 0.8)
    tip = mesh_bounds(nozzle)[0][0]
    _close(f"Nozzle at {distance:g} cm", tip, distance)
    print(f"Dryer at {distance:g} cm: axis {axis:g} cm high, {distance - outer:.2f} cm clear of the stones")
    return grip_x, grip_y - d["handle_length"] / 2


def _chalk(d):
    """Draw chalk lines across the dryer's path at each distance."""
    chalk = material("Chalk", (0.95, 0.95, 0.92), (15, 15, 15), 0)
    for distance in d["distances"]:
        box("Chalk mark", (distance, 0, 0.01), (d["chalk_width"], d["chalk_length"], 0.02), chalk, 0)


def assemble() -> None:
    """Check every dryer mark, then keep the dryer at the shown mark for the opening view."""
    d = dimensions()
    if sorted(d["distances"], reverse=True) != d["distances"] or d["shown"] not in d["distances"]:
        raise ValueError("List the marks from far to near and show one of them")
    _paving(d)
    flame = _tealight(d)
    outer = _ring(d, flame[1])
    for distance in d["distances"]:
        before = set(bpy.data.objects)
        grip = _dryer(d, distance, outer, flame)
        if distance != d["shown"]:
            for part in set(bpy.data.objects) - before:
                bpy.data.objects.remove(part, do_unlink=True)
        else:
            cord = grip
    insulated_lead(
        "Cord",
        [(cord[0], cord[1], 0.4), (cord[0] + 10, cord[1] - 12, 0.2), (95, -50, 0.2)],
        material("Cord", (0.1, 0.1, 0.1), (10, 10, 10), 0.001),
    )
    _chalk(d)
    lid = material("Steel lid", (0.7, 0.7, 0.72), (20, 20, 20), 0.002, 0.3)
    flat_disc("Snuffing lid", (-12, 32, 0.5), d["lid_radius"], 1, lid)
    flat_disc("Lid knob", (-12, 32, 1.8), 1.6, 1.6, material("Knob", (0.1, 0.1, 0.1), (10, 10, 10), 0.002))
    light((-50, -90, 120), (15, 0, 3), 60000, 80)
    light((70, 60, 100), (10, 0, 3), 25000, 70)
