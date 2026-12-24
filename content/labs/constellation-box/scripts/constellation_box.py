"""Build and measure a cardboard projector with four openings.

Purpose: Check how the pattern from one small source clears its cardboard mask and scales on a parallel wall.
Scope: Make the cardboard shell, punched ends, matte rear diffuser, torch and tabletop scene in Blender centimetres.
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


def assemble() -> None:
    """Assemble the box and torch and show the middle trial on the studio wall."""
    d = dimensions()
    length, width, height, thickness = (d[key] for key in ("box_length", "box_width", "box_height", "wall_thickness"))
    cardboard = material("Brown paperboard", (0.50, 0.29, 0.14), (3, 8, 8), 0.018)
    edge = material("Lid edge", (0.62, 0.39, 0.19), (3, 8, 8), 0.015)
    torch = material("Yellow torch handle", (0.86, 0.47, 0.06), (10, 10, 10), 0.012)
    head = material("Teal torch head", (0.024, 0.27, 0.25), (10, 10, 10), 0.012)
    button = material("Red torch button", (0.62, 0.06, 0.04), (10, 10, 10), 0.012)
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

    # The torch glass touches the tape; its body hangs outside the closed case.
    tape_thickness = 0.04
    diffuser = box(
        "Diffuser tape", (source_face - tape_thickness / 2, 0, centre_z), (tape_thickness, 3.2, 3.2), tape, 0
    )
    torch_length = d["torch_length"]
    torch_start = source_face - tape_thickness - torch_length
    body = _cylinder(
        "Torch body", (torch_start + torch_length / 2, 0, centre_z), d["torch_diameter"], torch_length, torch
    )
    _cylinder("Torch head", (source_face - 1.64, 0, centre_z), d["torch_diameter"] + 0.2, 3.1, head)
    box("Power button", (torch_start + 3.2, 0, centre_z + d["torch_diameter"] / 2), (1.4, 0.8, 0.32), button, 0.12)
    # Three bent strips hold the head: each has one half on the torch and one half on the box.
    box("Upper strip on torch", (source_face - 1, 0, centre_z + 1.34), (2, 1.6, 0.08), tape, 0.025)
    box("Upper strip on box", (source_face - 0.08, 0, centre_z + 2.25), (0.08, 1.6, 1.9), tape, 0.025)
    for side in (-1, 1):
        box("Side strip on torch", (source_face - 1, side * 1.34, centre_z), (2, 0.08, 1.6), tape, 0.025)
        box("Side strip on box", (source_face - 0.08, side * 2.25, centre_z), (0.08, 1.9, 1.6), tape, 0.025)
    if not isclose(
        max((body.matrix_world @ v.co).x for v in body.data.vertices),
        min((diffuser.matrix_world @ v.co).x for v in diffuser.data.vertices),
        abs_tol=0.0001,
    ):
        raise ValueError("The torch lens must sit against the diffuser")
    print(
        "Punched rims: 5 mm rear, four 3 mm front, three of them on 3 cm centres; central rays and diffuser contact verified"
    )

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
