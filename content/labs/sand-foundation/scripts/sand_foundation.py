"""Fit three square foundations beneath one rice-filled pot.

Purpose: Illustrate the sand settlement experiment and verify the starting geometry.
Scope: Use centimetres for the pot, tray and three bases. The sand surface starts flat in every trial.
Usage: Run make model sand-foundation from the repository root.
Outputs: Save the middle base setup after checking all three contact areas and clearances.
Failure: Raise an error on misplaced parts, a mismatched contact or inadequate tray clearance.
Used by: The sand foundation card's local model, preview and opening render.
"""

from math import cos, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world bounds from the built mesh."""
    points = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _pot(base, height, radius, lid_height):
    """Build the pot from rings with a flat base and a rounded shoulder."""
    profile = [(0, 0.96), (0.25, 0.99), (1.2, 1), (height - 1.0, 1), (height - 0.35, 0.94), (height, 0.86)]
    count = 64
    points = [
        (radius * ratio * cos(i * tau / count), radius * ratio * sin(i * tau / count), base + z)
        for z, ratio in profile
        for i in range(count)
    ]
    faces = [tuple(reversed(range(count)))]
    for ring in range(len(profile) - 1):
        for i in range(count):
            j = (i + 1) % count
            faces.append((ring * count + i, ring * count + j, (ring + 1) * count + j, (ring + 1) * count + i))
    faces.append(tuple(range(len(points) - count, len(points))))
    mesh = bpy.data.meshes.new("Flat-bottom pot")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    body = bpy.data.objects.new("Blue plastic pot", mesh)
    bpy.context.collection.objects.link(body)
    body.data.materials.append(material("Blue plastic", (0.026, 0.32, 0.62), (10, 10, 18), 0.012, 0.33))
    for face in mesh.polygons[1:-1]:
        face.use_smooth = True

    bpy.ops.mesh.primitive_cylinder_add(
        vertices=count, radius=radius * 0.93, depth=lid_height, location=(0, 0, base + height + lid_height / 2)
    )
    lid = bpy.context.object
    lid.name = "Aluminium lid"
    lid.data.materials.append(material("Satin aluminium", (0.75, 0.79, 0.77), (25, 25, 20), 0.014, 0.35))
    bevel = lid.modifiers.new("Rounded lid lip", "BEVEL")
    bevel.width = 0.11
    bevel.segments = 4
    return body


def assemble() -> None:
    """Check all three plates on the same level sand surface beneath the same pot."""
    d = dimensions()
    length, width, depth = d["tray_length"], d["tray_width"], d["tray_depth"]
    sand_depth, plate_depth = d["sand_depth"], d["plate_thickness"]
    widths = d["plate_widths"]
    if not (0 < sand_depth < depth and 0 < widths[0] < widths[1] < widths[2]):
        raise ValueError("The tray needs freeboard and three increasing base widths")

    enamel = material("Teal tray", (0.025, 0.32, 0.29), (11, 11, 11), 0.006, 0.29)
    sand = material("Golden play sand", (0.68, 0.42, 0.19), (25, 25, 25), 0.10, 0.91)
    card = material("Kraft card", (0.65, 0.49, 0.33), (17, 17, 20), 0.017)
    floor = box("Tray floor", (0, 0, -0.15), (length + 0.6, width + 0.6, 0.3), enamel, 0.1)
    for side in (-1, 1):
        box("Tray end", (side * (length / 2 + 0.15), 0, depth / 2), (0.3, width + 0.6, depth), enamel, 0.09)
        box("Tray side", (0, side * (width / 2 + 0.15), depth / 2), (length, 0.3, depth), enamel, 0.09)
    fill = box("Loose level sand", (0, 0, sand_depth / 2), (length, width, sand_depth), sand, 0)
    sand_x, sand_y, sand_z = _bounds(fill)
    if not isclose(sand_z[0], _bounds(floor)[2][1], abs_tol=0.00001):
        raise ValueError("The sand must touch the tray floor")

    pot = _pot(sand_depth + plate_depth, d["pot_height"], d["pot_radius"], d["lid_height"])
    pot_x, pot_y, pot_z = _bounds(pot)
    for size in widths:
        plate = box(
            "Square card foundation", (0, 0, sand_depth + plate_depth / 2), (size, size, plate_depth), card, 0.02
        )
        plate_x, plate_y, plate_z = _bounds(plate)
        if not (sand_x[0] < plate_x[0] < plate_x[1] < sand_x[1] and sand_y[0] < plate_y[0] < plate_y[1] < sand_y[1]):
            raise ValueError("The plate must stand entirely on the sand")
        for plate_axis, pot_axis in ((plate_x, pot_x), (plate_y, pot_y)):
            if not (
                isclose(plate_axis[1] - plate_axis[0], size, abs_tol=0.00001)
                and isclose(sum(plate_axis), sum(pot_axis), abs_tol=0.00001)
            ):
                raise ValueError("The foundation must have the intended size and centre")
        if not (isclose(plate_z[0], sand_z[1], abs_tol=0.00001) and isclose(plate_z[1], pot_z[0], abs_tol=0.00001)):
            raise ValueError("The base must contact both the sand and the pot")
        margin = min(plate_x[0] - sand_x[0], plate_y[0] - sand_y[0])
        print(f"Foundation {size:g} cm: {size**2:g} cm² footprint, {margin:g} cm minimum clearance, pot seated")
        if size != widths[1]:
            bpy.data.objects.remove(plate, do_unlink=True)

    table = material("Pale blue worktop", (0.57, 0.68, 0.74), (13, 13, 9), 0.009)
    box("Table", (0, 0, -0.8), (140, 135, 1), table, 0.1)
    target = Vector((0, 0, 5))
    light((-16, -12, 27), target, 7200, 19)
    light((17, 8, 24), target, 4500, 20)
