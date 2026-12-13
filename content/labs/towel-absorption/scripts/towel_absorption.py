"""Build the cup and towel setup and check the geometry of each trial.

Purpose: Give the illustrator a model of three equal-size material samples and their shared support.
Scope: Read centimetres from out/geometry.json in the lab working directory. Keep the samples flat to show the
    starting position and model the dropper as a rigid prop. The model covers fit and placement.
Usage: Run make model towel-absorption or make render towel-absorption from the repository root.
Outputs: Populate the Blender scene with the cup, paper swatch, spare cloth swatches, dropper and lighting.
Failure: Malformed dimensions and failed mesh checks stop the build before the prepared scene is saved.
Used by: The local Blender studio and the print illustration workflow for the towel absorbency card.
"""

from math import cos, hypot, isclose, radians, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _vessel(name, profile, finish):
    """Revolve the profile with a face at each end of the resulting mesh."""
    segments = 96
    angles = [tau * index / segments for index in range(segments)]
    vertices = [(radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces = [tuple(reversed(range(segments)))]
    for begin in range(0, len(vertices) - segments, segments):
        for index in range(segments):
            here = begin + index
            next_point = begin + (index + 1) % segments
            faces.append((here, next_point, next_point + segments, here + segments))
    faces.append(tuple(range(len(vertices) - segments, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _bounds(obj):
    """Return world-space limits from the evaluated mesh."""
    graph = bpy.context.evaluated_depsgraph_get()
    finished = obj.evaluated_get(graph)
    points = [finished.matrix_world @ vertex.co for vertex in finished.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _check_fit(sample, opening, outer_rim, floor, drop_height, rim_height, size, tip):
    """Measure each swatch at the rim and check the straight drop path from the centred nozzle."""
    (left, right), (front, back), (bottom, top) = _bounds(sample)
    (tip_left, tip_right), (tip_front, tip_back), (tip_bottom, _) = _bounds(tip)
    if min(-left, right, -front, back) < outer_rim or floor >= bottom:
        raise ValueError(f"{sample.name} must cover the rim and clear the cup floor")
    checks = [
        (right - left, size),
        (back - front, size),
        (bottom, rim_height),
        (tip_bottom - top, drop_height),
        (tip_left + tip_right, left + right),
        (tip_front + tip_back, front + back),
    ]
    if not all(isclose(measured, expected, abs_tol=0.00001) for measured, expected in checks):
        raise ValueError(f"{sample.name} swatch or dropper clearance failed: {checks}")
    print(
        f"{sample.name}: {right - left:.2f} × {back - front:.2f} cm, opening {opening:.2f} cm, "
        f"rim contact at {bottom:.2f} cm, dropper clearance {tip_bottom - top:.2f} cm"
    )


def assemble() -> None:
    """Check all three flat swatches at the same opening, then stage the paper trial."""
    d = dimensions()
    size, height, floor = d["size"], d["height"], d["floor"]
    opening, base_radius, wall = d["opening"], d["base_diameter"] / 2, d["wall"]
    rim = opening / 2
    if not 0 < wall < base_radius < rim < size / 2 - wall or not 0 < floor < height:
        raise ValueError("Check cup profile and rim coverage")

    plastic = material("Clear reusable plastic", (0.82, 0.95, 1), (12, 12, 12), 0.001, 0.12)
    shader = plastic.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.46
    cup_profile = [
        (base_radius, 0),
        (rim + wall, height - 0.025),
        (rim + wall, height),
        (rim, height),
        (base_radius - wall, floor),
    ]
    cup = _vessel("Clear plastic cup", cup_profile, plastic)
    # Check the radii of the two measured circles that form the contact annulus.
    graph = bpy.context.evaluated_depsgraph_get()
    points = [vertex.co for vertex in cup.evaluated_get(graph).data.vertices]
    rim_height = max(point.z for point in points)
    radii = [hypot(point.x, point.y) for point in points if point.z == rim_height]
    opening, outer_rim = 2 * min(radii), max(radii)
    floor = min(point.z for point in points if hypot(point.x, point.y) < base_radius - wall / 2)
    if not isclose(opening, d["opening"], abs_tol=0.00001):
        raise ValueError("Measured cup opening does not match the trial dimension")

    tip = _vessel("Dropper tube", [(0.055, 0), (0.19, 0.75), (0.19, 3.4), (0.17, 3.45)], plastic)
    finishes = {
        "paper": material("Ivory paper towel", (0.86, 0.79, 0.68), (30, 30, 30), 0.019),
        "cotton": material("Indigo cotton", (0.035, 0.27, 0.45), (29, 29, 17), 0.036),
        "microfibre": material("Ochre microfibre", (0.74, 0.29, 0.025), (23, 23, 19), 0.025),
    }
    for name, thickness in d["samples"].items():
        sample = box(
            name.title(),
            (0, 0, rim_height + thickness / 2),
            (size, size, thickness),
            finishes[name],
            min(thickness / 4, 0.03),
        )
        tip.location.z = rim_height + thickness + d["drop_height"]
        _check_fit(sample, opening, outer_rim, floor, d["drop_height"], rim_height, size, tip)
        if name != "paper":
            side = -1 if name == "cotton" else 1
            sample.location = (side * 6.35, side * 0.8, thickness / 2)
            sample.rotation_euler.z = radians(side * 13)

    sheet_top = rim_height + d["samples"]["paper"]
    tip.location.z = sheet_top + d["drop_height"]
    grip = material("Teal rubber bulb", (0.012, 0.27, 0.27), (24, 24, 24), 0.002, 0.39)
    _vessel(
        "Dropper bulb", [(0.19, 3.05), (0.38, 3.24), (0.48, 3.65), (0.45, 4.12), (0.28, 4.42), (0.09, 4.54)], grip
    ).location.z = tip.location.z
    water = material("Water droplet", (0.14, 0.56, 0.79), (4, 4, 4), 0, 0.095)
    water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.65
    _vessel("Falling drop", [(0.016, 0), (0.14, 0.065), (0.18, 0.18), (0.1, 0.30), (0.02, 0.42)], water).location.z = (
        sheet_top + 0.63
    )

    surface = material("Slate blue table", (0.19, 0.32, 0.42), (10, 10, 10), 0.006, 0.82)
    box("Table", (0, 0, -1), (100, 100, 2), surface, 0.2)
    target = Vector((0, 0, 4.4))
    light((-12, -9, 18), target, 3500, 14)
    light((10, 9, 17), target, 2850, 12)
