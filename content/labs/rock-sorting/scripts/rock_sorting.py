"""Build the pebble sorting cards and check the sample placements.

Purpose: Give the lab opening recognisable specimens with three different surface textures, a comparison card
    for each group and the magnifier used for the second count.
Scope: Dimensions are centimetres. The illustrated pebbles represent observations rather than named rock species.
Usage: Run make model rock-sorting or make render rock-sorting from the repository root.
Outputs: Add the specimen meshes, marked group cards, magnifier and table to the shared Blender scene.
Failure: Raise an error if a specimen extends beyond its card or if adjacent cards collide.
Used by: The model and illustration stages of the standalone pebble sorting lab.
"""

from math import cos, isclose, sin
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _texture(name, base, accent, pattern):
    """Add visible bands or coarse speckling to otherwise matte stone."""
    stone = material(name, base, (8, 8, 8), 0.035)
    if pattern == "plain":
        return stone
    nodes = stone.node_tree.nodes
    links = stone.node_tree.links
    surface = nodes.get("Principled BSDF")
    if pattern == "bands":
        texture = nodes.new("ShaderNodeTexWave")
        texture.bands_direction = "DIAGONAL"
        texture.inputs["Scale"].default_value = 1.1
        texture.inputs["Distortion"].default_value = 1.5
        field = texture.outputs["Fac"]
        start, end = 0.32, 0.40
    else:
        texture = nodes.new("ShaderNodeTexVoronoi")
        texture.inputs["Scale"].default_value = 7
        field = texture.outputs["Distance"]
        start, end = 0.24, 0.30
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = start
    ramp.color_ramp.elements[1].position = end
    ramp.color_ramp.elements[0].color = (*accent, 1)
    ramp.color_ramp.elements[1].color = (*base, 1)
    links.new(field, ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], surface.inputs["Base Color"])
    return stone


def _pebble(index, center, size, stone):
    """Shape and seat an irregular, rounded stone with the specified maximum dimensions."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4)
    sample = bpy.context.object
    sample.name = f"Specimen {index}"
    rng = Random(index)
    phases = [rng.uniform(0, 6) for _ in range(3)]
    for vertex in sample.data.vertices:
        x, y, z = vertex.co
        vertex.co *= 1 + 0.1 * sin(4 * x + phases[0]) * cos(4 * y + phases[1]) + 0.07 * sin(5 * z + phases[2])
    for axis, length in enumerate(size):
        values = [vertex.co[axis] for vertex in sample.data.vertices]
        low, high = min(values), max(values)
        for vertex in sample.data.vertices:
            vertex.co[axis] = length * ((vertex.co[axis] - low) / (high - low) - 0.5)
    sample.location = (*center, 0.04 + size[2] / 2)
    sample.data.materials.append(stone)
    for face in sample.data.polygons:
        face.use_smooth = True
    return sample


def _magnifier(diameter):
    """Lay a clear round lens beside the cards with its handle towards the child."""
    rim = material("Teal handle", (0.025, 0.28, 0.26), (3, 3, 3), 0.01)
    clear = bpy.data.materials.new("Polished lens")
    clear.use_nodes = True
    surface = clear.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Transmission Weight"].default_value = 1
    surface.inputs["Roughness"].default_value = 0
    surface.inputs["IOR"].default_value = 1.1
    bpy.ops.mesh.primitive_torus_add(location=(15.6, 1.6, 0.29), major_radius=diameter / 2, minor_radius=0.25)
    bpy.context.object.data.materials.append(rim)
    bpy.ops.mesh.primitive_uv_sphere_add(location=(15.6, 1.6, 0.28))
    lens = bpy.context.object
    lens.scale = (diameter / 2, diameter / 2, 0.13)
    lens.data.materials.append(clear)
    box("Magnifier handle", (15.6, -3.2, 0.27), (1, 4.8, 0.54), rim, 0.22)


def assemble() -> None:
    """Seat the samples on three cards and verify coverage and clearance."""
    d = dimensions()
    width, length = d["card"]
    if d["spacing"] <= width:
        raise ValueError("The group cards must be separated")
    cardstock = material("Warm white cards", (0.85, 0.79, 0.58), (19, 19, 19), 0.007)
    ink = material("Dark blue ink", (0.015, 0.065, 0.12), (18, 18, 18), 0)
    patterns = [
        _texture("Striped slate-grey", (0.16, 0.21, 0.25), (0.72, 0.67, 0.47), "bands"),
        _texture("Speckled ochre", (0.52, 0.25, 0.14), (0.14, 0.085, 0.07), "grains"),
        _texture("Smooth green-grey", (0.13, 0.22, 0.17), (0, 0, 0), "plain"),
    ]
    for index, (letter, group, stone) in enumerate(zip("ABC", d["stones"], patterns, strict=True)):
        x = (index - 1) * d["spacing"]
        box(f"Card {letter}", (x, 0, 0.02), (width, length, 0.04), cardstock, 0.02)
        bpy.ops.object.text_add(location=(x - 0.42, 4.12, 0.041))
        label = bpy.context.object
        label.data.body = letter
        label.data.size = 1.2
        label.data.materials.append(ink)
        for side, size in enumerate(group):
            sample = _pebble(1 + index * 2 + side, (x, (-2.45, 1.65)[side]), size, stone)
            bpy.context.view_layer.update()
            bounds = [sample.matrix_world @ Vector(vertex) for vertex in sample.bound_box]
            if any(abs(point.x - x) >= width / 2 or abs(point.y) >= length / 2 for point in bounds):
                raise ValueError(f"{sample.name} falls outside card {letter}")
            if not isclose(min(point.z for point in bounds), 0.04, abs_tol=0.00001):
                raise ValueError(f"{sample.name} does not meet the card")
            print(f"{sample.name} fits card {letter} at z=0.04 cm: {size}")
        if sum(stone_size[1] for stone_size in group) / 2 >= 4.1:
            raise ValueError(f"Specimens overlap on card {letter}")
    _magnifier(d["lens_diameter"])
    bench = material("Blue-grey tabletop", (0.30, 0.43, 0.51), (10, 10, 10), 0.01)
    box("Table", (0, 0, -0.5), (125, 100, 1), bench, 0.1)
    light((-16, -12, 34), (0, 0, 0), 11000, 25)
    light((17, 15, 20), (0, 0, 0), 4200, 16)
