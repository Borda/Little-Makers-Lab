"""Build the three cup stacks for the first-drop experiment.

Purpose: Check the seating depth, air space, outlet size and liquid capacity for the
    empty control, equal sand and clay layers and thicker sand challenge.
Scope: Make dry geometry from the studio dimensions in centimetres. The material meshes
    illustrate different fills without computing their permeability or breakthrough times.
Usage: Run make model soil-permeability or make render soil-permeability from the repository root.
Outputs: Add clear cups, lettered stickers, cloth, sample fills and a catch tray to the scene and print measured fits.
Failure: Raise ValueError when a cup does not seat, the outlet is obstructed by its holder or
    the dose would exceed the available space.
Used by: tools/studio.py for fit verification and the illustrated lab opening.
"""

from math import atan, cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _turned_part(name, x, profile, finish, vent=0, half_angle=0):
    """Turn a radial profile into a smooth cup wall or fill with a small rim notch."""
    count = 96
    vertices = []
    for radius, z, at_rim in profile:
        for i in range(count):
            angle = tau * i / count
            # Lower a short section at the front of the receiver's rim to vent the nested cups.
            depth = vent if at_rim and abs(angle - 1.5 * pi) < half_angle else 0
            vertices.append((x + radius * cos(angle), radius * sin(angle), z - depth))
    faces = []
    for start in range(0, len(vertices), count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, (b + count) % len(vertices), (a + count) % len(vertices)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.2
    return part


def _disc(name, x, low, high, bottom, top, finish):
    """Build the thin cloth or soil fill at its measured radius."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=96, radius1=bottom, radius2=top, depth=high - low, location=(x, 0, (high + low) / 2)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _sticker(letter, x, base, gradient, seat, low, high, paper, ink):
    """Wrap a lettered paper sticker around the front of a cup above its fill."""
    count, half_width, gap = 24, 0.9, 0.02
    vertices = []
    for z in (low, high):
        radius = base + gradient * (z - seat) + gap
        for i in range(count + 1):
            angle = 1.5 * pi + (2 * i / count - 1) * half_width / radius
            vertices.append((x + radius * cos(angle), radius * sin(angle), z))
    faces = [(i, i + 1, i + count + 2, i + count + 1) for i in range(count)]
    mesh = bpy.data.meshes.new(f"Sticker {letter}")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(f"Sticker {letter}", mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(paper)
    middle = (low + high) / 2
    front = base + gradient * (middle - seat) + 2.5 * gap
    bpy.ops.object.text_add(location=(x, -front, middle), rotation=(pi / 2 + atan(gradient), 0, 0))
    mark = bpy.context.object
    mark.name = f"Letter {letter}"
    mark.data.body = letter
    mark.data.size = 1.7
    mark.data.offset = 0.03
    mark.data.align_x, mark.data.align_y = "CENTER", "CENTER"
    mark.data.materials.append(ink)


def _check_fit(d, x, receiver, cup, cloth, sample):
    """Measure wall contact, outlet and space for the full dose using mesh vertices."""
    receiver_top = max(v.co.z for v in receiver.data.vertices)
    receiver_rim = [v.co for v in receiver.data.vertices if isclose(v.co.z, receiver_top, abs_tol=0.00001)]
    receiver_radius = min(((p.x - x) ** 2 + p.y**2) ** 0.5 for p in receiver_rim)
    vent_edge = [p.co.z for p in receiver.data.vertices if p.co.y < -d["receiver_radius"] + 0.03]
    if not any(isclose(z, receiver_top - d["vent_depth"], abs_tol=0.00001) for z in vent_edge):
        raise ValueError("Receiver rim needs an air outlet")
    rings = list(cup.data.vertices)
    outer_base, outer_rim, inner_rim, _, bore, _ = [rings[i].co for i in range(0, len(rings), 96)]
    gradient = (outer_rim.x - outer_base.x) / (outer_rim.z - outer_base.z)
    bore_radius = bore.x - x
    at_rim = outer_base.x - x + gradient * (receiver_top - outer_base.z)
    if not isclose(at_rim, receiver_radius, abs_tol=0.00001) or not isclose(
        bore_radius, d["hole_radius"], abs_tol=0.00001
    ):
        raise ValueError("The cup must seat on the receiver rim with the stated outlet")
    lowest_receiver_floor = d["wall"]
    caught_depth = d["dose_ml"] / (pi * receiver_radius**2)
    if not lowest_receiver_floor + caught_depth < outer_base.z < receiver_top < outer_rim.z:
        raise ValueError("There must be room for the first drops and the full dose below the outlet")
    cloth_edges = [cloth.matrix_world @ v.co for v in cloth.data.vertices]
    if not bore_radius < max(p.x for p in cloth_edges) - x < outer_base.x - x - d["wall"]:
        raise ValueError("The cloth must cover the outlet and fit inside the cup")
    fill_start = max(p.z for p in cloth_edges)
    fill_top = max((sample.matrix_world @ v.co).z for v in sample.data.vertices) if sample else fill_start
    water_radius = inner_rim.x - x - gradient * (inner_rim.z - fill_top)
    water_depth = d["dose_ml"] / (pi * water_radius**2)
    if fill_top + water_depth >= inner_rim.z:
        raise ValueError("The dose must fit above the fill within the cup")
    print(
        f"Layer {fill_top - fill_start:.2f} cm; outlet {2 * bore_radius:.2f} cm; "
        f"outlet height {outer_base.z - lowest_receiver_floor:.2f} cm; caught water ≤ {caught_depth:.2f} cm"
    )


def assemble() -> None:
    """Place the control, sand and clay cups in matched holders and check the thicker fill."""
    d = dimensions()
    base, rim, height = d["cup_base_radius"], d["cup_rim_radius"], d["cup_height"]
    radius, receiver_top, wall = d["receiver_radius"], d["receiver_height"], d["wall"]
    gradient = (rim - base) / height
    seat = receiver_top - (radius - base) / gradient
    top = seat + height
    floor = seat + wall
    if not 0 < (radius - base) / gradient < height:
        raise ValueError("The tapered cups must pass into the receiver and catch on its rim")
    if (
        min(d["sample_layers"]) != 0
        or len(set(d["sample_layers"])) != 2
        or d["sample_layers"][1] != d["sample_layers"][2]
    ):
        raise ValueError("The comparison needs an empty control and two equal fills")
    plastic = material("Clear reusable plastic", (0.97, 0.98, 1), (2, 2, 2), 0.0005, 0.12)
    shader = plastic.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.46
    linen = material("Pale cotton discs", (0.86, 0.81, 0.67), (25, 30, 30), 0.015)
    sand = material("Damp sand", (0.64, 0.41, 0.19), (11, 11, 11), 0.045)
    clay = material("Smooth red clay", (0.43, 0.15, 0.075), (3, 5, 5), 0.008)

    cup_profile = [
        (base, seat, False),
        (rim, top, False),
        (rim - wall, top, False),
        (base - wall + gradient * wall, floor, False),
        (d["hole_radius"], floor, False),
        (d["hole_radius"], seat, False),
    ]
    receiver_profile = [
        (0.00001, 0, False),
        (radius + wall, 0, False),
        (radius + wall, receiver_top, True),
        (radius, receiver_top, True),
        (radius, wall, False),
        (0.00001, wall, False),
    ]
    cloth_top = floor + d["cloth_height"]
    sample_base = base - wall + gradient * (cloth_top - seat)
    paper = material("White paper sticker", (0.95, 0.95, 0.92), (2, 2, 2), 0.002)
    ink = material("Dark ink", (0.01, 0.03, 0.06), (2, 2, 2), 0.002)
    sticker_low, sticker_high = seat + d["sticker_bottom"], seat + d["sticker_top"]
    if not cloth_top + d["challenge_layer"] < sticker_low < sticker_high < top:
        raise ValueError("The stickers must stay above the fill and below the cup rim")
    for x, letter, depth, finish in zip((-9.5, 0, 9.5), "ABC", d["sample_layers"], (None, sand, clay)):
        receiver = _turned_part(
            "Catch container", x, receiver_profile, plastic, d["vent_depth"], d["vent_width"] / (2 * radius)
        )
        cup = _turned_part("Cup with centre hole", x, cup_profile, plastic)
        _sticker(letter, x, base, gradient, seat, sticker_low, sticker_high, paper, ink)
        cloth = _disc("Thin cotton liner", x, floor, cloth_top, d["cloth_radius"], d["cloth_radius"], linen)
        sample = None
        if finish:
            sample = _disc(
                "Sample", x, cloth_top, cloth_top + depth, sample_base, sample_base + gradient * depth, finish
            )
        _check_fit(d, x, receiver, cup, cloth, sample)
        if finish == sand:
            extra = d["challenge_layer"]
            challenge = _disc(
                "Challenge sand", x, cloth_top, cloth_top + extra, sample_base, sample_base + gradient * extra, sand
            )
            _check_fit(d, x, receiver, cup, cloth, challenge)
            bpy.data.objects.remove(challenge, do_unlink=True)

    table = material("Blue laminate", (0.09, 0.28, 0.36), (1, 15, 12), 0.008)
    glaze = material("Tray enamel", (0.18, 0.39, 0.43), (4, 4, 4), 0.008, 0.42)
    box("Tray floor", (0, 0, -0.15), (30, 11, 0.3), glaze, 0.12)
    for side in (-1, 1):
        box("Tray lip", (0, side * 5.3, 0), (30, 0.4, 0.5), glaze, 0.12)
        box("Tray lip", (side * 14.8, 0, 0), (0.4, 10.5, 0.5), glaze, 0.12)
    box("Table", (0, 0, -1.30), (130, 130, 2), table, 0.15)
    light((-12, -20, 32), (0, 0, 4), 9500, 18)
    light((22, 16, 25), (0, 0, 6), 8000, 18)
