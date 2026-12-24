"""Assemble three paper laminates around threads and align their starter slits.

Purpose: Check the controls for a tabletop tear comparison and provide a model of its three finished specimens.
Scope: Read centimetres from out/geometry.json and show identical slits through matching paper squares, with and without
    two embedded threads. The scene uses a small visible gap to indicate the scissor cuts.
Usage: Run make model paper-composite from the repository root or use the illustrated lab build for the opening.
Outputs: Provide the shared studio with a scene and report slit, thread clearance and envelope checks.
Failure: Raise an error if the specimens differ in size or slit geometry, or if any thread intersects a starter slit.
Used by: The paper-composite card and geometry verification. Crack paths require a separate physical observation.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _paper(d: dict, x: float, z: float, finish):
    """Make one paper blank with a centred starter slit entering the nearest side."""
    half = d["side"] / 2
    slit = d["slit_display_gap"] / 2
    tip = -half + d["starter_slit"]
    xy = [
        (-half, -half),
        (-slit, -half),
        (slit, -half),
        (half, -half),
        (-half, tip),
        (-slit, tip),
        (slit, tip),
        (half, tip),
        (-half, half),
        (-slit, half),
        (slit, half),
        (half, half),
    ]
    mesh = bpy.data.meshes.new("Paper blank with starter slit")
    mesh.from_pydata(
        [(px, py, 0) for px, py in xy],
        [],
        [(0, 1, 5, 4), (2, 3, 7, 6), (4, 5, 9, 8), (5, 6, 10, 9), (6, 7, 11, 10)],
    )
    mesh.update()
    paper = bpy.data.objects.new("Slit paper square", mesh)
    bpy.context.collection.objects.link(paper)
    paper.location = (x, 0, z)
    paper.data.materials.append(finish)
    thickness = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    thickness.thickness = d["paper_thickness"]
    thickness.offset = 1
    return paper


def _thread(d: dict, x: float, y: float, z: float, across: bool, finish):
    """Lay a short cotton thread along one side of the square."""
    rotation = (0, pi / 2, 0) if across else (pi / 2, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=16, radius=d["thread_diameter"] / 2, depth=d["thread_length"], location=(x, y, z), rotation=rotation
    )
    thread = bpy.context.object
    thread.name = "Cotton thread"
    thread.data.materials.append(finish)
    return thread


def _letter(d: dict, value: str, x: float, z: float, finish):
    """Write the sample letter in the upper left corner of the top sheet."""
    half = d["side"] / 2
    bpy.ops.object.text_add(location=(x - half + 0.35, half - 1.75, z))
    label = bpy.context.object
    label.name = f"Pencil letter {value}"
    label.data.body = value
    label.data.size = 2
    label.data.materials.append(finish)
    return label


def _bounds(obj):
    """Measure finished mesh bounds in world coordinates."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = obj.evaluated_get(graph)
    return [(min(axis), max(axis)) for axis in zip(*(mesh.matrix_world @ Vector(v) for v in mesh.bound_box))]


def assemble() -> None:
    """Place plain, cross-threaded and parallel-threaded coupons and check their geometry."""
    d = dimensions()
    side, paper = d["side"], d["paper_thickness"]
    radius, offset = d["thread_diameter"] / 2, d["thread_offset"]
    finish = material("Natural white paper", (0.94, 0.90, 0.78), (24, 25, 30), 0.002)
    # A pale line on the top sheet stands for the thread that shows through thin paper.
    trace = material("Pale violet paper", (0.42, 0.34, 0.66), (24, 25, 30), 0)
    graphite = material("Graphite pencil", (0.05, 0.05, 0.07), (20, 20, 20), 0, 0.7)
    cotton = material("Indigo cotton", (0.04, 0.19, 0.31), (11, 28, 17), 0.004)
    for index, variant in enumerate(("Plain", "Across", "Parallel"), start=-1):
        x = index * d["pitch"]
        # The local gap represents the thin glue seam or the thickness at a thread.
        layer_gap = d["glue_thickness"] if index == -1 else 2 * radius
        lower = _paper(d, x, 0, finish)
        upper = _paper(d, x, paper + layer_gap, finish)
        _letter(d, "ABC"[index + 1], x, 2 * paper + layer_gap + 0.002, graphite)
        bpy.context.view_layer.update()
        for square in (lower, upper):
            sx, sy, sz = _bounds(square)
            tip = square.data.vertices[5].co.y
            checks = (
                (sx[1] - sx[0], side),
                (sy[1] - sy[0], side),
                (sz[1] - sz[0], paper),
                (tip - sy[0], d["starter_slit"]),
            )
            if not all(isclose(actual, expected, abs_tol=0.00001) for actual, expected in checks):
                raise ValueError(f"{variant} paper mesh does not match the common square and slit")
        if index != -1:
            across = index == 0
            thread_z = paper + radius
            for sign in (-1, 1):
                thread_x, thread_y = (x, sign * offset) if across else (x + sign * offset, 0)
                length, width = d["thread_length"], 2 * d["thread_diameter"]
                size = (length, width, 0.004) if across else (width, length, 0.004)
                box("Thread showing through", (thread_x, thread_y, 2 * paper + layer_gap + 0.002), size, trace, 0)
                tx, ty, tz = _bounds(_thread(d, thread_x, thread_y, thread_z, across, cotton))
                longitudinal = tx if across else ty
                slit_clearance = (
                    ty[0] - tip if across else min(abs(tx[0] - x), abs(tx[1] - x)) - d["slit_display_gap"] / 2
                )
                if not (
                    x - side / 2 < tx[0] < tx[1] < x + side / 2
                    and -side / 2 < ty[0] < ty[1] < side / 2
                    and slit_clearance > 0
                    and isclose(longitudinal[1] - longitudinal[0], d["thread_length"], abs_tol=0.00001)
                    and isclose(tz[0], _bounds(lower)[2][1], abs_tol=0.00001)
                    and isclose(tz[1], _bounds(upper)[2][0], abs_tol=0.00001)
                ):
                    raise ValueError(f"{variant} thread must fit between the sheets and clear the starter slit")
                print(
                    f"{variant} thread fit: {longitudinal[1] - longitudinal[0]:g} cm, slit clearance {slit_clearance:.3f} cm"
                )
        print(f"{variant} square fit: {side:g} × {side:g} cm, {d['starter_slit']:g} cm slit")
    table = material("Muted aubergine tabletop", (0.23, 0.14, 0.27), (10, 10, 10), 0.014)
    box("Table", (0, 0, -0.5), (150, 100, 1), table, 0)
    light((-20, -12, 27), (0, 0, 0), 7800, 18)
    light((17, 15, 23), (0, 0, 0), 4100, 15)
