"""Place matched thermometer probes beneath black and white paper on a cardboard base.

Purpose: Illustrate the sunlight comparison with the probe sensors under their paper centres.
Scope: Match paper size, probe contact, support clearance and projection of the two readable
    displays. The scene uses centimetres and shows only the equipment geometry.
Usage: Run make model dark-surface or make render dark-surface from the project root.
Outputs: Supply the scene to the shared studio and report the paper spacing and measured sensor fit.
Failure: Raise ValueError if either sheet overhangs its board or obstructs its display, or if sensor contact fails.
Used by: Standalone geometry and illustrated proof builds in both languages.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished world-space mesh bounds in the studio's centimetres."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = obj.evaluated_get(graph)
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def assemble() -> None:
    """Set up and check both sensing positions, then frame them against a bright worktop."""
    d = dimensions()
    _, _, deck_height = d["deck"]
    edge, thickness = d["sheet_edge"], d["sheet_thickness"]
    spacing = edge + d["sheet_gap"]
    sheet_y = d["sheet_y"]
    radius, length = d["probe_radius"], d["probe_length"]
    body_width, body_depth, body_height = d["body"]
    brown = material("Reused cardboard", (0.66, 0.37, 0.14), (3, 10, 5), 0.018)
    board = box("Cardboard base", (0, 0, deck_height / 2), d["deck"], brown, 0.12)
    plastic = material("Sea blue thermometer plastic", (0.062, 0.4, 0.48), (5, 5, 5), 0.005, 0.4)
    display = material("Meter display", (0.067, 0.12, 0.11), (5, 5, 5), 0.004, 0.24)
    metal = material("Steel probes", (0.55, 0.61, 0.66), (3, 3, 3), 0.004, 0.27)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    tape = material("Yellow paper tape", (0.78, 0.45, 0.01), (6, 6, 6), 0.009)
    papers = (
        material("Black paper", (0.018, 0.020, 0.025), (18, 18, 18), 0.012),
        material("White paper", (0.93, 0.93, 0.88), (18, 18, 18), 0.012),
    )
    deck = _bounds(board)
    starts = []
    for side, paper in zip((-1, 1), papers, strict=True):
        x = side * spacing / 2
        sheet_z = deck_height + 2 * radius + thickness / 2
        sheet = box("Paper", (x, sheet_y, sheet_z), (edge, edge, thickness), paper, 0.012)
        # Fold each tape strip from the raised sheet down to the board.
        back = sheet_y + edge / 2
        paper_top = sheet_z + thickness / 2
        tape_path = ((back - 0.78, paper_top), (back, paper_top), (back + 0.5, deck_height), (back + 1.15, deck_height))
        if tape_path[-1][0] >= deck[1][1]:
            raise ValueError("The folded tape must land inside the cardboard")
        for offset in (-3.4, 3.4):
            # Give the strip a finite surface above the contacted meshes so
            # coplanar faces do not compete for visibility in the render.
            tape_thickness = 0.018
            vertices = [(x + offset + dx, y, z + tape_thickness) for y, z in tape_path for dx in (-0.55, 0.55)]
            mesh = bpy.data.meshes.new("Folded tape")
            mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in (0, 2, 4)])
            mesh.update()
            tab = bpy.data.objects.new("Folded tape", mesh)
            bpy.context.collection.objects.link(tab)
            mesh.materials.append(tape)
            backing = tab.modifiers.new("Tape thickness", "SOLIDIFY")
            backing.thickness = tape_thickness
            backing.offset = -1
        start = sheet_y - length
        z = deck_height + radius
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48, radius=radius, depth=length, location=(x, start + length / 2, z), rotation=(pi / 2, 0, 0)
        )
        probe = bpy.context.object
        probe.name = "Probe"
        probe.data.materials.append(metal)
        for face in probe.data.polygons:
            face.use_smooth = len(face.vertices) == 4
        # The strip marks half the paper's edge, so it stops the probe with its tip at the centre.
        mark_depth = length - edge / 2 - 0.2
        mark_y = sheet_y - edge / 2 - mark_depth / 2
        mark = box("Tape mark", (x, mark_y, deck_height + 0.17), (0.9, mark_depth, 0.34), tape, 0.03)
        body_y = start - body_depth / 2
        body_z = deck_height + body_height / 2
        body = box("Thermometer", (x, body_y, body_z), d["body"], plastic, 0.15)
        box("Display", (x, body_y - 0.17, deck_height + body_height), (body_width * 0.7, 1.65, 0.045), display, 0.08)
        sheet_box, probe_box, body_box = map(_bounds, (sheet, probe, body))
        starts.append(sheet_box[0])
        if not all(
            deck[i][0] < obj[i][0] < obj[i][1] < deck[i][1] for i in (0, 1) for obj in (sheet_box, body_box, probe_box)
        ):
            raise ValueError("Both assemblies must fit on the actual cardboard base")
        # A matched contact at the sensing end isolates paper colour from sensor placement.
        if (
            not isclose(probe_box[2][1], sheet_box[2][0], abs_tol=0.00001)
            or not isclose(probe_box[1][1], sum(sheet_box[1]) / 2, abs_tol=0.00001)
            or not isclose(sum(probe_box[0]), sum(sheet_box[0]), abs_tol=0.00001)
            or not isclose(probe_box[1][0], body_box[1][1], abs_tol=0.00001)
            or body_box[1][1] >= sheet_box[1][0]
        ):
            raise ValueError("Matching sensor tips must touch the paper centres while the displays stay uncovered")
        if not isclose(_bounds(mark)[1][1], sheet_box[1][0], abs_tol=0.00001):
            raise ValueError("The tape mark must end at the near edge of the paper")
        clearance = sheet_box[1][0] - body_box[1][1]
        print(f"{paper.name}: {edge:g} cm square, tip centred at underside, {clearance:.2f} cm to display housing")
    gap = starts[1][0] - starts[0][1]
    if not isclose(gap, d["sheet_gap"], abs_tol=0.00001):
        raise ValueError("The paper sheets must sit apart")
    print(f"Paper separation: {gap:g} cm on {d['deck'][0]:g} × {d['deck'][1]:g} cm cardboard")
    tabletop = material("Window-side sage counter", (0.22, 0.37, 0.3), (8, 8, 8), 0.004)
    box("Counter", (0, 0, -1), (160, 160, 2), tabletop, 0)
    light((-13, -10, 22), (0, 0, 0), 1200, 15)
    light((10, 15, 16), (0, 0, 0), 6300, 6.5)
