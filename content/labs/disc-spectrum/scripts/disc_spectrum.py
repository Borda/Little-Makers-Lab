"""Stage an intact compact disc under diffuse light at three lift settings.

Purpose: Check how a tilted disc rests on the table and on a small support before illustrating the tabletop test.
Scope: Read centimetres from the lab geometry record and compare the underside positions in all three trials.
    The rainbow shader illustrates the visible bands. It does not calculate diffraction or predict observed colours.
Usage: Run make model disc-spectrum or make render disc-spectrum from the repository root.
Outputs: Populate the shared Blender scene with the disc, centre opening, support and diffuse studio lighting.
Failure: Raise ValueError before saving if a trial misses its support or the table, or if the lift cannot fit the disc.
Used by: Standalone lab, chapter and book builds through the shared studio.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _disc_material():
    """Give the silver face an illustrative sector of separated colours."""
    surface = material("Pressed CD face", (0.48, 0.55, 0.62), (42, 42, 42), 0.0007, 0.23)
    tree = surface.node_tree
    shader = tree.nodes["Principled BSDF"]
    shader.inputs["Metallic"].default_value = 0.54
    coords = tree.nodes.new("ShaderNodeTexCoord")
    separate = tree.nodes.new("ShaderNodeSeparateXYZ")
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    tree.links.new(coords.outputs["Generated"], separate.inputs[0])
    tree.links.new(separate.outputs["X"], ramp.inputs[0])
    stops = [
        (0.0, (0.48, 0.55, 0.68, 1)),
        (0.37, (0.72, 0.80, 0.95, 1)),
        (0.50, (0.38, 0.26, 0.86, 1)),
        (0.60, (0.06, 0.64, 0.92, 1)),
        (0.68, (0.09, 0.82, 0.49, 1)),
        (0.75, (0.98, 0.88, 0.15, 1)),
        (0.83, (0.95, 0.29, 0.13, 1)),
        (1.0, (0.62, 0.68, 0.73, 1)),
    ]
    ramp.color_ramp.elements[0].color = stops[0][1]
    ramp.color_ramp.elements[-1].color = stops[-1][1]
    for location, colour in stops[1:-1]:
        ramp.color_ramp.elements.new(location).color = colour
    tree.links.new(ramp.outputs[0], shader.inputs["Base Color"])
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


def assemble() -> None:
    """Check all lifts and illustrate the middle setting."""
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
    for height in (flat, high, middle):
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
            if height != middle:
                bpy.data.objects.remove(block, do_unlink=True)
        print(f"CD {2 * radius:g} cm, lift {height:g} cm, table contact {front:.5g} cm")
    desk = material("Deep peacock tabletop", (0.047, 0.18, 0.23), (7, 9, 15), 0.004)
    box("Table", (0, 0, -1), (100, 100, 2), desk, 0.07)
    light((-5, 6, 18), (0, 0, 0), 3600, 10)
    light((10, -5, 14), (0, 0, 0), 1700, 9)
