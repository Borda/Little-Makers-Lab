"""Build the ghost box and locate the virtual image from the child's viewing positions.

Purpose: Check that the clear plastic hangs at its angle, reflects the white figure into the visible volume of the box
    and lets the child see it over the screen, while the screen hides the figure itself.
Scope: Read centimetres from out/geometry.json and model the box, dark card, clear plastic, tapes, screen and torch.
    Ideal planar reflection locates the image. Clarity, brightness and the grip of the tape need a family trial.
Usage: Run make model ghost-box or make render ghost-box at the repository root.
Outputs: Add the table scene and report the reflected image, the free tape length and the smallest clear margin.
Failure: Raise ValueError if the image leaves the box, a viewing ray is blocked or the torch beam meets the plastic.
Used by: tools/studio.py in an isolated copy of this lab.
"""

from math import cos, hypot, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

RIM = 0.24
OUTLINE = [
    (-0.5, 0.0),
    (-0.47, -0.2),
    (-0.38, -0.36),
    (-0.22, -0.43),
    (0.1, -0.46),
    (0.5, -0.5),
    (0.38, -0.32),
    (0.5, -0.16),
    (0.38, 0.0),
    (0.5, 0.16),
    (0.38, 0.32),
    (0.5, 0.5),
    (0.1, 0.46),
    (-0.22, 0.43),
    (-0.38, 0.36),
    (-0.47, 0.2),
]


def _clear() -> bpy.types.Material:
    """Show the box through the sheet and leave a faint gloss on its surface."""
    plastic = bpy.data.materials.new("Clear plastic")
    plastic.use_nodes = True
    tree = plastic.node_tree
    tree.nodes.remove(tree.nodes.get("Principled BSDF"))
    clear = tree.nodes.new("ShaderNodeBsdfTransparent")
    clear.inputs["Color"].default_value = (0.93, 0.97, 0.99, 1)
    gloss = tree.nodes.new("ShaderNodeBsdfGlossy")
    gloss.inputs["Roughness"].default_value = 0.05
    mix = tree.nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.08
    tree.links.new(clear.outputs[0], mix.inputs[1])
    tree.links.new(gloss.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    return plastic


def _figure(d: dict, white: bpy.types.Material, ink: bpy.types.Material) -> bpy.types.Object:
    """Lay a white paper ghost face up with its head towards the child."""
    verts = [(x * d["figure_length"], y * d["figure_width"], 0.1) for x, y in OUTLINE]
    mesh = bpy.data.meshes.new("White paper ghost")
    mesh.from_pydata(verts, [], [tuple(range(len(verts)))])
    mesh.update()
    shape = bpy.data.objects.new("White paper ghost", mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(white)
    for y in (-0.6, 0.6):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.01, location=(-1.2, y, 0.108))
        bpy.context.object.name = "Eye drawn on the ghost"
        bpy.context.object.data.materials.append(ink)
    return shape


def _torch(place: tuple, heading: float, body: bpy.types.Material, dark: bpy.types.Material, lens: bpy.types.Material):
    """Rest an unlit torch on the table, its lens end towards the heading."""
    along = Vector((cos(heading), sin(heading), 0))
    for name, start, length, radius, paint in (
        ("Torch plastic body", 0.0, 7.5, 1.35, body),
        ("Torch plastic head", 7.5, 2.4, 1.75, dark),
        ("Torch lens", 9.85, 0.12, 1.45, lens),
        ("Torch plastic end", -0.7, 0.7, 1.35, dark),
    ):
        middle = Vector((*place, 1.75)) + along * (start + length / 2)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=radius, depth=length, location=middle, rotation=(0, pi / 2, heading)
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(paint)
    switch = Vector((*place, 3.1)) + along * 5
    box("Torch plastic switch", tuple(switch), (1.3, 0.7, 0.3), lens, 0.1).rotation_euler.z = heading


def _strip(name: str, start: Vector, end: Vector, width: float, paint: bpy.types.Material) -> None:
    """Stretch a flat piece of tape between two points of the same depth."""
    middle, span = (start + end) / 2, end - start
    piece = box(name, tuple(middle), (span.length, width, 0.03), paint, 0)
    piece.rotation_euler = span.to_track_quat("X", "Z").to_euler()


def _check_views(d: dict, points: list[Vector], center: Vector, normal: Vector, tangent: Vector) -> None:
    """Trace the direct and the reflected view from the lowest and the highest eye position."""
    front, screen, height = d["box_front"], d["screen_x"], d["screen_height"]
    images = [point - 2 * (point - center).dot(normal) * normal for point in points]
    for image in images:
        if not (front < image.x < front + d["box_depth"] and 0 < image.z < d["box_height"]):
            raise ValueError("The reflection must lie inside the box")
    margins, hidden, seen = [], [], []
    for eye_height in (d["viewer_low"], d["viewer_high"]):
        eye = Vector((d["viewer_x"], 0, eye_height))
        for point, image in zip(points, images, strict=True):
            hidden.append(height - eye.lerp(point, (screen - eye.x) / (point.x - eye.x)).z)
            seen.append(eye.lerp(image, (screen - eye.x) / (image.x - eye.x)).z - height)
            ray = image - eye
            hit = eye + (center - eye).dot(normal) / ray.dot(normal) * ray - center
            margins.append(d["lid_size"] / 2 - RIM - max(abs(hit.dot(tangent)), abs(hit.y)))
    if min(hidden) <= 0 or min(seen) <= 0:
        raise ValueError("The screen must hide the paper ghost and clear the reflected view")
    if min(margins) <= 0:
        raise ValueError("A reflected ray misses the clear plastic")
    low, high = min(image.z for image in images), max(image.z for image in images)
    print(f"Reflection {min(image.x for image in images) - front:.2f} cm inside the box, {low:.2f}-{high:.2f} cm high")
    print(f"Eyes {d['viewer_low']}-{d['viewer_high']} cm high: paper hidden by {min(hidden):.2f} cm,")
    print(f"reflection {min(seen):.2f} cm above the screen, nearest clear margin {min(margins):.2f} cm")


def _check_beam(d: dict, points: list[Vector], center: Vector, normal: Vector) -> None:
    """Keep the hand-held torch and its beam below the clear plastic and off the screen."""
    lamp = Vector((d["torch_x"], d["torch_y"], d["torch_z"]))
    gaps = []
    for point in points:
        for step in range(51):
            spot = lamp.lerp(point, step / 50)
            if abs(spot.y) <= d["lid_size"] / 2:
                gaps.append((center - spot).dot(normal))
            if spot.x <= d["screen_x"]:
                raise ValueError("The screen stands in the way of the light")
    if min(gaps) <= 0:
        raise ValueError("The beam must reach the paper ghost below the plastic")
    print(f"Torch beam clears the plastic by {min(gaps):.2f} cm")


def assemble() -> None:
    """Hang the plastic in the box opening and check every line of sight."""
    d = dimensions()
    front, depth, width, height = d["box_front"], d["box_depth"], d["box_width"], d["box_height"]
    size, angle = d["lid_size"], radians(d["lid_tilt"])
    kraft = material("Shoebox cardboard", (0.62, 0.40, 0.21), (22, 38, 17), 0.03)
    dark = material("Dark blue card", (0.030, 0.055, 0.10), (22, 38, 17), 0.02)
    white = material("White paper", (0.93, 0.93, 0.90), (32, 32, 32), 0.008)
    rim = material("Clear plastic rim", (0.55, 0.76, 0.79), (11, 11, 11), 0.006, 0.3)
    tape = material("Yellow tape", (0.95, 0.62, 0.12), (19, 19, 19), 0.01)
    teal = material("Teal plastic", (0.02, 0.36, 0.36), (19, 19, 19), 0.018, 0.38)
    lens = material("Pale plastic", (0.95, 0.86, 0.60), (19, 19, 19), 0.01, 0.3)
    table = material("Pale tabletop", (0.62, 0.71, 0.74), (9, 19, 7), 0.02)
    board = 0.2
    middle = front + depth / 2
    for z in (-board / 2, height + board / 2):
        box("Shoebox board", (middle, 0, z), (depth, width + 2 * board, board), kraft, 0.03)
    for side in (-1, 1):
        box("Shoebox side", (middle, side * (width + board) / 2, height / 2), (depth, board, height), kraft, 0.03)
    box("Shoebox back", (front + depth + board / 2, 0, height / 2), (board, width + 2 * board, height), kraft, 0.03)
    wall, spare = min(height, d["card_width"]), max(0, d["card_width"] - height)
    box("Card on the back wall", (front + depth - 0.06, 0, wall / 2), (0.08, d["card_length"], wall), dark, 0)
    box("Card fold on the floor", (front + depth - spare / 2, 0, 0.05), (spare, d["card_length"], 0.08), dark, 0)
    cut = d["screen_height"] + d["screen_foot"]
    mat_width = d["card_width"] - cut
    box("Card under the ghost", (front - mat_width / 2, 0, 0.045), (mat_width, d["card_length"], 0.07), dark, 0)
    screen, foot = d["screen_x"], d["screen_foot"]
    box(
        "Card screen", (screen, 0, d["screen_height"] / 2 + 0.08), (0.08, d["card_length"], d["screen_height"]), dark, 0
    )
    box("Card screen foot", (screen - foot / 2, 0, 0.13), (foot, d["card_length"], 0.08), dark, 0)
    ghost = _figure(d, white, dark)
    _torch((-8.5, -25), radians(20), teal, dark, lens)

    tangent, normal = Vector((-cos(angle), 0, sin(angle))), Vector((sin(angle), 0, cos(angle)))
    hinge = Vector((front + d["hinge_inset"], 0, 0))
    center = hinge + tangent * size / 2
    across = Vector((0, 1, 0))
    sheet = box("Clear plastic", tuple(center), (size, size, 0.055), _clear(), 0)
    sheet.rotation_euler.y = angle
    for side in (-1, 1):
        for place, shape in (
            (center + side * (size - RIM) / 2 * across, (size, RIM, RIM)),
            (center + side * (size - RIM) / 2 * tangent, (RIM, size - 2 * RIM, RIM)),
        ):
            box("Clear plastic rim", tuple(place), shape, rim, 0.05).rotation_euler.y = angle
    top = hinge + tangent * size
    edge = Vector((front, 0, height + board))
    free = hypot(edge.x - top.x, edge.z - top.z)
    if abs(free - d["hanger_free"]) > 0.5:
        raise ValueError(f"The hanging tapes need {free:.2f} cm between the plastic and the box")
    lift = normal * 0.16
    for y in (-7.5, 7.5):
        shift = across * y
        _strip("Hanging tape", top + shift + lift, edge + shift + Vector((0, 0, 0.03)), 1.9, tape)
        _strip("Hanging tape end", top + shift + lift, top - tangent * 4 + shift + lift, 1.9, tape)
        _strip("Hanging tape end", edge + shift + Vector((0, 0, 0.03)), edge + shift + Vector((4, 0, 0.03)), 1.9, tape)
    _strip("Hinge tape", hinge + lift + tangent * 1.2, hinge + Vector((0.2, 0, 0.05)), 14, tape)
    bpy.context.view_layer.update()
    points = [ghost.matrix_world @ vertex.co for vertex in ghost.data.vertices]
    print(f"Hanging tapes {free:.2f} cm between the plastic and the box")
    _check_views(d, points, center, normal, tangent)
    _check_beam(d, points, center, normal)

    box("Table", (0, 0, -1.0), (230, 230, 1.6), table, 0.12)
    light((-40, -40, 50), (3, 0, 5), 5200, 30)
    light((20, -30, 50), (3, 0, 5), 3200, 30)
