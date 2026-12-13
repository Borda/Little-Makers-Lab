"""Build the ghost box and locate the virtual image from a fixed viewing position.

Purpose: Check that the plate reflects the white figure into the visible volume of the dark box through an
    unobstructed view, while a folded baffle hides the figure itself.
Scope: Read centimetres from out/geometry.json and model the box, clear lid, baffle, paper silhouette and torch.
    Ideal planar reflection locates the image. Lid clarity, relative illumination and readability need a family trial.
Usage: Run make model ghost-box or make render ghost-box at the repository root.
Outputs: Add the table scene and report the reflected image bounds and the smallest clear-lid margin.
Failure: Raise ValueError if the image lies outside the box or a defined viewing ray is blocked or misses the lid.
Used by: tools/studio.py in an isolated copy of this lab.
"""

from math import cos, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _plastic() -> bpy.types.Material:
    """Combine the transmitted box view with a weak sharp reflection."""
    plastic = bpy.data.materials.new("Clear lid")
    plastic.use_nodes = True
    tree = plastic.node_tree
    tree.nodes.remove(tree.nodes.get("Principled BSDF"))
    clear = tree.nodes.new("ShaderNodeBsdfTransparent")
    clear.inputs["Color"].default_value = (0.97, 0.98, 1, 1)
    gloss = tree.nodes.new("ShaderNodeBsdfGlossy")
    gloss.inputs["Roughness"].default_value = 0.018
    mix = tree.nodes.new("ShaderNodeMixShader")
    # Use a fixed coefficient to make the illustrated reflection readable at print size.
    mix.inputs[0].default_value = 0.16
    tree.links.new(clear.outputs[0], mix.inputs[1])
    tree.links.new(gloss.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    return plastic


def _figure(d, white, ink):
    """Make a white paper ghost lying face up with its head towards the viewer."""
    profile = [
        (-0.49, -0.02),
        (-0.44, -0.28),
        (-0.27, -0.37),
        (-0.09, -0.38),
        (0.1, -0.47),
        (0.46, -0.5),
        (0.36, -0.23),
        (0.5, 0.03),
        (0.37, 0.22),
        (0.46, 0.5),
        (0.1, 0.47),
        (-0.09, 0.37),
        (-0.28, 0.37),
        (-0.44, 0.26),
    ]
    verts = [(x * d["figure_length"], y * d["figure_width"], 0.12) for x, y in profile]
    mesh = bpy.data.meshes.new("Cut paper outline")
    mesh.from_pydata(verts, [], [tuple(range(len(verts)))])
    mesh.update()
    shape = bpy.data.objects.new("White paper figure", mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(white)
    for y in (-0.47, 0.47):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=0.01, location=(-1.12, y, 0.128))
        bpy.context.object.name = "Eye drawn on figure"
        bpy.context.object.data.materials.append(ink)
    return shape


def _torch(body, rubber, gold) -> None:
    """Aim a model torch at the face-up figure from the side."""
    box("Torch", (0, -19.3, 2.0), (3.9, 10.1, 4), body, 0.7)
    for y in (-22.0, -21.2, -20.4, -19.6, -18.8):
        box("Grip", (0, y, 2), (3.95, 0.28, 3.93), rubber, 0.13)
    box("Switch", (0, -16.7, 4.06), (0.83, 1.2, 0.23), gold, 0.11)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.6, depth=0.07, location=(0, -14.23, 2), rotation=(radians(90), 0, 0))
    bpy.context.object.name = "Lens"
    bpy.context.object.data.materials.append(gold)
    bpy.ops.object.light_add(type="SPOT", location=(0, -14.17, 2))
    beam = bpy.context.object
    beam.rotation_euler = (Vector((0, 0, 0.12)) - beam.location).to_track_quat("-Z", "Y").to_euler()
    beam.data.energy = 29000
    beam.data.shadow_soft_size = 0.3
    beam.data.spot_size = radians(28)
    beam.data.spot_blend = 0.65


def assemble() -> None:
    """Fit the lid into the box opening and check rays through its clear zone."""
    d = dimensions()
    front, depth, width, height = d["box_front"], d["box_depth"], d["box_width"], d["box_height"]
    size, angle = d["lid_size"], radians(d["lid_tilt"])
    dark = material("Dark shoebox board", (0.026, 0.040, 0.068), (22, 38, 17), 0.034)
    rim = material("Light blue lid rim", (0.52, 0.72, 0.73), (11, 11, 11), 0.006, 0.31)
    white = material("White paper", (0.92, 0.92, 0.89), (32, 32, 32), 0.008)
    gold = material("Warm amber", (0.93, 0.56, 0.09), (19, 19, 19), 0.015)
    teal = material("Teal torch", (0.012, 0.26, 0.32), (19, 19, 19), 0.018, 0.38)
    table = material("Blueberry tabletop", (0.11, 0.20, 0.33), (9, 19, 7), 0.020)
    board = 0.2
    for z in (-board / 2, height + board / 2):
        box("Box board", (front + depth / 2, 0, z), (depth, width + 2 * board, board), dark, 0.035)
    for side in (-1, 1):
        box("Side", (front + depth / 2, side * (width + board) / 2, height / 2), (depth, board, height), dark, 0.035)
    box("Box back", (front + depth + board / 2, 0, height / 2), (board, width + 2 * board, height), dark, 0.035)
    baffle = box(
        "Folded card screen", (d["baffle_x"], 0, d["baffle_height"] / 2), (0.12, 12, d["baffle_height"]), dark, 0.015
    )
    box("Foot of baffle", (d["baffle_x"] - 0.7, 0, 0.055), (1.45, 12, 0.11), dark, 0.015)
    shape = _figure(d, white, dark)
    _torch(teal, dark, gold)

    tangent, normal = Vector((cos(angle), 0, -sin(angle))), Vector((sin(angle), 0, cos(angle)))
    across = Vector((0, 1, 0))
    center = Vector((0, 0, size * sin(angle) / 2))
    lid = box("Clear plastic lid", center, (size, size, 0.055), _plastic(), 0)
    lid.rotation_euler.y = angle
    edge = 0.24
    for side in (-1, 1):
        cross = box("Long lid rim", center + side * (size - edge) / 2 * across, (size, edge, edge), rim, 0.07)
        cross.rotation_euler.y = angle
        end = box(
            "Short lid rim", center + side * (size - edge) / 2 * tangent, (edge, size - 2 * edge, edge), rim, 0.07
        )
        end.rotation_euler.y = angle
    bpy.context.view_layer.update()
    plate = [lid.matrix_world @ vertex.co for vertex in lid.data.vertices]
    if not (front < max(p.x for p in plate) < front + depth and size < width and max(p.z for p in plate) < height):
        raise ValueError("The lid's lower edge must rest within the box and clear its sides")
    eye = Vector((d["viewer_x"], 0, center.z))
    images = []
    margins = []
    for vertex in shape.data.vertices:
        point = shape.matrix_world @ vertex.co
        # Mirror the object behind the plate, then intersect the eye-to-image ray with the plate.
        image = point - 2 * (point - center).dot(normal) * normal
        images.append(image)
        ray = image - eye
        fraction = (center - eye).dot(normal) / ray.dot(normal)
        intercept = eye + fraction * ray
        rel = intercept - center
        margins.append(size / 2 - edge - max(abs(rel.dot(tangent)), abs(rel.y)))
        direct_z = eye.lerp(point, (baffle.location.x - eye.x) / (point.x - eye.x)).z
        reflected_z = eye.lerp(intercept, (baffle.location.x - eye.x) / (intercept.x - eye.x)).z
        if not (0 < fraction < 1 and direct_z < baffle.dimensions.z < reflected_z):
            raise ValueError("The baffle must hide the real figure and clear the reflected view")
        if not (front < image.x < front + depth and 0 < image.z < height and abs(image.y) < width / 2):
            raise ValueError("The reflection must lie inside the dark box")
    if min(margins) <= 0:
        raise ValueError("A reflected ray misses the clear area of the lid")
    print(f"Virtual figure depth {min(p.x for p in images) - front:.2f} cm inside the box")
    print(f"Virtual outline height {max(p.z for p in images) - min(p.z for p in images):.2f} cm,")
    print(f"nearest clear-lid margin {min(margins):.2f} cm, direct view blocked at the baffle")

    box("Table", (0, 0, -0.86), (230, 230, 1.6), table, 0.12)
    light((-23, -29, 33), (3, 0, 7), 900, 31)
    light((17, 6, 43), (6, -3, 7), 1650, 29)
