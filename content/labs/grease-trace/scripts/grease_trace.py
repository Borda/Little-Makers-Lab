"""Arrange the three grease-spot samples on a folded piece of plain paper.

Purpose: Give the activity an editable opening model with clear sample positions and a paper crease.
Scope: Work in centimetres from the shared studio inputs. The open view shows the setup before pressing:
    seed at A, apple at B, and position C still empty because its water drop follows after the solids are gone.
    A spoon lies in front of the sheet and a cup of water waits beside it.
Usage: Run make model grease-trace or make lab grease-trace from the repository root.
Outputs: Add the paper halves, samples, position labels, spoon, cup of water and lighting to the current Blender scene.
Failure: Raise ValueError if the halves do not meet at the fold, if a sample or the drop
    position overhangs its area, or if a tool touches the sheet.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from geometry import box_bounds, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _oval(name, x, y, base, size, finish):
    """Place a smooth ellipsoid with its lowest point on the paper."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=(x, y, base + size[2] / 2))
    obj = bpy.context.object
    obj.name = name
    obj.scale = tuple(length / 2 for length in size)
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def _cup(centre, bottom, top, height, wall, finish):
    """Sweep a tapered cup with a closed base and an open rim around its upright axis."""
    sides = 64
    rings = [(bottom, 0), (top, height), (top - wall, height), (bottom - wall, wall)]
    vertices = [
        (centre[0] + r * cos(2 * pi * i / sides), centre[1] + r * sin(2 * pi * i / sides), z)
        for r, z in rings
        for i in range(sides)
    ]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for start in range(0, 3 * sides, sides):
        for i in range(sides):
            a, b = start + i, start + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    cup = mesh_object("Plastic cup", vertices, faces, finish)
    for face in cup.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return cup


def _spoon(centre, length, width, finish):
    """Bend one metal sheet into a hollow bowl on the left and a gently arched handle on the right."""
    bowl, rows, across = length * 0.34, 72, 12
    neck = bowl * 0.92
    vertices, faces = [], []
    for i in range(rows + 1):
        x = 0.01 + (length - 0.02) * i / rows
        round_part = width / 2 * sqrt(max(0, 1 - (2 * x / bowl - 1) ** 2)) if x < bowl else 0
        along = max(0, (x - neck) / (length - neck))
        half = max(round_part, (0.32 + 0.5 * along) * sqrt(min(1, (length - x) / 0.6)) if x > neck else 0.05)
        depth = 0.9 * (round_part / (width / 2)) ** 1.5
        rim = 0.95 + 0.9 * sin(pi * along) * (1 - along) - 0.85 * along
        for j in range(across + 1):
            s = 2 * j / across - 1
            vertices.append((centre[0] - length / 2 + x, centre[1] + half * s, rim - depth * (1 - s * s)))
    for i in range(rows):
        for j in range(across):
            a = i * (across + 1) + j
            faces.append((a, a + across + 1, a + across + 2, a + 1))
    spoon = mesh_object("Metal spoon", vertices, faces, finish)
    for face in spoon.data.polygons:
        face.use_smooth = True
    skin = spoon.modifiers.new("Sheet thickness", "SOLIDIFY")
    skin.thickness = 0.1
    skin.offset = 1
    return spoon


def assemble() -> None:
    """Check all three sample positions and align equal paper halves at the fold."""
    d = dimensions()
    width, length, paper_depth = d["width"], d["depth"] / 2, d["paper_thickness"]
    spacing = d["sample_spacing"]
    page = material("Plain paper", (0.89, 0.84, 0.7), (22, 30, 8), 0.002)
    graphite = material("Graphite labels", (0.12, 0.11, 0.1), (12, 12, 12), 0.002)
    kernel = material("Sunflower kernel", (0.64, 0.54, 0.34), (11, 28, 12), 0.006, 0.39)
    flesh = material("Apple flesh", (0.88, 0.81, 0.49), (11, 12, 10), 0.005, 0.35)
    peel = material("Red apple peel", (0.58, 0.041, 0.012), (5, 6, 8), 0.006, 0.31)
    plastic = material("Yellow plastic cup", (0.86, 0.50, 0.07), (4, 4, 4), 0.002, 0.3)
    water = material("Water", (0.22, 0.55, 0.72), (1, 1, 1), 0, 0.06)
    steel = material("Polished steel spoon", (0.62, 0.65, 0.68), (3, 3, 3), 0, 0.2)

    base = box("Lower paper half", (0, -length / 2, paper_depth / 2), (width, length, paper_depth), page, 0)
    # Tilt the upper half around the common crease without translating its inner edge.
    angle = 0.2
    flap = box(
        "Turned-back paper half",
        (0, length * cos(angle) / 2, paper_depth / 2 + length * sin(angle) / 2),
        (width, length, paper_depth),
        page,
        0,
    )
    flap.rotation_euler.x = angle

    y = -length * 0.56
    seed = _oval("Sunflower kernel", -spacing, y, paper_depth, d["seed"], kernel)
    seed.rotation_euler.z = -0.5
    apple_width, apple_depth, apple_height = d["apple"]
    apple = box("Cut apple", (0, y, paper_depth + apple_height / 2), d["apple"], flesh, 0.13)
    box("Red peel edge", (0, y - apple_depth / 2 + 0.06, paper_depth + 0.29), (0.78, 0.13, 0.50), peel, 0.06)
    cup_x, cup_y = d["cup_centre"]
    rim, floor, height = d["cup_rim_radius"], d["cup_base_radius"], d["cup_height"]
    cup = _cup((cup_x, cup_y), floor, rim, height, 0.15, plastic)
    level = 0.6
    surface = floor + (rim - floor) * level - 0.16
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=surface, depth=0.05, location=(cup_x, cup_y, height * level)
    )
    bpy.context.object.name = "Water in the cup"
    bpy.context.object.data.materials.append(water)
    spoon = _spoon((0, d["spoon_y"]), d["spoon_length"], d["spoon_width"], steel)

    for x, name in zip((-spacing, 0, spacing), "ABC", strict=True):
        label = bpy.data.curves.new(f"Position {name}", "FONT")
        label.body = name
        label.size = 1.2
        label.align_x = "CENTER"
        label.materials.append(graphite)
        mark = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(mark)
        mark.location = (x, y - 2.0, paper_depth + 0.003)

    bpy.context.view_layer.update()
    paper_x, paper_y, paper_z = box_bounds(base)
    crease = flap.matrix_world @ Vector((0, -length / 2, 0))
    if not (
        isclose(crease.y, paper_y[1], abs_tol=0.00001)
        and isclose(crease.z, paper_depth / 2, abs_tol=0.00001)
        and isclose(flap.dimensions.x, width, abs_tol=0.00001)
        and isclose(flap.dimensions.y, length, abs_tol=0.00001)
    ):
        raise ValueError("Both measured halves must meet at the crease")
    if min(apple_width, apple_depth) > 1:
        raise ValueError("The paper model expects a small piece of apple about one centimetre across")
    previous = paper_x[0]
    radius = d["drop_radius"]
    drop = [(spacing - radius, spacing + radius), (y - radius, y + radius), (paper_z[1], paper_z[1])]
    for (left, right), (near, far), (bottom, _) in (box_bounds(seed), box_bounds(apple), drop):
        if not (
            previous < left < right < paper_x[1]
            and paper_y[0] < near < far < paper_y[1]
            and isclose(bottom, paper_z[1], abs_tol=0.00001)
        ):
            raise ValueError("Each sample must rest in a separate space on the lower half")
        previous = right
    if mesh_bounds(cup)[0][0] <= paper_x[1] or mesh_bounds(spoon)[1][1] >= paper_y[0]:
        raise ValueError("The cup and the spoon must lie clear of the sheet")
    print(
        f"Paper measured {paper_x[1] - paper_x[0]:g} × {2 * (paper_y[1] - paper_y[0]):g} cm; sample centres {spacing:g} cm apart"
    )

    table = material("Slate blue table", (0.15, 0.26, 0.37), (6, 6, 7), 0.008)
    box("Tabletop", (0, 0, -0.5), (125, 125, 1), table, 0.08)
    light((-12, -9, 20), (0, 0, 0), 4300, 11)
    light((10, 7, 17), (0, 0, 0), 3000, 10)
