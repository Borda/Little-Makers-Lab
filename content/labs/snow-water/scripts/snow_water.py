"""Build the six alignment-matched cups and example crushed-ice fills for the snow-water test.

Purpose: Check that the loose and packed samples start at the same depth in an equal-volume comparison.
Scope: Make straight transparent cups on a tray, place visible fill marks and show two illustrative ice packings
    for each of three pairs. The modelled air gaps are schematic.
Usage: Run make model snow-water or make render snow-water from the repository root.
Outputs: Add editable cup shells, tape marks and ice meshes to the local Blender scene.
Failure: Raise a fit error if a cup leaves the tray, neighbouring cups overlap, or any fill crosses the cup or mark.
Used by: The shared studio for the snow-water activity. Meltwater depth and packing depend on the physical ice.
"""

from math import asin, cos, hypot, isclose, pi, sin
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cup(x, y, d, plastic):
    """Turn a straight-walled, open cup with a separate solid floor and an even inner diameter."""
    r, wall, h, floor = (d[key] for key in ("cup_outer_radius", "cup_wall", "cup_height", "cup_floor"))
    rings = [
        (r - 0.17, 0),
        (r, 0.14),
        (r, h - 0.05),
        (r + 0.07, h - 0.035),
        (r + 0.07, h),
        (r - wall, h),
        (r - wall, floor),
    ]
    segments = 48
    vertices = [
        (x + radius * cos(2 * pi * i / segments), y + radius * sin(2 * pi * i / segments), z)
        for radius, z in rings
        for i in range(segments)
    ]
    faces = [tuple(reversed(range(segments)))]
    for lathe_ring in range(len(rings) - 1):
        for i in range(segments):
            a = lathe_ring * segments + i
            b = lathe_ring * segments + (i + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    faces.append(tuple(range((len(rings) - 1) * segments, len(rings) * segments)))
    mesh = bpy.data.meshes.new("Straight-walled cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Clear measuring cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(plastic)
    for face in mesh.polygons[1:-1]:
        face.use_smooth = True
    return cup


def _tape(x, y, top, d, paper):
    """Wrap one strip of paper tape around the front of a cup with its upper edge at the fill mark."""
    chord, height = d["tape"]
    r = d["cup_outer_radius"] + 0.03
    half, steps = asin(chord / 2 / r), 16
    angles = [-pi / 2 - half + 2 * half * i / steps for i in range(steps + 1)]
    vertices = [(x + r * cos(a), y + r * sin(a), z) for z in (top - height, top) for a in angles]
    faces = [(i, i + 1, i + steps + 2, i + steps + 1) for i in range(steps)]
    mesh = bpy.data.meshes.new("Tape strip")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new("Tape at initial fill", mesh)
    bpy.context.collection.objects.link(strip)
    mesh.materials.append(paper)
    return strip


def _ice(x, y, d, packed, shades, rng):
    """Fill the same volume with either coarse gaps or more closely spaced small pieces."""
    vertices, faces = [], []
    floor, fill = d["cup_floor"], d["fill"]
    inner = d["cup_outer_radius"] - d["cup_wall"]
    pitch = 0.73 if packed else 0.99
    piece = 0.45 if packed else 0.52
    levels = 4 if packed else 3
    for layer in range(levels):
        bottom = floor + layer * fill / levels
        peak = floor + (layer + 1) * fill / levels
        for row in range(-2, 3):
            for column in range(-2, 3):
                px = (column + (layer % 2 - 0.5) * 0.34) * pitch + rng.uniform(-0.09, 0.09)
                py = row * pitch + rng.uniform(-0.09, 0.09)
                if hypot(px, py) + piece > inner - 0.02:
                    continue
                angle = rng.uniform(0, 2 * pi)
                n = len(vertices)
                near_top = peak - rng.uniform(0.08, 0.16)
                vertices.append((x + px, y + py, bottom))
                for i in range(5):
                    a = angle + 2 * pi * i / 5
                    radius = piece * rng.uniform(0.75, 1)
                    vertices.append(
                        (x + px + radius * cos(a), y + py + radius * sin(a), near_top - rng.uniform(0.24, 0.42))
                    )
                vertices.append((x + px + rng.uniform(-0.08, 0.08), y + py + rng.uniform(-0.08, 0.08), peak))
                for i in range(5):
                    a, b = n + 1 + i, n + 1 + (i + 1) % 5
                    faces.extend(((n, b, a), (a, b, n + 6)))
    mesh = bpy.data.meshes.new("Faceted water ice")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ice = bpy.data.objects.new("Packed ice" if packed else "Loose ice", mesh)
    bpy.context.collection.objects.link(ice)
    for shade in shades:
        mesh.materials.append(shade)
    for face in mesh.polygons:
        face.material_index = rng.randrange(len(shades))
    return ice


def assemble() -> None:
    """Check all six fill meshes against their cup interiors and tape marks."""
    d = dimensions()
    tray_x, tray_y, lip = d["tray"]
    plastic = material("Clear reusable cup", (0.78, 0.91, 0.94), (15, 15, 15), 0.002, 0.15)
    nodes = plastic.node_tree.nodes
    links = plastic.node_tree.links
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.7
    links.new(nodes.get("Principled BSDF").outputs[0], mix.inputs[1])
    links.new(transparent.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])
    ice = [
        material(name, color, (8, 8, 8), 0.017, 0.28)
        for name, color in (
            ("Dark glacial facets", (0.34, 0.59, 0.72)),
            ("Light glacial facets", (0.64, 0.83, 0.9)),
            ("White ice", (0.87, 0.94, 0.99)),
        )
    ]
    tape = material("Yellow paper tape", (0.95, 0.6, 0.14), (10, 10, 10), 0.007)
    enamel = material("Navy enamel tray", (0.035, 0.15, 0.25), (2, 2, 2), 0.006, 0.36)
    table = material("Warm tabletop", (0.72, 0.58, 0.41), (0.25, 3, 5), 0.024)
    tray = box("Tray floor", (0, 0, -0.25), (tray_x, tray_y, 0.5), enamel, 0.2)
    for side in (-1, 1):
        box("Tray side", (0, side * (tray_y / 2 - 0.26), lip / 2), (tray_x, 0.52, lip), enamel, 0.19)
        box("Tray end", (side * (tray_x / 2 - 0.26), 0, lip / 2), (0.52, tray_y - 1.04, lip), enamel, 0.19)
    box("Table", (0, 0, -1), (160, 160, 1), table, 0)
    rng = Random(23)
    radius = d["cup_outer_radius"]
    tolerance = 0.0001
    centres: list[tuple[float, float]] = []
    for y in d["row_y"]:
        for side in (-1, 1):
            x = side * d["pair_half_gap"]
            cup = _cup(x, y, d, plastic)
            fill = _ice(x, y, d, side > 0, ice, rng)
            mark_height = d["cup_floor"] + d["fill"]
            mark = _tape(x, y, mark_height, d, tape)
            bpy.context.view_layer.update()
            cup_z = [float((cup.matrix_world @ vertex.co).z) for vertex in cup.data.vertices]
            fill_z = [float((fill.matrix_world @ vertex.co).z) for vertex in fill.data.vertices]
            if not isclose(
                min(cup_z), max((tray.matrix_world @ Vector(v)).z for v in tray.bound_box), abs_tol=tolerance
            ):
                raise ValueError("The cup feet must rest on the tray")
            if not (abs(x) + radius + 0.07 < tray_x / 2 - 0.52 and abs(y) + radius + 0.07 < tray_y / 2 - 0.52):
                raise ValueError("A cup crosses the tray rim")
            if any(hypot(x - old_x, y - old_y) < 2 * (radius + 0.07) for old_x, old_y in centres):
                raise ValueError("Two cups overlap")
            centres.append((x, y))
            mark_top = max((mark.matrix_world @ Vector(v)).z for v in mark.bound_box)
            if not d["cup_floor"] < mark_top < max(cup_z):
                raise ValueError("The fill mark must be between the inside floor and the cup rim")
            if not isclose(min(fill_z), d["cup_floor"], abs_tol=tolerance) or not isclose(
                max(fill_z), mark_top, abs_tol=tolerance
            ):
                raise ValueError("The ice must reach from the inner floor to the mark")
            if any(hypot(v.co.x - x, v.co.y - y) >= radius - d["cup_wall"] for v in fill.data.vertices):
                raise ValueError("Ice protrudes through the cup wall")
            print(f"Cup ({x:.1f}, {y:.1f}) cm: ice depth {max(fill_z) - min(fill_z):.2f} cm to tape")
    light((-20, -23, 39), (0, 0, 2), 4200, 24)
    light((19, 20, 33), (0, 0, 1), 3000, 15)
