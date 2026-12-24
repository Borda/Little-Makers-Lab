"""Stage an intact compact disc under diffuse light at three lift settings.

Purpose: Check how a tilted disc rests on the table and on a small support before illustrating the tabletop test.
Scope: Read centimetres from the lab geometry record and compare the underside positions in all three trials.
    The rainbow shader illustrates the visible bands. It does not calculate diffraction or predict observed colours.
Usage: Run make model disc-spectrum or make render disc-spectrum from the repository root.
Outputs: Populate the shared Blender scene with the disc, centre opening, support and diffuse studio lighting.
Failure: Raise ValueError before saving if a trial misses its support or the table, or if the lift cannot fit the disc.
Used by: Standalone lab, chapter and book builds through the shared studio.
"""

from math import asin, atan2, cos, degrees, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _disc_material():
    """Give the silver face one illustrative wedge of colours, red by the hub and violet by the rim nearest the
    child."""
    surface = material("Pressed CD face", (0.48, 0.55, 0.62), (42, 42, 42), 0.0007, 0.18)
    tree = surface.node_tree
    shader = tree.nodes["Principled BSDF"]
    shader.inputs["Metallic"].default_value = 0.2
    # A bright room would wash the bands out, so the face reflects little of it.
    shader.inputs["Specular IOR Level"].default_value = 0.2
    coords = tree.nodes.new("ShaderNodeTexCoord")
    separate = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(coords.outputs["Object"], separate.inputs[0])

    def compute(operation, first, second):
        node = tree.nodes.new("ShaderNodeMath")
        node.operation = operation
        for socket, value in zip(node.inputs, (first, second), strict=False):
            if isinstance(value, (int, float)):
                socket.default_value = value
            else:
                tree.links.new(value, socket)
        return node.outputs[0]

    def ramp(source, stops):
        node = tree.nodes.new("ShaderNodeValToRGB")
        node.color_ramp.elements[0].position, node.color_ramp.elements[0].color = stops[0]
        node.color_ramp.elements[-1].position, node.color_ramp.elements[-1].color = stops[-1]
        for position, colour in stops[1:-1]:
            node.color_ramp.elements.new(position).color = colour
        tree.links.new(source, node.inputs[0])
        return node.outputs[0]

    x, y = separate.outputs["X"], separate.outputs["Y"]
    radius = compute("SQRT", compute("ADD", compute("MULTIPLY", x, x), compute("MULTIPLY", y, y)), 0)
    bands = ramp(
        compute("DIVIDE", radius, 6),
        [
            (0.36, (0.90, 0.12, 0.06, 1)),
            (0.50, (0.98, 0.30, 0.02, 1)),
            (0.61, (0.98, 0.72, 0.03, 1)),
            (0.72, (0.03, 0.60, 0.20, 1)),
            (0.84, (0.03, 0.36, 0.92, 1)),
            (0.97, (0.28, 0.10, 0.78, 1)),
        ],
    )
    silver, clear, rim = (0.34, 0.41, 0.49, 1), (0.72, 0.80, 0.84, 1), (0.16, 0.22, 0.28, 1)
    face = ramp(
        compute("DIVIDE", radius, 6),
        [(0.0, clear), (0.30, clear), (0.31, rim), (0.33, rim), (0.34, silver), (1.0, silver)],
    )
    angle = compute("ABSOLUTE", compute("ARCTAN2", y, x), 0)
    white, black = (1, 1, 1, 1), (0, 0, 0, 1)
    wedge = compute("MULTIPLY", ramp(angle, [(0.30, white), (0.44, black)]), compute("GREATER_THAN", radius, 2.1))
    mix = tree.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    tree.links.new(face, mix.inputs[6])
    tree.links.new(wedge, mix.inputs[0])
    tree.links.new(bands, mix.inputs[7])
    tree.links.new(mix.outputs[2], shader.inputs["Base Color"])
    return surface


def _disc(d):
    """Build the playable face, circular opening and both edge walls as a closed mesh."""
    segments = 128
    rings = [(d["disc_radius"], 0), (d["hole_radius"], 0)]
    rings += [(r, d["disc_thickness"]) for r, _ in rings]
    verts = [
        (radius * cos(2 * pi * index / segments), radius * sin(2 * pi * index / segments), z)
        for radius, z in rings
        for index in range(segments)
    ]
    faces = []
    for index in range(segments):
        i, j = index, (index + 1) % segments
        n = segments
        faces.extend(
            [
                (i, i + n, j + n, j),
                (i + 2 * n, j + 2 * n, j + 3 * n, i + 3 * n),
                (i, j, j + 2 * n, i + 2 * n),
                (i + n, i + 3 * n, j + 3 * n, j + n),
            ]
        )
    mesh = bpy.data.meshes.new("Compact disc")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    disc = bpy.data.objects.new("Compact disc", mesh)
    bpy.context.collection.objects.link(disc)
    disc.data.materials.append(_disc_material())
    return disc


def _glare_angle(disc, d) -> float:
    """Return the smallest angle between the eye and the mirrored lamp over the coloured face."""
    angles = []
    for x in (-5, -3, 3, 5):
        point = disc.matrix_world @ Vector((x, 0, d["disc_thickness"]))
        normal = disc.matrix_world.to_3x3() @ Vector((0, 0, 1))
        rays = [Vector((at[0], 0, at[1])) - point for at in (d["lamp_at"], d["eye_at"])]
        lamp, eye = (atan2(ray.x, ray.z) - atan2(normal.x, normal.z) for ray in rays)
        angles.append(degrees(eye + lamp))
    return min(angles)


def _ready_supports(d, card) -> None:
    """Stand both layered supports beside the disc, clear of its rim."""
    width, depth = d["support_width"], d["support_depth"]
    x = d["disc_radius"] + 1 + width / 2
    for height, y in zip(d["heights"][1:], (-depth / 2 - 0.6, depth / 2 + 0.6), strict=True):
        layers = round(height / 0.25)
        for layer in range(layers):
            z = (layer + 0.5) * height / layers
            box("Card layer", (x, y, z), (width, depth, height / layers - 0.02), card, 0.02)


def _arrow(d) -> None:
    """Lay the tape on the face with its drawn arrow pointing at the colour band."""
    length, width = d["tape"]
    x, top = d["arrow_at"], d["disc_thickness"]
    tip = -1.5
    if (x + width / 2) ** 2 + (tip - length) ** 2 > d["disc_radius"] ** 2:
        raise ValueError("The tape must fit on the disc")
    tape = material("Yellow paper tape", (0.95, 0.6, 0.12), (30, 30, 30), 0.001)
    ink = material("Marker ink", (0.01, 0.03, 0.06), (30, 30, 30), 0)
    box("Tape", (x, tip - length / 2, top + 0.01), (width, length, 0.02), tape, 0)
    box("Arrow shaft", (x, tip - length / 2, top + 0.025), (0.12, 1.5, 0.01), ink, 0)
    for side in (-1, 1):
        head = box("Arrow head", (x + side * 0.18, tip - 0.44, top + 0.025), (0.12, 0.6, 0.01), ink, 0)
        head.rotation_euler.z = side * pi / 5


def assemble() -> None:
    """Check all lifts and illustrate the flat start with both supports ready."""
    d = dimensions()
    disc = _disc(d)
    radius = d["disc_radius"]
    support_at = d["support_at"]
    width = d["support_width"]
    if not d["hole_radius"] < support_at < radius:
        raise ValueError("The support must meet the solid part of the disc")
    flat, middle, high = d["heights"]
    if not flat == 0 < middle < high < radius + support_at:
        raise ValueError("The three lifts must begin at zero and fit the disc")
    card = material("Stacked kraft support", (0.56, 0.28, 0.11), (7, 7, 47), 0.015)
    for height in (high, middle, flat):
        angle = asin(height / (radius + support_at))
        disc.rotation_euler.y = -angle
        disc.location.z = radius * sin(angle)
        bpy.context.view_layer.update()
        front = min((disc.matrix_world @ vertex.co).z for vertex in disc.data.vertices)
        contact = disc.matrix_world @ Vector((support_at, 0, 0))
        if not isclose(front, 0, abs_tol=1e-5) or not isclose(contact.z, height, abs_tol=1e-5):
            raise ValueError(f"Disc misses the table or the {height:g} cm lift")
        if height:
            block = box(
                "Card stack",
                (contact.x + width / 2, 0, height / 2),
                (width, d["support_depth"], height),
                card,
                0,
            )
            corners = [block.matrix_world @ Vector(v) for v in block.bound_box]
            if not isclose(min(v.x for v in corners), contact.x, abs_tol=1e-5) or not isclose(
                max(v.z for v in corners), contact.z, abs_tol=1e-5
            ):
                raise ValueError("Card must meet the tilted underside at its inner edge")
            bpy.data.objects.remove(block, do_unlink=True)
        glare = _glare_angle(disc, d)
        if glare < d["glare_margin"]:
            raise ValueError(f"The lamp mirrors into the eye at the {height:g} cm lift")
        print(
            f"CD {2 * radius:g} cm, lift {height:g} cm, table contact {front:.5g} cm, eye {glare:.0f} degrees off the glare"
        )
    _ready_supports(d, card)
    _arrow(d)
    desk = material("Deep peacock tabletop", (0.047, 0.18, 0.23), (7, 9, 15), 0.004)
    box("Table", (0, 0, -1), (100, 100, 2), desk, 0.07)
    light((-5, 6, 18), (0, 0, 0), 3600, 10)
    light((10, -5, 14), (0, 0, 0), 1700, 9)
