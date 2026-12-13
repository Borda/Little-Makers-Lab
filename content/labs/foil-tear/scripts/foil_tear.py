"""Assemble three dimensioned packaging strips for the tear comparison.

Purpose: Give the illustrator one reference view of the uncut strip and two edge notches at their actual depths.
Scope: Read the cut dimensions in centimetres from the staged lab data. Film thickness and packaging colours
    describe the illustration only.
Usage: Run make model foil-tear to verify the geometry or make render foil-tear to render the compared specimens.
Outputs: Add the three finished specimen meshes, work surface and lights to the shared studio scene.
Failure: Raise an error on inconsistent specimen sizes or a misplaced or mismeasured notch.
Used by: The foil-tear lab's local model, preview and illustrated opening. No tear or force is simulated.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _strip(name, length, width, thickness, depth, opening, y, finish):
    """Make one outline and use a thin solid shell for the packaging film."""
    half_length, half_width = length / 2, width / 2
    outline = [(-half_length, -half_width), (half_length, -half_width), (half_length, half_width)]
    if depth:
        outline += [(opening / 2, half_width), (0, half_width - depth), (-opening / 2, half_width)]
    outline.append((-half_length, half_width))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x, v, thickness) for x, v in outline], [], [tuple(range(len(outline)))])
    mesh.update()
    film = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(film)
    film.location.y = y
    film.data.materials.append(finish)
    shell = film.modifiers.new("Film thickness", "SOLIDIFY")
    shell.thickness = thickness
    return film


def _check_strip(film, length, width, depth, opening):
    """Read the mesh and check the outline, notch centre and open mouth."""
    points = [vertex.co for vertex in film.data.vertices]
    spans = [max(p[axis] for p in points) - min(p[axis] for p in points) for axis in (0, 1)]
    for actual, expected in zip(spans, (length, width)):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{film.name} has an incorrect overall dimension")
    inside = [p for p in points if abs(p.x) < length / 2]
    if not depth:
        if inside:
            raise ValueError("The control strip must have a straight edge")
        return
    right, tip, left = inside
    actual_depth = right.y - tip.y
    if not isclose(actual_depth, depth, abs_tol=0.00001):
        raise ValueError(f"{film.name} has an incorrect notch depth")
    if tip.x != 0 or right.y != left.y or not isclose(right.x - left.x, opening, abs_tol=0.00001):
        raise ValueError(f"{film.name} notch is not centred on its long edge")


def assemble() -> None:
    """Stage strips of the same stock in order of notch depth and check their size."""
    d = dimensions()
    length, width, thickness = d["length"], d["width"], d["thickness"]
    spacing, opening = d["row_spacing"], d["notch_opening"]
    control, shallow, deep = d["notch_depths"]
    if not (0 == control < shallow < deep < width < spacing and 0 < opening < length and thickness > 0):
        raise ValueError("Use an uncut control and two notches of increasing depth")
    gloss = material("Copper packaging film", (0.73, 0.24, 0.06), (6.2, 7.5, 8), 0.009, 0.28)
    gloss.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.46
    for y, depth in zip((spacing, 0, -spacing), (control, shallow, deep)):
        film = _strip(f"Film with {depth * 10:g} mm notch", length, width, thickness, depth, opening, y, gloss)
        _check_strip(film, length, width, depth, opening)
        print(
            f"Film fit: {length:g} × {width:g} cm; notch {depth * 10:g} mm; visible row separation {spacing - width:g} cm"
        )
    desk = material("Blue slate", (0.055, 0.12, 0.17), (8, 8, 8), 0.011, 0.74)
    box("Table", (0, 0, -0.5), (72, 58, 1), desk, 0.2)
    for position, power, size in (((-8, -2, 13), 1400, 14), ((7, 6, 8), 800, 9)):
        light(position, (0, 0, 0), power, size)
