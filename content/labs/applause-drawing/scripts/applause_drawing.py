"""Build the printed practice waveform and show the ruler used to read it.

Purpose: Give the lab a tabletop opening view of the phone-free activity. Show three illustrative claps on a single
    graph with a visible centre line and common vertical scale.
Scope: Read centimetres from out/geometry.json. Position the reference line, trace and ruler on dimensioned objects.
    The spikes describe a drawing, with no simulation or audio recording in the scene.
Usage: Run make model applause-drawing or make render applause-drawing at the repository root.
Outputs: Populate the shared tabletop scene and print the trace heights, spacing and card size measured in Blender.
Failure: Raise if any pulse or ruler overlaps the wrong area or if three distinct peak heights cannot be compared.
Used by: The applause-drawing model and render workflow.
"""

from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _ink(name, vertices, z, ink, width):
    """Make a visible ink stroke across the card face."""
    path = bpy.data.curves.new(name, "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = width
    path.bevel_resolution = 2
    spline = path.splines.new("POLY")
    spline.points.add(len(vertices) - 1)
    for point, (x, y) in zip(spline.points, vertices, strict=True):
        point.co = (x, y, z, 1)
    obj = bpy.data.objects.new(name, path)
    bpy.context.collection.objects.link(obj)
    path.materials.append(ink)
    return spline


def assemble() -> None:
    """Place the waveform, check the trace heights and fit a ruler beside it."""
    d = dimensions()
    length, depth, thickness = d["card"]
    centres = d["pulse_centres"]
    peaks = d["pulse_peaks"]
    width = d["pulse_width"]
    if len(centres) != 3 or len(set(peaks)) != 3 or not 0 < width < min(b - a for a, b in pairwise(centres)):
        raise ValueError("The card needs three distinct, separated claps")
    paper = material("Ivory graph card", (0.95, 0.88, 0.76), (33, 39, 61), 0.003)
    card = box("Practice waveform card", (0, 0, thickness / 2), (length, depth, thickness), paper, 0.017)
    axis_ink = material("Muted axis ink", (0.16, 0.26, 0.33), (40, 40, 40), 0)
    trace_ink = material("Royal blue pen", (0.011, 0.16, 0.45), (42, 42, 42), 0)
    grid_ink = material("Fine blue graph marks", (0.50, 0.58, 0.59), (40, 40, 40), 0)
    card_top = max((card.matrix_world @ vertex.co).z for vertex in card.data.vertices)
    line_end = length / 2 - 0.65
    for level in (-2, -1, 1, 2):
        _ink("Horizontal guide", [(-line_end, level), (line_end, level)], card_top, grid_ink, 0.017)
    _ink("Centre line", [(-line_end, 0), (line_end, 0)], card_top, axis_ink, 0.028)
    _ink("Time arrow", [(line_end - 0.32, 0.15), (line_end, 0), (line_end - 0.32, -0.15)], card_top, axis_ink, 0.028)
    profile = [
        (-0.5, 0),
        (-0.36, 0.07),
        (-0.27, -0.14),
        (-0.19, 0.38),
        (-0.10, -0.65),
        (0, 1),
        (0.10, -0.8),
        (0.20, 0.48),
        (0.30, -0.24),
        (0.40, 0.11),
        (0.50, 0),
    ]
    for name, middle, peak in zip(("A", "B", "C"), centres, peaks, strict=True):
        vertices = [(middle + dx * width, height * peak) for dx, height in profile]
        pulse = _ink(f"Clap {name}", vertices, card_top, trace_ink, 0.048)
        measured = max(abs(point.co.y) for point in pulse.points)
        if not 0 < measured < depth / 2 or not isclose(measured, peak, abs_tol=0.00001):
            raise ValueError(f"Clap {name} has an invalid height on the card")
        if max(abs(point.co.x) for point in pulse.points) >= line_end:
            raise ValueError(f"Clap {name} passes beyond the axis")
        print(f"Clap {name}: {measured:g} cm peak on the practice graph")
    rx, ry, rz = d["ruler"]
    x, y = d["ruler_centre"]
    maple = material("Golden maple ruler", (0.75, 0.43, 0.18), (6, 40, 40), 0.008)
    ruler = box("Ruler", (x, y, rz / 2), (rx, ry, rz), maple, 0.04)
    ruler_top = max((ruler.matrix_world @ vertex.co).z for vertex in ruler.data.vertices)
    ruler_back = max((ruler.matrix_world @ vertex.co).y for vertex in ruler.data.vertices)
    card_front = min((card.matrix_world @ vertex.co).y for vertex in card.data.vertices)
    if ruler_back >= card_front or not isclose(ruler_top, rz, abs_tol=0.00001):
        raise ValueError("Place the ruler on the table beside the card")
    for tick in range(-55, 56):
        tx = x + tick / 10
        reach = 0.45 if tick % 10 == 0 else 0.28 if tick % 5 == 0 else 0.16
        _ink("Ruler division", [(tx, ruler_back - 0.09), (tx, ruler_back - 0.09 - reach)], ruler_top, axis_ink, 0.009)
    print(f"Card {length:g} x {depth:g} cm, ruler clears card by {card_front - ruler_back:.3f} cm")
    desk = material("Blue-green worktop", (0.25, 0.47, 0.44), (8, 14, 12), 0.007)
    box("Table", (0, 0, -0.5), (95, 84, 1), desk, 0.14)
    light((-13, -9, 16), (0, 0, 0), 1600, 14)
    light((10, 6, 15), (0, 0, 0), 800, 9)
