"""Roll the three paper columns and check their shared load.

Purpose: Give the family a scale view of the joined paper edges, cap and light cubes.
Scope: Read centimetres from out/geometry.json. Each single wall has a flush taped seam.
    The tape is a surface colour. Neither tape stiffness nor paper deformation is simulated.
Usage: Run make model paper-columns or make render paper-columns from the project root.
Outputs: Populate the Blender studio with three columns, showing the middle trial after one block.
Failure: Raise ValueError before saving if a column, cap or cube fails the dimensional checks.
Used by: The shared tabletop studio for the Structures chapter and the standalone lab card.
"""

from math import isclose, pi, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_fit(parts, x, height, width, d):
    """Measure the finished meshes from the table up, including the last allowed cube."""
    graph = bpy.context.evaluated_depsgraph_get()
    diameter = width / pi + d["paper_thickness"]
    if diameter >= d["cap_side"] or d["block"] > d["cap_side"]:
        raise ValueError("The square must cover the whole rim and support the cube")
    sizes = [(diameter, height), (d["cap_side"], d["cap_thickness"]), *[(d["block"], d["block"])] * 4]
    z = 0
    for part, (side, rise) in zip(parts, sizes, strict=True):
        obj = part.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
        limits = [(x - side / 2, x + side / 2), (-side / 2, side / 2), (z, z + rise)]
        for axis, (low, high) in zip(zip(*corners), limits, strict=True):
            if not isclose(min(axis), low, abs_tol=0.00001) or not isclose(max(axis), high, abs_tol=0.00001):
                raise ValueError(f"{part.name} out of position: {min(axis)} to {max(axis)}, expected {low} to {high}")
        z += rise
    print(f"Column fit: height {height:g}, strip {width:g}, outer diameter {diameter:.3f}, stack top {z:g} cm")


def assemble() -> None:
    """Check all six trials and leave a single centred load in the illustration."""
    d = dimensions()
    narrow, middle, wide = d["widths"]
    if not 0 < narrow < middle < wide or d["short_height"] * 2 != d["height"]:
        raise ValueError("Use three increasing widths and halve the height for the challenge")
    paper = material("Turquoise paper", (0.015, 0.53, 0.56), (26, 26, 26), 0.005)
    tape = material("Yellow tape", (1, 0.62, 0.04), (12, 12, 12), 0.003, 0.38)
    card = material("Kraft card", (0.62, 0.33, 0.13), (11, 12, 22), 0.018)
    coral = material("Coral paint", (0.95, 0.11, 0.035), (7, 7, 1), 0.012)
    side, thickness, block = d["cap_side"], d["cap_thickness"], d["block"]
    cap = box("Card square", (0, 0, 0), (side, side, thickness), card, 0.025)
    cubes = [box("Light cube", (0, 0, 0), (block,) * 3, coral, 0.15) for _ in range(4)]
    for height in (d["short_height"], d["height"]):
        for x, width in ((-13, narrow), (13, wide), (0, middle)):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=128, radius=width / tau, depth=height, end_fill_type="NOTHING", location=(x, 0, height / 2)
            )
            wall = bpy.context.object
            wall.name = f"Paper strip {width} cm"
            wall.data.materials.append(paper)
            wall.data.materials.append(tape)
            for face in wall.data.polygons:
                face.use_smooth = True
                if face.center.y < 0 and abs(face.center.x) < 0.55:
                    face.material_index = 1
            shell = wall.modifiers.new("Single paper wall", "SOLIDIFY")
            shell.thickness = d["paper_thickness"]
            shell.offset = 0
            cap.location = (x, 0, height + thickness / 2)
            for level, cube in enumerate(cubes):
                cube.location = (x, 0, height + thickness + (level + 0.5) * block)
            _check_fit([wall, cap, *cubes], x, height, width, d)
            if height == d["short_height"]:
                bpy.data.objects.remove(wall, do_unlink=True)

    for cube, (x, y) in zip(cubes[1:], [(-8, -4), (5, -4), (10, -5)], strict=True):
        cube.location = (x, y, block / 2)
    surface = material("Slate tabletop", (0.055, 0.105, 0.17), (1, 6, 8), 0.01)
    box("Table", (0, 0, -1), (200, 200, 2), surface, 0.1)
    light((-30, -32, 46), (0, 0, 9), 21000, 25)
    light((25, 4, 33), (0, 0, 9), 11000, 19)
