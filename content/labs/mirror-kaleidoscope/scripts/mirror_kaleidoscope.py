"""Build a triangular mirrored tube with a sealed colour pouch and card viewer.

Purpose: Check the assembled kaleidoscope and provide an editable opening view.
Scope: Centimetre measurements come from out/geometry.json. The mirror walls have finite thickness. The static scene checks fit, orientation and clearance without measuring reflection counts or predicting how the pieces tumble.
Usage: Run make model mirror-kaleidoscope or make render mirror-kaleidoscope at the repository root.
Outputs: Link the tube, viewer, pouch, coloured pieces and studio props into the Blender scene.
Failure: Dimensions that leave gaps, obscure the viewing hole or exceed the chamber raise errors before the scene is saved.
Used by: The shared Blender studio and standalone kaleidoscope PDF builds.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _shell(name, start, end, outer, inner, finish, lining):
    """Join end rings into a closed shell, with a separate material for the visible lining."""
    count = len(outer)
    vertices = [(x, y, z) for x in (start, end) for ring in (outer, inner) for y, z in ring]
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, j + 2 * count, i + 2 * count),
                (i + count, i + 3 * count, j + 3 * count, j + count),
                (i, i + count, j + count, j),
                (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    obj.data.materials.append(lining)
    for index in range(1, len(faces), 4):
        mesh.polygons[index].material_index = 1
    return obj


def assemble() -> None:
    """Fit the mirror faces, pupil aperture and colour pouch on one tube axis."""
    d = dimensions()
    half = d["length"] / 2
    side, wall = d["side"], d["wall"]
    radius = side / sqrt(3)
    axis = radius / 2 + wall
    angles = [pi / 2 + i * pi * 2 / 3 for i in range(3)]
    inner = [(radius * cos(a), axis + radius * sin(a)) for a in angles]
    outer = [((radius + 2 * wall) * cos(a), axis + (radius + 2 * wall) * sin(a)) for a in angles]
    card = material("Indigo dyed card", (0.25, 0.085, 0.46), (5, 5, 11), 0.015)
    mirror = material("Smooth mirrored foil", (0.86, 0.91, 0.95), (4, 4, 4), 0, 0.045)
    mirror.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    tube = _shell("Folded triangular tube", -half, half, outer, inner, card, mirror)

    # Rays from the centre meet the three straight cap edges. The inner ring leaves the eyehole open.
    directions = [pi / 2 + i * pi / 30 for i in range(60)]
    cap_edge = []
    hole = []
    for a in directions:
        distance = (radius / 2 + wall) / max(cos(a - b - pi / 3) for b in angles)
        cap_edge.append((distance * cos(a), axis + distance * sin(a)))
        hole.append((d["hole"] * cos(a) / 2, axis + d["hole"] * sin(a) / 2))
    cap = _shell("Card viewer cap", half, half + d["cap"], cap_edge, hole, card, card)

    clear = material("Clear food bag", (0.94, 0.98, 1), (12, 12, 12), 0, 0.15)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.46
    pouch_width = 2 * max(y for y, _ in outer) + 0.10
    pouch_height = max(z for _, z in outer) + 0.10
    # Leave a rim for fixing the sealed bag beyond the opening, clear of the mirror faces.
    pouch = [
        box("Sealed clear pouch face", (end - 0.005, 0, pouch_height / 2), (0.01, pouch_width, pouch_height), clear, 0)
        for end in (-half, -half - d["pouch"])
    ]
    pieces = []
    for name, y, colour in (
        ("Red", -0.5, (0.85, 0.02, 0.035)),
        ("Amber", 0, (0.92, 0.45, 0.015)),
        ("Blue", 0.46, (0.02, 0.38, 0.9)),
    ):
        chip = material(f"{name} translucent scrap", colour, (5, 5, 5), 0, 0.2)
        if name == "Red":
            mesh = bpy.data.meshes.new("Red triangle")
            x, size = -half - d["pouch"] / 2, d["piece"]
            mesh.from_pydata([(x, y, wall), (x, y + size, wall), (x, y + size / 3, wall + size)], [], [(0, 1, 2)])
            piece = bpy.data.objects.new("Red triangle", mesh)
            bpy.context.collection.objects.link(piece)
            piece.data.materials.append(chip)
        else:
            piece = box(
                f"{name} scrap",
                (-half - d["pouch"] / 2, y, wall + d["piece"] / 2),
                (0.025, d["piece"], d["piece"]),
                chip,
                0.014,
            )

        pieces.append(piece)

    body = [v.co for v in tube.data.vertices]
    if not isclose(max(v.x for v in body) - min(v.x for v in body), d["length"], abs_tol=0.00001):
        raise ValueError("Tube does not match the length of the card strips")
    if min(pouch[0].dimensions.y - 2 * max(v.y for v in body), pouch[0].dimensions.z - max(v.z for v in body)) <= 0:
        raise ValueError("Pouch must cover the entire optical opening")
    pocket_min = pouch[1].location.x + pouch[1].dimensions.x / 2
    pocket_max = pouch[0].location.x - pouch[0].dimensions.x / 2
    if any(not pocket_min < (part.matrix_world @ v.co).x < pocket_max for part in pieces for v in part.data.vertices):
        raise ValueError("Coloured pieces lie outside the sealed pocket")
    mirror_edges = body[3:6]
    widths = [(a - b).length for a, b in zip(mirror_edges, mirror_edges[1:] + mirror_edges[:1])]
    if any(not isclose(width, side, abs_tol=0.00001) for width in widths):
        raise ValueError(f"Mirror widths differ from the equilateral template: {widths}")
    aperture = cap.data.vertices[60:120]
    if not isclose(max(v.co.y for v in aperture) - min(v.co.y for v in aperture), d["hole"], abs_tol=0.00001):
        raise ValueError("Eyehole does not match the card aperture")
    # Rotating the complete assembly keeps the eyehole on the centreline at every trial pose.
    axis_point = Vector((half, 0, axis))
    pupil = sum((v.co for v in aperture), Vector((0, 0, 0))) / len(aperture)
    for rotation in d["rotations"]:
        turn = Matrix.Rotation(rotation * pi / 180, 3, "X")
        if (turn @ (pupil - axis_point)).length > 0.00001:
            raise ValueError(f"Eyehole leaves the centreline at {rotation} degrees")
    if d["hole"] >= radius or d["piece"] >= radius / 2 or d["pouch"] <= 0.025:
        raise ValueError("Viewing aperture or pouch pieces exceed the available space")
    print(
        f"Kaleidoscope fit: {2 * half:g} cm tube, {side:g} cm mirror faces, {d['hole']:g} cm pupil, turns {d['rotations']}"
    )

    background = material("Light oatmeal worktop", (0.66, 0.56, 0.46), (5, 9, 15), 0.008)
    box("Table", (0, 0, -0.3), (65, 55, 0.6), background, 0)
    for position, power, size in [((-8, -8, 15), 3700, 11), ((7, 9, 10), 1700, 9)]:
        light(position, (0, 0, 1), power, size)
