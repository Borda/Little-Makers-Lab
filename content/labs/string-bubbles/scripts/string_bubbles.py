"""Build a soap-film wand and its dip tray in the tabletop studio.

Purpose: Give the card an editable view of the string path through the two tubes and the opening between them.
Scope: Import dimensions from the builder's prepared centimetre data. The wand shows the shared geometry for all
    three paces. The coloured bubble shape represents one possible observation and is a static illustration.
Usage: Run make model string-bubbles to measure the fit, or make render string-bubbles to inspect the two views.
Outputs: Add the tube meshes, threaded loop, soap film, tray and lights before the studio saves the scene.
Failure: Raise an error before publishing if the string cannot fit the tubes or the assembly cannot fit the tray.
Used by: The studio loader for the string bubbles experiment.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _tube(x, z, outer, inner, length, paper):
    """Make an open-ended straw with a lumen the string can pass through."""
    rings = [(outer, z), (outer, z + length), (inner, z + length), (inner, z)]
    sides = 48
    vertices = [
        (x + radius * cos(2 * pi * index / sides), radius * sin(2 * pi * index / sides), level)
        for radius, level in rings
        for index in range(sides)
    ]
    faces = [
        (a * sides + index, a * sides + following, b * sides + following, b * sides + index)
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))
        for index in range(sides)
        for following in ((index + 1) % sides,)
    ]
    mesh = bpy.data.meshes.new("Straw shell")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    straw = bpy.data.objects.new("Open drinking straw", mesh)
    bpy.context.collection.objects.link(straw)
    straw.data.materials.append(paper)
    return straw


def assemble() -> None:
    """Fit the wand through its straws and onto the shallow tray."""
    d = dimensions()
    length, spread = d["straw_length"], d["opening"]
    outer = d["straw_diameter"] / 2
    inner = outer - d["straw_wall"]
    radius = d["string_diameter"] / 2
    paper = material("Saffron paper straws", (0.95, 0.44, 0.025), (18, 18, 2), 0.006)
    twine = material("Cotton twine", (0.88, 0.80, 0.61), (36, 36, 36), 0.008)
    tray_material = material("Deep teal tray", (0.02, 0.35, 0.35), (7, 7, 7), 0.009)
    bench = material("Lilac work surface", (0.57, 0.56, 0.69), (10, 10, 10), 0.009)
    z = 9
    for side in (-1, 1):
        straw = _tube(side * spread / 2, z, outer, inner, length, paper)
        if not isclose(straw.dimensions.z, length, abs_tol=0.00001):
            raise ValueError(f"{straw.name} length differs from the string path")
    coords = [
        (-spread / 2, 0, z),
        (-spread / 2, 0, z + length),
        (spread / 2, 0, z + length),
        (spread / 2, 0, z),
    ]
    perimeter = sum((Vector(after) - Vector(before)).length for before, after in zip(coords, coords[1:] + coords[:1]))
    if radius >= inner or not isclose(perimeter, d["string_cut"] - d["knot_allowance"]):
        raise ValueError("The loop must pass through both straws with the ends reserved for a knot")
    curve = bpy.data.curves.new("Closed cord path", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    path = curve.splines.new("POLY")
    path.points.add(len(coords) - 1)
    for vertex, coord in zip(path.points, coords, strict=True):
        vertex.co = (*coord, 1)
    path.use_cyclic_u = True
    loop = bpy.data.objects.new("Threaded cotton loop", curve)
    bpy.context.collection.objects.link(loop)
    loop.data.materials.append(twine)
    box("Knot", (2.5, 0, z), (0.46, 0.30, 0.36), twine, 0.12)

    tray_w, tray_d = d["tray_inner"]
    if tray_w < spread + 2 * outer or tray_d < length + 2 * radius:
        raise ValueError("The horizontal frame must fit below the tray rim")
    print(f"Loop {perimeter:g} cm; opening {spread:g} × {length:g} cm; tray {tray_w:g} × {tray_d:g} cm")
    tray_y = -7
    rim = 0.55
    box("Tray base", (0, tray_y, 0.3), (tray_w + 2 * rim, tray_d + 2 * rim, 0.6), tray_material, 0.15)
    for side in (-1, 1):
        box("Tray end", (side * (tray_w + rim) / 2, tray_y, 1.25), (rim, tray_d, 1.90), tray_material, 0.20)
        box(
            "Tray side",
            (0, tray_y + side * (tray_d + rim) / 2, 1.25),
            (tray_w + 2 * rim, rim, 1.90),
            tray_material,
            0.20,
        )
    solution = material("Soapy water", (0.14, 0.67, 0.62), (0.7, 0.7, 0.7), 0.004, 0.19)
    box("Soap mixture", (0, tray_y, 0.75), (tray_w, tray_d, 0.30), solution, 0.09)
    _film(spread, length, z)
    box("Table", (0, 0, -1), (290, 240, 2), bench, 0.10)
    light((-30, -22, 38), (0, 0, 9), 17000, 32)
    light((26, 15, 30), (0, 0, 9), 9000, 25)


def _film(spread, height, bottom):
    """Curve an illustrative soap film back from the measured rectangular loop."""
    segments = 40
    rings = 20
    # The film leaves each straw/cord edge in place, then becomes circular as it swells.
    vertices = []
    for row in range(rings):
        t = row / rings
        for col in range(segments):
            angle = 2 * pi * col / segments
            x, vertical = cos(angle), sin(angle)
            squaring = (1 - t) / max(abs(x), abs(vertical)) + t
            taper = cos(t * pi / 2)
            vertices.append(
                (
                    x * squaring * taper * spread / 2,
                    -19 * sin(t * pi / 2),
                    bottom + height / 2 + vertical * squaring * taper * height / 2,
                )
            )
    vertices.append((0, -19, bottom + height / 2))
    faces = [
        (row * segments + col, row * segments + nxt, (row + 1) * segments + nxt, (row + 1) * segments + col)
        for row in range(rings - 1)
        for col in range(segments)
        for nxt in ((col + 1) % segments,)
    ]
    faces.extend(
        ((rings - 1) * segments + col, (rings - 1) * segments + (col + 1) % segments, len(vertices) - 1)
        for col in range(segments)
    )
    mesh = bpy.data.meshes.new("Swept soap film")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    film = bpy.data.objects.new("Bubble film illustration", mesh)
    bpy.context.collection.objects.link(film)
    for face in mesh.polygons:
        face.use_smooth = True
    soap = material("Soap film", (0.27, 0.72, 0.62), (1, 1, 1), 0.002, 0.15)
    shader = soap.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.35
    shader.inputs["Coat Weight"].default_value = 0.7
    shader.inputs["Thin Film Thickness"].default_value = 370
    film.data.materials.append(soap)
