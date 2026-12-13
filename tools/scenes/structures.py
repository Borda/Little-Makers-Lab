"""Set the paper bridge between two more ways of spanning an opening.

Purpose: Illustrate the structures chapter with three experiments on one tabletop.
Scope: Keep the assembled bridge, books and test block at their checked positions. The paper columns and wooden
    arch are illustrative props in centimetres. This still life does not establish how much weight any structure
    can hold.
Usage: Call compose with the active Blender scene after loading the paper bridge.
Outputs: Add the two constructions and reframe the camera in memory. The caller controls output paths, resolution
    and rendering.
Failure: Blender errors propagate to the chapter builder.
Used by: The illustrated edition of the structures chapter.
"""

from math import cos, pi, sin, tan

import bpy
from studio import box, frame, material


def _columns(coral, teal, gold, birch, blue):
    """Stand four rolled sheets beneath a thin board carrying a test block."""
    for x, y, paper in [(-32.8, 4, coral), (-23.8, 4, gold), (-32.8, 10, gold), (-23.8, 10, teal)]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96, radius=2, depth=12, end_fill_type="NOTHING", location=(x, y, 6)
        )
        tube = bpy.context.object
        tube.name = "Rolled paper"
        tube.data.materials.append(paper)
        tube.modifiers.new("Sheet thickness", "SOLIDIFY").thickness = 0.045
    # A spare roll shows the hollow cross-section hidden under the board.
    spare = tube.copy()
    bpy.context.collection.objects.link(spare)
    spare.location = (-27, -10.6, 2)
    spare.rotation_euler = (pi / 2, 0, 0.9)
    box("Load platform", (-28.3, 7, 12.25), (16, 11.5, 0.5), birch, 0.06)
    block = box("Column test block", (-28.3, 7, 14), (3, 3, 3), blue, 0.09)
    block.rotation_euler.z = 0.28


def _arch(coral, teal, gold, birch, blue):
    """Cut radial joints so neighbouring blocks meet along their entire faces."""
    x, y = 29.1, 6
    inner, outer = 5, 8.5
    radius = (inner + outer) / 2
    for side in (-1, 1):
        for level, wood in enumerate((teal, birch)):
            box("Pier", (x + side * radius, y, 1.75 + 3.5 * level), (3.5, 4, 3.5), wood, 0.11)

    for offset, rotation, wood in [(-3.5, -0.24, gold), (2.1, 0.3, coral)]:
        spare = box("Spare block", (x + offset, -9 + offset * 0.38, 1.75), (3.5, 4, 3.5), wood, 0.11)
        spare.rotation_euler.z = rotation

    colours = (gold, coral, birch, blue, gold, blue, birch, coral, gold)
    step = pi / len(colours)
    for index, wood in enumerate(colours):
        angle = (index + 0.5) * step
        center = (x + radius * cos(angle), y, 7 + radius * sin(angle))
        wedge = box("Arch block", center, (1, 4, outer - inner), wood, 0.10)
        # Scale each tangential edge to meet the two radial cut planes.
        for vertex in wedge.data.vertices:
            vertex.co.x *= 2 * (radius + vertex.co.z) * tan(step / 2)
        wedge.rotation_euler.y = pi / 2 - angle


def compose(scene: bpy.types.Scene) -> None:
    """Frame the gap head-on so the two book supports remain equally visible."""
    coral = material("Coral", (0.86, 0.085, 0.036), (3, 12, 12), 0.014)
    teal = material("Turquoise", (0.012, 0.47, 0.4), (3, 12, 12), 0.014)
    gold = material("Marigold", (1, 0.44, 0.012), (3, 12, 12), 0.014)
    birch = material("Birch", (0.85, 0.59, 0.31), (0.65, 12, 12), 0.019)
    blue = bpy.data.materials["Stained beech"]
    _columns(coral, teal, gold, birch, blue)
    _arch(coral, teal, gold, birch, blue)

    frame(scene, (0, -105, 60), (0, 3, 4.5), lens=53)
