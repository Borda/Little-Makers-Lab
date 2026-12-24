"""Assemble the three cups used to compare salt saturation.

Purpose: Give the illustrated opening the same unequal water volumes shown in the card.
Scope: Read centimetres and millilitres from out/geometry.json in the isolated lab directory. The cups have
    equal straight sides and the water surfaces are flat. The scene represents the setup before salt is added,
    with the dark paper, the bowl of salt and the level half-teaspoon measure at their real sizes.
Usage: Run make model salt-saturation or make render salt-saturation from the project root.
Outputs: Add the cups, water, paper, salt, measure, table and lights to the shared studio and print the verified fill data.
Failure: Raise ValueError if mesh volumes, seating or separation disagree with the experiment dimensions.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from itertools import pairwise
from math import asin, cos, isclose, pi, sin, tau

import bmesh
import bpy
from liquids import clear_wall, liquid
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _cup(radius, wall, height, base, x, plastic):
    """Turn a straight-sided cup profile into an open, closed-surface mesh."""
    segments = 96
    outer = radius + wall
    rings = [(outer, 0), (outer, height), (radius, height), (radius, base)]
    angles = [tau * index / segments for index in range(segments)]
    vertices = [(r * cos(angle), r * sin(angle), z) for r, z in rings for angle in angles]
    faces = [tuple(reversed(range(segments))), tuple(range(3 * segments, 4 * segments))]
    for start in range(0, 3 * segments, segments):
        for index in range(segments):
            a = start + index
            b = start + (index + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    mesh = bpy.data.meshes.new("Straight-sided clear cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.location.x = x
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def _measure(cup, fill, target_volume):
    """Measure the water solid and confirm that it fits flush inside the cup."""
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    lowest_ring = [vertex for vertex in cup.data.vertices if isclose(vertex.co.z, floor, abs_tol=0.00001)]
    radius = max(vertex.co.xy.length for vertex in lowest_ring)
    bottom = fill.location.z - fill.dimensions.z / 2
    headroom = cup.dimensions.z - bottom - fill.dimensions.z
    if not (isclose(bottom, floor, abs_tol=0.00001) and headroom > 0):
        raise ValueError("Water must sit on the inner floor and below the rim")
    if not isclose(fill.dimensions.x / 2, radius, abs_tol=0.00001):
        raise ValueError("Water must meet the side of the cup")
    mesh = bmesh.new()
    mesh.from_mesh(fill.data)
    volume = mesh.calc_volume()
    mesh.free()
    # The 96-sided mesh approximates a round cylinder to within 0.05 ml.
    if not isclose(volume, target_volume, abs_tol=0.05):
        raise ValueError(f"Water measures {volume:.3f} ml, expected {target_volume} ml")
    print(
        f"{target_volume:g} ml cup: mesh {volume:.3f} ml, depth {fill.dimensions.z:.3f} cm, rim gap {headroom:.3f} cm"
    )


def _turned(name, profile, position, finish):
    """Spin a closed radius and height profile around the vertical axis."""
    segments = 72
    vertices = [
        (r * cos(tau * index / segments), r * sin(tau * index / segments), z)
        for r, z in profile
        for index in range(segments)
    ]
    faces = [tuple(reversed(range(segments))), tuple(range(len(vertices) - segments, len(vertices)))]
    for start in range(0, len(vertices) - segments, segments):
        for index in range(segments):
            a, b = start + index, start + (index + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = position
    return part


def _salt_and_measure(data, left_edge):
    """Stand the salt bowl beside the paper and lay the level measure in front of it."""
    radius, height = data["salt_bowl"]["radius"], data["salt_bowl"]["height"]
    x = left_edge + radius
    teal = material("Teal ceramic bowl", (0.03, 0.36, 0.34), (1, 1, 1), 0)
    salt = material("Fine salt", (0.95, 0.95, 0.93), (16, 16, 16), 0.004, 0.6)
    outer = [(radius * (0.5 + 0.5 * sin(pi / 2 * i / 12)), height * (1 - cos(pi / 2 * i / 12))) for i in range(13)]
    inner = [(r - 0.25, max(z, 0.3)) for r, z in reversed(outer)]
    _turned("Salt bowl", outer + inner, (x, 2.6, 0), teal)
    level = height - 0.55
    _turned("Salt", [(radius * 0.8, 0.8), (radius * 0.9, level), (radius * 0.4, level + 0.25)], (x, 2.6, 0), salt)

    # The inside of the measure is half a sphere, so its volume sets the radius.
    scoop = (data["dose_volume"] * 3 / (2 * pi)) ** (1 / 3)
    red = material("Red plastic measure", (0.75, 0.13, 0.08), (1, 1, 1), 0)
    shell = scoop + 0.12
    steps = [pi / 2 * i / 10 for i in range(1, 11)]
    outside = [(shell * sin(a), shell * (1 - cos(a))) for a in steps]
    inside = [(scoop * sin(a), shell - scoop * cos(a)) for a in reversed(steps)]
    front = -4.6
    scoop_part = _turned("Half-teaspoon measure", outside + inside, (x - 2.6, front, 0), red)
    reach = shell + 4.9
    handle = box("Measure handle", (x - 2.6 + reach - 2.5, front, shell - 0.1), (5, 0.9, 0.2), red, 0.08)
    # The empty measure rolls on its round bottom until the end of the handle rests on the table.
    pivot = Matrix.Translation(Vector((x - 2.6, front, shell)))
    bpy.context.view_layer.update()
    lean = pivot @ Matrix.Rotation(asin((shell - 0.2) / reach), 4, "Y") @ pivot.inverted()
    for part in (scoop_part, handle):
        part.matrix_world = lean @ part.matrix_world
    bpy.context.view_layer.update()
    lowest = min((handle.matrix_world @ vertex.co).z for vertex in handle.data.vertices)
    if not isclose(lowest, 0, abs_tol=0.05):
        raise ValueError("The measure must rest on the table at the end of its handle")
    print(f"Half-teaspoon measure: inner radius {scoop:.3f} cm for {data['dose_volume']:g} ml")


def assemble() -> None:
    """Place equal cups side by side and fit a different amount of water into each."""
    data = dimensions()
    radius, wall, height, base = (data[key] for key in ("inner_radius", "wall", "height", "base"))
    plastic = material("Clear reusable plastic", (0.91, 0.97, 0.99), (1, 1, 1), 0, 0.12)
    clear_wall(plastic)
    water = material("Water", (0.82, 0.92, 0.99), (1, 1, 1), 0, 0.05)
    # A stronger tint than real water keeps the three levels legible against the dark paper.
    liquid(water, (0.42, 0.76, 0.92), ripple=0.006, transmission=0.88)
    cups = []
    for side, volume in zip((-1, 0, 1), data["fill_volumes"], strict=True):
        x = side * data["pitch"]
        cup = _cup(radius, wall, height, base, x, plastic)
        depth = volume / (pi * radius**2)
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, base + depth / 2))
        fill = bpy.context.object
        fill.name = f"{volume:g} ml water"
        fill.data.materials.append(water)
        for face in fill.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01
        bpy.context.view_layer.update()
        _measure(cup, fill, volume)
        cups.append(cup)
    separation = min(
        right.location.x - right.dimensions.x / 2 - left.location.x - left.dimensions.x / 2
        for left, right in pairwise(cups)
    )
    if separation <= 0:
        raise ValueError("The cups must stand separately")
    print(f"Clear gap between adjacent cups: {separation:.3f} cm")

    width, depth = data["paper"]
    outside = data["pitch"] + radius + wall
    if outside >= width / 2 or radius + wall >= depth / 2:
        raise ValueError("All cups must stand on the dark paper")
    print(f"Paper reaches {width / 2 - outside:.3f} cm beyond the outer cups")
    dark = material("Dark paper", (0.015, 0.03, 0.05), (12, 12, 12), 0.001)
    box("Dark paper", (0, 0, -0.015), (width, depth, 0.03), dark, 0)
    maple = material("Maple tabletop", (0.72, 0.5, 0.3), (0.2, 9, 6), 0.009)
    box("Kitchen table", (0, 0, -1.03), (160, 90, 2), maple, 0.22)
    _salt_and_measure(data, width / 2 + 0.8)
    for position, power, size in [((-12, 8, 24), 8300, 14), ((13, -16, 20), 4600, 20), ((0, 12, 9), 2100, 13)]:
        light(position, (0, 0, 2), power, size)
