"""Build the pencil, its clay seat and the distant ruler for the parallax card.

Purpose: Check the seated pencil and measure two ideal sightline intersections for each distance in the card.
Scope: Read centimetres from out/geometry.json and place a vertical pencil and a horizontal scale at the same
    height. The eye separation describes an illustrative observer, and physical readings depend on the viewer.
Usage: Run make model pencil-parallax or make render pencil-parallax from the project root.
Outputs: Populate the Blender scene for the middle station and print the scale reading pair and shift for each.
Failure: Raise ValueError if the pencil cannot sit in clay, the scale is misaligned, or a sightline misses the scale.
Used by: tools/studio.py from the isolated lab directory prepared by tools/build.py.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _station(d):
    """Build the pencil and clay seat grouped under the clay base."""
    height = d["holder_height"]
    radius, length = d["pencil_radius"], d["pencil_length"]
    insertion = d["insertion"]
    bottom = height - insertion
    finishes = [
        material("Tan clay", (0.60, 0.25, 0.10), (6, 6, 6), 0.024),
        material("Golden lacquer", (0.93, 0.50, 0.05), (9, 9, 9), 0.007, 0.4),
        material("Aluminium ferrule", (0.63, 0.68, 0.67), (22, 22, 22), 0.003, 0.32),
        material("Rose eraser", (0.87, 0.27, 0.29), (16, 16, 16), 0.012),
    ]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=d["holder_radius"], depth=height, location=(0, 0, height / 2)
    )
    holder = bpy.context.object
    holder.name = "Clay seat"
    holder.data.materials.append(finishes[0])
    rounded = holder.modifiers.new("Kneaded rim", "BEVEL")
    rounded.width = 0.32
    rounded.segments = 6
    pencil_parts = []
    for name, start, depth, width, sides, finish in [
        ("Pencil", bottom, length - 2, radius, 6, finishes[1]),
        ("Ferrule", bottom + length - 2, 1.4, radius * 0.99, 32, finishes[2]),
        ("Eraser", bottom + length - 0.6, 0.6, radius * 0.92, 48, finishes[3]),
    ]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=sides, radius=width, depth=depth, location=(0, 0, start + depth / 2)
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        part.parent = holder
        part.location.z -= holder.location.z
        pencil_parts.append(part)
    return holder, pencil_parts


def _background(d, height):
    """Tape a readable ruler across the face of the upper book."""
    distance, length = d["scale_distance"], d["scale_length"]
    page = material("Paper edges", (0.90, 0.80, 0.60), (0.2, 0.2, 21), 0.014)
    ruler_finish = material("Blue ruler", (0.12, 0.45, 0.83), (6, 6, 6), 0.004)
    ink = material("Etched navy marks", (0.017, 0.053, 0.085), (8, 8, 8), 0.002)
    colors = [(0.19, 0.31, 0.54), (0.22, 0.29, 0.33), (0.19, 0.43, 0.40), (0.62, 0.18, 0.13)]
    thickness = (height + 1.4) / len(colors)
    for i, color in enumerate(colors):
        cover = material("Cloth cover", color, (17, 17, 17), 0.019)
        width = 32 - i * 0.7
        z = thickness * (i + 0.5)
        box("Book", (0.3 * (i % 2), distance + 10.1 + (3 - i) * 0.5, z), (width, 20, thickness), cover, 0.14)
        box(
            "Paper edges",
            (0.3 * (i % 2), distance + 0.15 + (3 - i) * 0.5, z),
            (width - 0.8, 0.18, thickness - 0.42),
            page,
            0.08,
        )
    ruler = box("Fixed ruler", (0, distance + 0.1, height), (length + 0.6, 0.2, 2.8), ruler_finish, 0.05)
    fixing = material("Ruler tape", (0.92, 0.80, 0.50), (20, 20, 20), 0.004)
    for side in (-1, 1):
        box("Ruler tape", (side * 12.5, distance - 0.05, height - 2.2), (1.8, 0.06, 3.6), fixing, 0)
    ticks = []
    for i in range(round(length) + 1):
        deep = 1.03 if i % 5 == 0 else 0.58
        centre = (i - length / 2, distance - 0.014, height + 1.30 - deep / 2)
        ticks.append(box(f"Centimetre mark {i}", centre, (0.045, 0.018, deep), ink, 0))
        if i % 5 == 0:
            bpy.ops.object.text_add(location=(centre[0], distance - 0.025, height - 0.76), rotation=(pi / 2, 0, 0))
            digit = bpy.context.object
            digit.name = f"Ruler numeral {i}"
            digit.data.body = str(i)
            digit.data.size = 0.74
            digit.data.align_x = "CENTER"
            digit.data.materials.append(ink)
    return ruler, ticks


def assemble() -> None:
    """Verify the aligned scale and the expected decreasing apparent shifts."""
    d = dimensions()
    length, distance = d["scale_length"], d["scale_distance"]
    first, middle, last = d["stations"]
    if not 0 < first < middle < last < distance or not 0 < d["insertion"] < d["holder_height"]:
        raise ValueError("Check the station order and the pencil depth")
    if d["pencil_radius"] >= d["holder_radius"] or d["eye_separation"] <= 0:
        raise ValueError("The clay must be wider than the pencil and both viewpoints must be distinct")
    height = d["holder_height"] - d["insertion"] + d["pencil_length"]
    holder, (barrel, _, eraser) = _station(d)
    ruler, ticks = _background(d, height)
    bpy.context.view_layer.update()
    top = max((eraser.matrix_world @ vertex.co).z for vertex in eraser.data.vertices)
    bottom = min((barrel.matrix_world @ vertex.co).z for vertex in barrel.data.vertices)
    if not isclose(top, ruler.location.z, abs_tol=0.00001):
        raise ValueError("The eraser top must align with the centre of the scale")
    if not isclose(d["holder_height"] - bottom, d["insertion"], abs_tol=0.00001):
        raise ValueError("The pencil does not seat to the intended depth")
    near, far = ticks[0].location, ticks[-1].location
    if not isclose(far.x - near.x, length, abs_tol=0.00001):
        raise ValueError("The ruler marks do not span the intended distance")
    table_tape = material("Yellow masking tape", (0.95, 0.68, 0.16), (20, 20, 20), 0.004)
    print(f"Pencil inserted {d['insertion']:.2f} cm; eraser and ruler centre at {top:.2f} cm")
    for station in (first, last, middle):
        box("Position tape", (0, station, 0.03), (5, 1.3, 0.06), table_tape, 0.07)
        holder.location.y = station
        holder.location.z = d["holder_height"] / 2 + 0.06
        bpy.context.view_layer.update()
        # The 0.06 cm tape under the seat is beneath the resolution of the ruler graduations.
        tip = eraser.matrix_world @ Vector((0, 0, 0.3))
        hits = []
        for eye_x in (-d["eye_separation"] / 2, d["eye_separation"] / 2):
            eye = Vector((eye_x, 0, top))
            scale_factor = (ruler.location.y - 0.1 - eye.y) / (tip.y - eye.y)
            hit = eye + scale_factor * (tip - eye)
            if not near.x < hit.x < far.x or abs(hit.z - height) > 0.25:
                raise ValueError(f"Sightline misses the marked scale at {station:g} cm")
            hits.append(hit.x - near.x)
        shift = abs(hits[1] - hits[0])
        predicted = d["eye_separation"] * (distance / station - 1)
        if not isclose(shift, predicted, abs_tol=0.00001):
            raise ValueError(f"Shift differs from the similar-triangle check at {station:g} cm")
        print(f"Station {station:g} cm: readings {hits[0]:.2f}, {hits[1]:.2f} cm, shift {shift:.2f} cm")
    table = material("Pale birch worktop", (0.70, 0.55, 0.36), (7, 7, 7), 0.014)
    edge = material("Birch table edge", (0.50, 0.33, 0.17), (4, 4, 4), 0.009)
    box("Table", (0, 56, -1.5), (118, 112, 3), table, 0.23)
    box("Front table edge", (0, 0, -0.75), (118, 0.22, 1.5), edge, 0.09)
    light((25, 16, 74), (0, 48, 7), 29000, 50)
    light((-30, 78, 42), (0, 52, 7), 15000, 34)
