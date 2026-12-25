"""Build and measure a cardboard projector with four openings.

Purpose: Check how the pattern from one small source clears its cardboard mask and scales on a parallel wall.
Scope: Make the cardboard shell, punched ends, matte rear diffuser, torch in its sleeve and tabletop scene in Blender centimetres.
Usage: Run make model constellation-box or make lab constellation-box from the project root.
Outputs: Supply a checked scene for the saved model and the illustrated opening, with measured gaps in the Blender log.
Failure: Raise an error when the openings fail to align or the geometric spot envelopes overlap or leave the wall.
Used by: tools/studio.py loads assemble through the lab metadata and supplies the prepared dimensions and camera.
"""

from itertools import combinations
from math import dist, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, diameter, length, finish=None):
    """Orient the round part along the optical axis."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=diameter / 2, depth=length, location=location, rotation=(0, pi / 2, 0)
    )
    obj = bpy.context.object
    obj.name = name
    if finish is not None:
        obj.data.materials.append(finish)
    return obj


def _pierce(panel, hole, diameter, thickness):
    """Subtract a through-hole and leave its measured mesh in the panel."""
    punch = _cylinder("Punch", hole, diameter, thickness * 3)
    opening = panel.modifiers.new("Punched hole", "BOOLEAN")
    opening.operation = "DIFFERENCE"
    opening.object = punch
    bpy.context.view_layer.objects.active = panel
    bpy.ops.object.modifier_apply(modifier=opening.name)
    bpy.data.objects.remove(punch, do_unlink=True)


def _measure_opening(panel, opening, face, expected_diameter):
    """Use the punched rim and a ray through its centre to verify an opening."""
    _, y, z = opening
    rim = [
        vertex
        for co in panel.data.vertices
        if isclose((vertex := panel.matrix_world @ co.co).x, face, abs_tol=0.0001)
        and dist((vertex.y, vertex.z), (y, z)) < expected_diameter * 0.6
    ]
    if not rim:
        raise ValueError(f"No punched rim at {opening} on {panel.name}")
    midpoints, diameters = [], []
    for axis in (1, 2):
        low, high = min(point[axis] for point in rim), max(point[axis] for point in rim)
        midpoints.append((low + high) / 2)
        diameters.append(high - low)
    centre_y, centre_z = midpoints
    traced, *_ = panel.ray_cast(
        panel.matrix_world.inverted() @ Vector((face - 1, centre_y, centre_z)), Vector((1, 0, 0))
    )
    if traced or any(not isclose(size, expected_diameter, abs_tol=0.0001) for size in diameters):
        raise ValueError(f"Incorrect diameter or blocked opening on {panel.name} at {opening}")
    if not isclose(dist(midpoints, (y, z)), 0, abs_tol=0.0001):
        raise ValueError(f"Rim of {panel.name} is off centre at {opening}")
    return centre_y, centre_z, max(diameters) / 2


def _projection(d, source, holes, reach):
    """Project the rim centres and bound how far each spot can spread."""
    source_y, source_z, source_radius = source
    hole_to_wall = reach / d["box_length"]
    scale = 1 + hole_to_wall
    projected = [
        (
            source_y + (y - source_y) * scale,
            source_z + (z - source_z) * scale,
            radius * scale + source_radius * hole_to_wall,
        )
        for y, z, radius in holes
    ]
    for y, z, radius in projected:
        if abs(y) + radius >= d["screen_width"] / 2 or not radius < z < d["screen_height"] - radius:
            raise ValueError(f"Projected spot leaves the wall at {reach:g} cm")
    clearance = min(dist(first[:2], second[:2]) - first[2] - second[2] for first, second in combinations(projected, 2))
    row_gap = dist(projected[0][:2], projected[1][:2])
    if clearance <= 0 or not isclose(row_gap, d["hole_spacing"] * scale, abs_tol=0.0001):
        raise ValueError(f"Spots overlap or spacing is incorrect at {reach:g} cm")
    print(f"Wall {reach:g} cm: row gap {row_gap:.2f} cm, minimum spot clearance {clearance:.2f} cm")
    return projected


def _torch(d, lens, height):
    """Lay a slim torch along the optical axis with its glass at lens."""
    handle = material("Yellow torch handle", (0.86, 0.47, 0.06), (10, 10, 10), 0.012)
    teal = material("Teal torch head", (0.024, 0.27, 0.25), (10, 10, 10), 0.012)
    red = material("Red torch button", (0.62, 0.06, 0.04), (10, 10, 10), 0.012)
    length, slim = d["torch_length"], d["torch_diameter"]
    body = _cylinder("Torch body", (lens - length / 2, 0, height), slim, length, handle)
    head = _cylinder("Torch head", (lens - 1.6, 0, height), d["torch_head_diameter"], 3.1, teal)
    button = box("Power button", (lens - d["torch_switch"], 0, height + slim / 2), (1.4, 0.8, 0.32), red, 0.12)
    return body, head, button


def _sleeve(d, face, height, tape):
    """Wind the opened roll round the torch and fold its four tabs flat against the box."""
    grey = material("Grey cardboard tube", (0.52, 0.46, 0.38), (9, 9, 9), 0.015)
    card = 0.08
    inner = d["torch_head_diameter"] / 2 + d["sleeve_play"]
    length = d["sleeve_strip"] - d["sleeve_tab"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=inner + card,
        depth=length,
        end_fill_type="NOTHING",
        location=(face - length / 2, 0, height),
        rotation=(0, pi / 2, 0),
    )
    sleeve = bpy.context.object
    sleeve.name = "Cardboard sleeve"
    sleeve.data.materials.append(grey)
    solid = sleeve.modifiers.new("Card", "SOLIDIFY")
    solid.thickness = card
    solid.offset = -1
    tabs = []
    reach = inner + card + d["sleeve_tab"] / 2 - 0.1
    for across, up in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        size = (card, d["sleeve_tab"] if across else 2.0, d["sleeve_tab"] if up else 2.0)
        place = (face - card / 2, across * reach, height + up * reach)
        tabs.append(box("Sleeve tab", place, size, grey, 0))
        strip = (0.04, 1.4 if across else 4, 1.4 if up else 4)
        out = reach + 0.75
        box("Tape over tab", (face - card - 0.03, across * out, height + up * out), strip, tape, 0)
    return sleeve, tabs


def _span(obj, axis):
    """Return the limits of a part along a world axis."""
    places = [(obj.matrix_world @ vertex.co)[axis] for vertex in obj.data.vertices]
    return min(places), max(places)


def _check_sleeve(d, back, diffuser, torch, sleeve, tabs):
    """Check the contact of the lens, the free switch and the free way out for the torch."""
    bpy.context.view_layer.update()
    body, head, button = torch
    lens = _span(body, 0)[1]
    if not isclose(lens, _span(diffuser, 0)[0], abs_tol=0.0001):
        raise ValueError("The torch lens must sit against the diffuser")
    if not isclose(_span(sleeve, 0)[1], lens, abs_tol=0.0001):
        raise ValueError("The sleeve must start at the box, where the lens ends")
    if _span(button, 0)[1] >= _span(sleeve, 0)[0]:
        raise ValueError("The sleeve must leave the switch free")
    # The lens has to cover the rear hole even when the torch lies on the bottom of the sleeve.
    play = d["sleeve_play"]
    if not 0.05 <= play <= 0.2 or play + d["source_diameter"] / 2 >= d["torch_diameter"] / 2:
        raise ValueError("The torch must slide in the sleeve and still cover the rear hole")
    if max(_span(part, 2)[1] - _span(part, 2)[0] for part in (body, head)) > d["torch_head_diameter"] + 0.0001:
        raise ValueError("No part of the torch may be wider than its head")
    behind = d["torch_length"] - (d["sleeve_strip"] - d["sleeve_tab"])
    if behind < 3:
        raise ValueError("A child needs at least 3 cm of the torch to pull it out")
    # The lid rim reaches 1.4 cm down and must close over the finished sleeve.
    if max(_span(tab, 2)[1] for tab in tabs) >= d["box_height"] - 1.4 or min(_span(tab, 2)[0] for tab in tabs) <= 0:
        raise ValueError("The tabs must fit between the table and the lid rim")
    if max(abs(limit) for tab in tabs for limit in _span(tab, 1)) >= _span(back, 1)[1]:
        raise ValueError("The tabs must fit on the end of the box")
    print(f"Sleeve holds {d['sleeve_strip'] - d['sleeve_tab']:g} cm of the torch, {behind:g} cm stay free for the hand")


def assemble() -> None:
    """Assemble the box and torch and show the middle trial on the studio wall."""
    d = dimensions()
    length, width, height, thickness = (d[key] for key in ("box_length", "box_width", "box_height", "wall_thickness"))
    cardboard = material("Brown paperboard", (0.50, 0.29, 0.14), (3, 8, 8), 0.018)
    edge = material("Lid edge", (0.62, 0.39, 0.19), (3, 8, 8), 0.015)
    tape = material("Matte adhesive tape", (0.70, 0.53, 0.31), (10, 10, 10), 0.003)
    wall = material("Warm paper wall", (0.57, 0.55, 0.50), (6, 6, 6), 0.006)
    table = material("Blue tabletop", (0.05, 0.12, 0.21), (3, 3, 3), 0.018)
    centre_z = height / 2
    source_face = -length
    front = box("Four-hole front", (-thickness / 2, 0, centre_z), (thickness, width, height), cardboard, 0)
    back = box("Rear wall", (source_face + thickness / 2, 0, centre_z), (thickness, width, height), cardboard, 0)
    chamber_length = length - 2 * thickness
    for side in (-1, 1):
        y = side * (width - thickness) / 2
        box("Cardboard side", (-length / 2, y, centre_z), (chamber_length, thickness, height), cardboard, 0)
        box(
            "Slip-over lid rim",
            (-length / 2, side * (width + thickness) / 2, height - 0.7),
            (length + 2 * thickness, thickness, 1.4),
            edge,
            0.03,
        )
    box("Base", (-length / 2, 0, thickness / 2), (chamber_length, width - 2 * thickness, thickness), cardboard, 0)
    box(
        "Lid",
        (-length / 2, 0, height + thickness / 2),
        (length + 2 * thickness, width + 2 * thickness, thickness),
        edge,
        0.03,
    )

    rear_hole = (source_face + thickness / 2, 0, centre_z)
    _pierce(back, rear_hole, d["source_diameter"], thickness)
    source = _measure_opening(back, rear_hole, source_face, d["source_diameter"])
    holes = []
    spacing = d["hole_spacing"]
    own_y, own_z = d["own_star"]
    if min(dist((own_y, own_z), other) for other in ((0, 0), (spacing, 0), (0, spacing))) < 2:
        raise ValueError("The child's own star must stay 2 cm from the other holes")
    for y, z in ((0, centre_z), (spacing, centre_z), (0, centre_z + spacing), (own_y, centre_z + own_z)):
        hole = (-thickness / 2, y, z)
        _pierce(front, hole, d["hole_diameter"], thickness)
        holes.append(_measure_opening(front, hole, 0, d["hole_diameter"]))
    source_point = Vector((source_face, source[0], source[1]))
    for y, z, _ in holes:
        # A perpendicular pin can pass even when the light's angled path clips the inner rim.
        direction = (Vector((0, y, z)) - source_point).normalized()
        clipped, *_ = front.ray_cast(front.matrix_world.inverted() @ source_point, direction)
        if clipped:
            raise ValueError(f"Front rim intercepts the centre ray at ({y:g}, {z:g}) cm")

    # The torch glass touches the tape. The sleeve holds the torch and lets it slide out.
    tape_thickness = 0.04
    diffuser = box("Diffuser tape", (source_face - tape_thickness / 2, 0, centre_z), (tape_thickness, 4, 1.9), tape, 0)
    torch = _torch(d, source_face - tape_thickness, centre_z)
    sleeve, tabs = _sleeve(d, source_face - tape_thickness, centre_z, tape)
    _check_sleeve(d, back, diffuser, torch, sleeve, tabs)
    print("Punched rims: 5 mm rear, four 3 mm front, three of them on 3 cm centres; central rays verified")

    projections = {reach: _projection(d, source, holes, reach) for reach in d["wall_distances"]}
    reach = d["cover_distance"]
    box(
        "Projection wall",
        (reach + 0.25, 0, d["screen_height"] / 2),
        (0.5, d["screen_width"], d["screen_height"]),
        wall,
        0,
    )
    dot = material("Illustrative light spot", (0.87, 0.58, 0.21), (10, 10, 10), 0)
    shader = dot.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Emission Color"].default_value = (1, 0.68, 0.25, 1)
    shader.inputs["Emission Strength"].default_value = 1.4
    for y, z, radius in projections[reach]:
        _cylinder("Illustrative projected spot", (reach - 0.015, y, z), radius * 2, 0.024, dot)
    box("Blue worktable", (-7, 0, -0.5), (230, 230, 1), table, 0)
    light((-20, -32, 39), (0, 0, 5), 17000, 30)
    light((4, 23, 24), (-2, 0, 6), 10000, 24)
