"""Build the open cardboard periscope and check its folded line of sight.

Purpose: Check that the box hides the arrow from a fixed eye position and that two mirrors show the whole arrow card.
Scope: Read centimetres from out/geometry.json and model the sides, mirrors, arrow card, wall and box. A centre ray
    and the edge rays of the unfolded path establish the view. A prototype is needed to check alignment
    tolerances, taping strength and how clearly a child sees the arrow.
Usage: Run make model box-periscope or make render box-periscope at the repository root.
Outputs: Add the table scene and report the box clearances, mirror spacing and visible height at the wall.
Failure: Raise ValueError if a mirror misses its line or the three views would not differ.
Used by: tools/studio.py in an isolated copy of the lab.
"""

from math import isclose, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mirror(name, z, d, mirror_material):
    """Orient one planar mirror on the rising diagonal of the end square."""
    part = box(name, (0, 0, z), (d["mirror_length"], d["mirror_width"], d["mirror_thickness"]), mirror_material, 0.02)
    part.rotation_euler.y = -radians(d["tilt"])

    # Snap the reflective face to the guide-line centre and turn the two faces towards each other.
    normal = part.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    if z > d["rail_height"] / 2:
        normal = -normal
    part.location -= d["mirror_thickness"] / 2 * normal
    surface = part.location + d["mirror_thickness"] / 2 * normal
    return part, surface, normal


def _tape(part, normal, width: float, d: dict, tape) -> None:
    """Fold two strips from the back of a mirror onto the inner faces of the cardboard sides."""
    length = d["mirror_length"] - 0.6
    for side in (-1, 1):
        back = part.location - (d["mirror_thickness"] / 2 + 0.03) * normal
        strip = box("Tape on mirror back", back, (length, 0.9, 0.04), tape, 0.01)
        strip.location.y = side * (width / 2 - 0.45)
        strip.rotation_euler.y = part.rotation_euler.y
        flap = box("Tape on cardboard side", back - 0.45 * normal, (length - 1, 0.04, 0.9), tape, 0.01)
        flap.location.y = side * (width / 2 - 0.03)
        flap.rotation_euler.y = part.rotation_euler.y


def _check_views(d: dict, eye: Vector, lower: Vector, upper: Vector) -> None:
    """Compare the view past the box, through the mirrors and with paper over the top."""
    near, far = d["obstacle_x"] - d["obstacle_depth"] / 2, d["obstacle_x"] + d["obstacle_depth"] / 2
    half, wall, box_top = d["message_side"] / 2, d["message_x"], d["obstacle_height"]
    card = (d["message_z"] - half, d["message_z"] + half)
    direct = eye.z + (card[1] - eye.z) * (near - eye.x) / (wall - eye.x)
    if direct >= box_top:
        raise ValueError("The box must hide the whole arrow card from the unaided eye")
    print(f"Box top is {box_top - direct:.2f} cm above the highest direct sight line")

    # Unfold the two reflections, so the eye looks straight through a window as high as the side is deep.
    window = lower.x - eye.x + upper.z - lower.z
    reach = d["rail_depth"] / 2 * (window + wall) / window
    if not upper.z - reach <= card[0] < card[1] <= upper.z + reach:
        raise ValueError("The mirrors must show the whole arrow card")
    lowest = upper.z + (card[0] - upper.z) * (window + far) / (window + wall)
    if lowest <= box_top:
        raise ValueError("The sight line to the lower edge of the card must clear the box")
    print(f"Visible height at the wall: {2 * reach:.2f} cm for a card {d['message_side']} cm high")
    print(f"Lowest sight line clears the box by {lowest - box_top:.2f} cm")

    # The folded paper hangs over the top and must reach below the upper opening on both sides.
    flap = (d["hood_length"] - d["rail_depth"]) / 2
    if flap < d["rail_depth"] or d["hood_width"] < d["mirror_width"] + 1:
        raise ValueError("The paper must close the whole upper opening")
    print(f"Paper hangs {flap:.2f} cm over an opening {d['rail_depth']} cm high")


def assemble() -> None:
    """Check the view without the device, with both mirrors and with the top covered."""
    d = dimensions()
    height, depth, width = d["rail_height"], d["rail_depth"], d["mirror_width"]
    # The foil turns over the back of the same flat panel on all four sides.
    margin = (d["foil_side"] - max(width, d["mirror_length"])) / 2
    if margin < 1:
        raise ValueError("Leave at least 1 cm of foil on each edge for fastening")
    print(f"Foil margin on each edge: {margin:.2f} cm")
    kraft = material("Brown cardboard", (0.65, 0.35, 0.133), (7, 42, 42), 0.035)
    carton = material("Light cardboard", (0.74, 0.5, 0.27), (7, 42, 42), 0.03)
    tape = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    mirror_material = material("Acrylic mirror", (0.64, 0.8, 0.88), (14, 14, 14), 0, 0.18)
    mirror_material.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    lower, lower_point, lower_normal = _mirror("Lower mirror", depth / 2, d, mirror_material)
    upper, upper_point, upper_normal = _mirror("Upper mirror", height - depth / 2, d, mirror_material)
    rail_width = 0.25
    for side in (-1, 1):
        centre = (0, side * (width + rail_width) / 2, height / 2)
        box("Cardboard side", centre, (depth, rail_width, height), kraft, 0.035)
    _tape(lower, lower_normal, width, d, tape)
    _tape(upper, upper_normal, width, d, tape)
    eye = Vector((d["eye_x"], 0, lower_point.z))
    target = Vector((d["message_x"], 0, upper_point.z))
    if not isclose(d["obstacle_x"] - d["obstacle_depth"] / 2, depth / 2, abs_tol=1e-6):
        raise ValueError("The periscope must lean on the box")
    box(
        "Opaque box",
        (d["obstacle_x"], 0, d["obstacle_height"] / 2),
        (d["obstacle_depth"], 14, d["obstacle_height"]),
        carton,
        0.18,
    )
    box("Tape on box", (d["obstacle_x"], 0, d["obstacle_height"]), (d["obstacle_depth"], 1.6, 0.04), tape, 0.01)
    bpy.context.view_layer.update()
    drop = (lower_point - upper_point).normalized()
    light_path = (upper_point - target).normalized().reflect(upper_normal)
    view_path = drop.reflect(lower_normal)
    if not (light_path.dot(drop) > 0.99999 and view_path.dot((eye - lower_point).normalized()) > 0.99999):
        raise ValueError("Both mirror faces must redirect the same ray into the eye")
    for mirror in (lower, upper):
        vertices = [mirror.matrix_world @ v.co for v in mirror.data.vertices]
        x_span = max(v.x for v in vertices) - min(v.x for v in vertices)
        if not (isclose(x_span, depth, abs_tol=0.15) and isclose(mirror.dimensions.y, width, abs_tol=1e-5)):
            raise ValueError("Mirror edges must lie against both sides along the marked diagonal")
    print(f"Mirrors: {d['tilt']} degrees, {upper_point.z - lower_point.z:.2f} cm apart")
    _check_views(d, eye, lower_point, upper_point)

    # The wall closes the table, so the arrow card has a real surface to hang on.
    cream = material("White paper", (0.94, 0.93, 0.88), (24, 24, 24), 0.008)
    ink = material("Dark ink", (0.012, 0.05, 0.09), (22, 22, 22), 0.003)
    plaster = material("Blue plaster", (0.3, 0.46, 0.52), (3, 3, 3), 0.004)
    wall, middle = d["message_x"], d["message_z"]
    box("Wall behind arrow", (wall + 1, 30, 45), (2, 260, 95), plaster, 0.02)
    box("Arrow card", (wall - 0.04, 0, middle), (0.08, d["message_side"], d["message_side"]), cream, 0.01)
    box("Arrow shaft", (wall - 0.1, 1.3, middle), (0.03, 3, 1.6), ink, 0.003)
    mesh = bpy.data.meshes.new("Arrow head")
    face = wall - 0.115
    mesh.from_pydata([(face, 0, middle + 2.4), (face, -2.9, middle), (face, 0, middle - 2.4)], [], [(0, 1, 2)])
    tip = bpy.data.objects.new("Arrow head", mesh)
    bpy.context.collection.objects.link(tip)
    mesh.materials.append(ink)
    top = material("Pale tabletop", (0.55, 0.62, 0.6), (5, 18, 8), 0.021)
    box("Table", (wall - 125, 0, -0.7), (250, 250, 1.4), top, 0.14)
    light((-30, -36, 56), (8, 0, 9), 4200, 30)
    light((-24, 46, 58), (12, 0, 11), 2600, 26)
