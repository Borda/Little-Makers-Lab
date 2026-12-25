"""Build the ghost box and locate the virtual image from the child's viewing positions.

Purpose: Check that two slotted side panels hold the clear plastic at its angle inside the box, that the plastic
    reflects the white figure into the box and that the child sees it over the screen, which hides the figure itself.
Scope: Read centimetres from out/geometry.json and model the box, dark card, panels, clear plastic, screen and torch.
    Ideal planar reflection locates the image. Clarity, brightness and the grip of the slits need a family trial.
Usage: Run make model ghost-box or make render ghost-box at the repository root.
Outputs: Add the table scene and report the fit of the plastic, the reflected image and the smallest clear margin.
Failure: Raise ValueError if the image leaves the box, a viewing ray is blocked or the torch beam meets the plastic.
Used by: tools/studio.py in an isolated copy of this lab.
"""

from math import cos, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

RIM = 0.12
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


def _panel(d: dict, side: int, card: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Stand a square panel with a slit along its diagonal and fold its two flaps away from the middle."""
    size, thick, half = d["panel_size"], d["panel_thickness"], d["slit_width"] / sqrt(2)
    corner, stop = d["corner_x"], d["slit_stop"] / sqrt(2)
    outline = [
        (corner, 0),
        (corner - size, 0),
        (corner - size, size - half),
        (corner - stop, stop - half),
        (corner - stop, stop + half),
        (corner - size + half, size),
        (corner, size),
    ]
    inner = side * d["panel_gap"] / 2
    count = len(outline)
    verts = [(x, y, z + 0.1) for y in (inner, inner + side * thick) for x, z in outline]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    mesh = bpy.data.meshes.new("Side panel cardboard")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    panel = bpy.data.objects.new("Side panel cardboard", mesh)
    bpy.context.collection.objects.link(panel)
    mesh.materials.append(card)
    flap, y = d["panel_flap"], inner + side * d["panel_flap"] / 2
    box("Floor flap", (corner - size / 2, y, 0.1 + thick / 2), (size, flap, thick), card, 0)
    box("Back flap", (corner - thick / 2, y, 0.1 + size / 2), (thick, flap, size), card, 0)
    end = inner + side * flap
    box("Tape on floor flap", (corner - size / 2, end, 0.1 + thick), (size - 2, 1.9, 0.04), tape, 0)
    box("Tape on back flap", (corner - thick - 0.02, end, size / 2 + 1), (0.04, 1.9, size - 3), tape, 0)


def _check_panels(d: dict) -> None:
    """Prove that the panels fit the box and that the slits carry the plastic at 45 degrees."""
    size, spare = d["panel_size"], d["box_front"] + d["box_depth"] - d["corner_x"]
    if not 0 < spare < 0.3 or d["corner_x"] - size < d["box_front"]:
        raise ValueError("The panels must reach the back wall and stay inside the box")
    out = (d["lid_size"] - d["panel_gap"]) / 2 - d["panel_thickness"]
    if out < 0.2 or d["slit_width"] <= RIM:
        raise ValueError("The plastic must slide through both slits and stick out of them")
    if d["panel_gap"] / 2 + d["panel_flap"] > d["box_width"] / 2:
        raise ValueError("The flaps must fit between the side walls")
    held = size * sqrt(2) - d["slit_stop"]
    if held <= d["lid_size"] / 2:
        raise ValueError("The slits must carry the plastic beyond its middle")
    if not isclose(d["lid_tilt"], 45):
        raise ValueError("The diagonal of a square panel sets 45 degrees")
    top = (d["slit_stop"] + d["lid_size"]) / sqrt(2)
    if top > d["box_height"] - 1:
        raise ValueError("The plastic must pass below the top of the box")
    print(f"Slits hold {held:.2f} of {d['lid_size']} cm, plastic sticks out {out:.2f} cm beside each panel")
    print(f"Plastic reaches {top - d['corner_x'] + d['box_front']:.2f} cm out of the box and {top:.2f} cm high")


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
            margins.append(d["lid_size"] / 2 - RIM - abs(hit.dot(tangent)))
            margins.append(d["panel_gap"] / 2 - abs(hit.y))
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
        lip = lamp.lerp(point, (d["screen_x"] - lamp.x) / (point.x - lamp.x))
        side = lamp.lerp(point, (-d["panel_gap"] / 2 - lamp.y) / (point.y - lamp.y))
        if lip.z <= d["screen_height"]:
            raise ValueError("The screen stands in the way of the light")
        if side.x >= d["corner_x"] - d["panel_size"]:
            raise ValueError("A side panel stands in the way of the light")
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
    back, half = front + depth, d["card_width"] / 2
    box("Card on the back wall", (back - 0.05, 0, half / 2), (0.06, d["card_length"], half), dark, 0)
    box("Card on the floor", (back - half / 2, 0, 0.05), (half, d["card_length"], 0.07), dark, 0)
    rest = d["card_width"] - d["screen_height"] - d["screen_foot"]
    if half + rest < height:
        raise ValueError("The rest of the second card must darken the wall up to the top")
    box("Card above it", (back - 0.02, 0, height - rest / 2), (0.03, d["card_length"], rest), dark, 0)
    screen, foot = d["screen_x"], d["screen_foot"]
    if not isclose(screen, front, abs_tol=0.1):
        raise ValueError("The screen must stand in the opening of the box")
    box(
        "Card screen", (screen, 0, d["screen_height"] / 2 + 0.08), (0.08, d["card_length"], d["screen_height"]), dark, 0
    )
    box("Card screen foot", (screen + foot / 2, 0, 0.13), (foot, d["card_length"], 0.08), dark, 0)
    ghost = _figure(d, white, dark)
    _torch((-8.5, -25), radians(20), teal, dark, lens)

    tangent, normal = Vector((-cos(angle), 0, sin(angle))), Vector((sin(angle), 0, cos(angle)))
    corner = Vector((d["corner_x"], 0, 0.1))
    center = corner + tangent * (d["slit_stop"] + size / 2)
    across = Vector((0, 1, 0))
    sheet = box("Clear plastic", tuple(center), (size, size, 0.08), _clear(), 0)
    sheet.rotation_euler.y = angle
    for side in (-1, 1):
        for place, shape in (
            (center + side * (size - RIM) / 2 * across, (size, RIM, RIM)),
            (center + side * (size - RIM) / 2 * tangent, (RIM, size - 2 * RIM, RIM)),
        ):
            box("Clear plastic edge", tuple(place), shape, rim, 0.03).rotation_euler.y = angle
        _panel(d, side, kraft, tape)
    _check_panels(d)
    bpy.context.view_layer.update()
    points = [ghost.matrix_world @ vertex.co for vertex in ghost.data.vertices]
    moved = [point + Vector((d["challenge_shift"], 0, 0)) for point in points]
    for label, place in (("Start", points), ("Figure 2 cm further in", moved)):
        print(label)
        _check_views(d, place, center, normal, tangent)
        _check_beam(d, place, center, normal)

    box("Table", (0, 0, -1.0), (230, 230, 1.6), table, 0.12)
    light((-40, -40, 50), (3, 0, 5), 5200, 30)
    light((20, -30, 50), (3, 0, 5), 3200, 30)
