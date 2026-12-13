"""Build the cardboard spine and measure its three starting stacks.

Purpose: Give the illustrator a centimetre-scale view of the experimental model and verify that the cord fits.
Scope: Read the prepared dimensions in out/geometry.json. Make pierced cardboard and foam pieces in the
    three trial configurations, with the holes at the same height above the desk. Use a static straight stack
    for each fit check. No forces or deformations are simulated.
Usage: Run make model spine-model or make render spine-model at the repository root.
Outputs: Fill the shared studio with the five-insert starting stack, cord and desk. Print fit for all three variants.
Failure: Raise ValueError for invalid sizes or a mesh that does not match the assembled dimensions.
Used by: The shared studio for the illustrated standalone lab and chapter openings.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for Blender's single-precision mesh coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _piece(name, start, thickness, width, centre, radius, finish):
    """Mesh a square slab around a straight circular hole parallel to the cord."""
    vertices = []
    segments = 32
    # The outer loop follows the square perimeter and includes each corner.
    for x in (start, start + thickness):
        for index in range(segments):
            angle = 2 * pi * index / segments
            y, z = cos(angle), sin(angle)
            reach = width / (2 * max(abs(y), abs(z)))
            vertices.extend([(x, y * reach, centre + z * reach), (x, y * radius, centre + z * radius)])
    faces = []
    back = 2 * segments
    for index in range(segments):
        i = 2 * index
        j = (i + 2) % back
        faces.extend(
            [
                (i, i + 1, j + 1, j),
                (i + back, j + back, j + back + 1, i + back + 1),
                (i, j, j + back, i + back),
                (i + 1, i + 1 + back, j + 1 + back, j + 1),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _measure_piece(part, start, width, thickness, centre, radius):
    """Check that the slab abuts its neighbour and clears the cord throughout."""
    points = [vertex.co for vertex in part.data.vertices]
    _check("Start of layer", min(p.x for p in points), start)
    end = max(p.x for p in points)
    _check("Thickness", end - start, thickness)
    _check("Square width", max(p.y for p in points) - min(p.y for p in points), width)
    _check("Square height", max(p.z for p in points) - min(p.z for p in points), width)
    _check("Centre of square", (max(p.z for p in points) + min(p.z for p in points)) / 2, centre)
    # Inner-wall faces are planar chords, so their centres lie closer to the axis than the rim vertices do.
    inside = [face for face in part.data.polygons if abs(face.normal.x) < 0.00001]
    clearance = min(Vector((face.center.y, face.center.z - centre)).length for face in inside)
    _check("Minimum bore clearance from axis", clearance, radius * cos(pi / 32))
    return end


def _cord(length, stack, height, radius):
    """Keep the cord axial through the holes and measure its full centreline including the loose ends."""
    reach = (length - stack) / 2
    axial = stack / 2
    points = [Vector((-axial, 0, height)), Vector((axial, 0, height))]
    for side in (-1, 1):
        # The free end slopes away from the face before lying on the desk.
        shoulder = Vector((side * (axial + 1.0), -0.5, height))
        foot = Vector((side * (axial + 2.0), -1.65, radius))
        remaining = reach - (shoulder - points[0 if side < 0 else -1]).length - (foot - shoulder).length
        if remaining <= 0:
            raise ValueError("Leave enough cord to reach the tabletop on both ends")
        tail = foot + remaining * Vector((side * 0.75, -0.66, 0)).normalized()
        if side < 0:
            points[:0] = [tail, foot, shoulder]
        else:
            points.extend((shoulder, foot, tail))
    _check("Cord length", sum((b - a).length for a, b in pairwise(points)), length)
    curve = bpy.data.curves.new("Cotton cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    strand = curve.splines.new("POLY")
    strand.points.add(len(points) - 1)
    for vertex, point in zip(strand.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new("Cotton cord", curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(material("Blue cotton", (0.024, 0.33, 0.45), (24, 24, 50), 0.015))


def assemble() -> None:
    """Check the three starting stacks and retain the five-foam assembly for the studio."""
    d = dimensions()
    card_width, foam_width = d["card_width"], d["foam_width"]
    card_thickness, foam_thickness = d["card_thickness"], d["foam_thickness"]
    hole, radius = d["hole_radius"], d["cord_radius"]
    variants = d["insert_after"]
    if variants != [[], [3], [1, 2, 3, 4, 5]] or d["cards"] != 6:
        raise ValueError("Use six card squares and insert foam at none, the centre or every joint")
    if not 0 < radius < hole * cos(pi / 32) < hole < foam_width / 2 < card_width / 2:
        raise ValueError("The cord must clear the bore and the foam must fit inside the card face")
    if min(card_thickness, foam_thickness) <= 0:
        raise ValueError("Each layer needs positive thickness")

    tan = material("Cut kraft cardboard", (0.54, 0.30, 0.12), (31, 31, 24), 0.016)
    foam = material("Coral sponge", (0.82, 0.11, 0.055), (14, 14, 14), 0.06)
    height = card_width / 2
    for inserts in variants:
        parts = []
        length = d["cards"] * card_thickness + len(inserts) * foam_thickness
        start = -length / 2
        for index in range(1, d["cards"] + 1):
            layers = [("Cardboard vertebra", card_thickness, card_width, tan)]
            if index in inserts:
                layers.append(("Foam insert", foam_thickness, foam_width, foam))
            for name, thickness, width, finish in layers:
                part = _piece(name, start, thickness, width, height, hole, finish)
                parts.append(part)
                start = _measure_piece(part, start, width, thickness, height, hole)
        _check("Stack length", start + length / 2, length)
        gap = hole * cos(pi / 32) - radius
        print(f"Spine: {len(inserts)} inserts, stack {length:.2f} cm, minimum radial cord clearance {gap:.3f} cm")
        if inserts != variants[-1]:
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)

    _cord(d["cord_length"], length, height, radius)
    desk = material("Blue slate", (0.054, 0.13, 0.23), (20, 20, 20), 0.006, 0.86)
    box("Desk", (0, 0, -0.5), (70, 65, 1), desk, 0)
    light((-5, -12, 16), (0, 0, 1.5), 2600, 10)
    light((10, 5, 10), (0, 0, 1.5), 1150, 9)
