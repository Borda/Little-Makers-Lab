"""Build the metre stick and tree scene for comparing shadow lengths.

Purpose: Illustrate direct sunlight on two upright objects on level ground.
Scope: Draw a 1:10 scene in centimetres and check projected top points at three slopes.
Usage: Run make model shadow-height from the repository root.
Outputs: Blender geometry and measurements for the stick, tree and three shadow pairs.
Failure: Misaligned parts or an obstructed shadow model raise errors before publication.
Used by: The shadow height lab's model and opening renderer.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, material


def _bounds(obj):
    """Measure finished objects in world coordinates."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _hold_stick(d, stick_position) -> None:
    """Stand an adult beside the stick so that the opening shows who keeps it upright."""
    cloth = material("Blue cotton trousers", (0.06, 0.16, 0.34), (5, 5, 5), 0.05)
    jacket = material("Red cotton jacket", (0.55, 0.1, 0.06), (5, 5, 5), 0.05)
    skin = material("Skin", (0.75, 0.42, 0.27), (3, 3, 3), 0.01)
    x, y = stick_position[0] - 5, stick_position[1] + 6
    height = d["adult"]
    for side in (-0.75, 0.75):
        _limb("Adult leg", (x + side, y, 0), (x + side, y, height * 0.5), 0.65, cloth)
    bpy.ops.mesh.primitive_cone_add(
        vertices=40, radius1=1.9, radius2=1.35, depth=height * 0.4, location=(x, y, height * 0.64)
    )
    bpy.context.object.name = "Adult jacket"
    bpy.context.object.data.materials.append(jacket)
    grip = Vector((*stick_position, d["stick"] * 0.8))
    _limb("Adult arm", (x + 1, y - 0.8, height * 0.79), grip, 0.5, jacket)
    _limb("Adult resting arm", (x - 1.5, y, height * 0.8), (x - 2.3, y, height * 0.5), 0.5, jacket)
    for name, center, radius in [("Adult head", (x, y, height - 1.25), 1.25), ("Adult hand", grip, 0.65)]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=center)
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(skin)
        bpy.ops.object.shade_smooth()


def _limb(name, start, end, radius, finish) -> None:
    """Join two points with a round limb."""
    start, end = Vector(start), Vector(end)
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=(end - start).length, location=(start + end) / 2)
    limb = bpy.context.object
    limb.name = name
    limb.rotation_mode = "QUATERNION"
    limb.rotation_quaternion = (end - start).to_track_quat("Z", "Y")
    limb.data.materials.append(finish)
    bpy.ops.object.shade_smooth()


def assemble() -> None:
    """Check upright heights and project their tops onto the common ground."""
    d = dimensions()
    bark = material("Brown bark", (0.25, 0.10, 0.037), (5, 5, 1), 0.09)
    green = material("Pine leaves", (0.038, 0.32, 0.12), (5, 5, 5), 0.1)
    yellow = material("Measuring stick", (0.92, 0.49, 0.055), (2, 2, 0.5), 0.01)
    ground = material("Sandy garden path", (0.54, 0.37, 0.21), (5, 5, 5), 0.045)
    tree_position = (-8, 8)
    stick_position = (-30, -10)
    ground_mesh = box("Level sandy ground", (0, 0, -0.5), (d["ground_width"], 104, 1), ground, 0)
    stick = box("Metre reference stick", (*stick_position, d["stick"] / 2), (0.7, 0.7, d["stick"]), yellow, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.1, depth=d["trunk"], location=(*tree_position, d["trunk"] / 2))
    trunk = bpy.context.object
    trunk.name = "Tree trunk"
    trunk.data.materials.append(bark)
    for lower, upper, radius in [(0.32, 0.69, 1), (0.49, 0.84, 0.84), (0.65, 1, 0.67)]:
        center = d["tree"] * (lower + upper) / 2
        bpy.ops.mesh.primitive_cone_add(
            vertices=28,
            radius1=d["crown_radius"] * radius,
            depth=d["tree"] * (upper - lower),
            location=(*tree_position, center),
        )
        crown = bpy.context.object
        crown.name = "Conifer crown"
        crown.data.materials.append(green)

    ground_top = _bounds(ground_mesh)[2][1]
    measured_heights = _bounds(stick)[2][1], _bounds(crown)[2][1]
    upright = all(
        isclose(sum(axis) / 2, coordinate, abs_tol=0.0001)
        for obj, position in [(stick, stick_position), (trunk, tree_position), (crown, tree_position)]
        for axis, coordinate in zip(_bounds(obj)[:2], position, strict=True)
    )
    if not upright or _bounds(stick)[2][0] != ground_top or _bounds(trunk)[2][0] != ground_top:
        raise ValueError("Both uprights must stand on the same level ground")
    if _bounds(trunk)[2][1] <= d["tree"] * 0.32:
        raise ValueError("The trunk must reach the lowest crown")
    for height, expected in zip(measured_heights, (d["stick"], d["tree"]), strict=True):
        if not isclose(height, expected, abs_tol=0.0001):
            raise ValueError("Measured heights disagree with the model specification")
    if tree_position[1] - stick_position[1] <= d["crown_radius"] + 0.5:
        raise ValueError("Keep the full shadow lanes separate")

    _hold_stick(d, stick_position)

    # Project each measured height onto the shared floor with parallel rays.
    for slope in d["shadow_ratios"]:
        if slope <= 0 or any(
            x + length * slope >= _bounds(ground_mesh)[0][1]
            for (x, _), length in zip((stick_position, tree_position), measured_heights, strict=True)
        ):
            raise ValueError("Projected shadow tips must remain on the model ground")
        stick_shadow, tree_shadow = (height * slope for height in measured_heights)
        print(f"Projection verified at slope {slope:g}: stick {stick_shadow:g} cm, tree {tree_shadow:g} cm")

    # The opening casts a real directional render shadow at the middle geometry slope.
    key = bpy.data.lights.new("Directional sunlight", "SUN")
    key.energy = 3.2
    key.angle = 0.009
    sun = bpy.data.objects.new(key.name, key)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = Vector((d["shadow_ratios"][1], 0, -1)).to_track_quat("-Z", "Y").to_euler()
