"""Build the pair of open paper straws and their starting marks.

Purpose: Show where the inward ends start for each attempt to join the straws.
Scope: Read centimetres from the prepared out/geometry.json and place both tubes
    on and above a sheet of paper. The one-eye and two-eye trials share the same geometry.
    The three static poses describe alignment only. They predict no visual performance.
Usage: Run make model depth-perception or make render depth-perception at the project root.
Outputs: Add the table, sheet, marks, resting straws and lights to the shared Blender scene.
Failure: Raise ValueError if the marks fail to fit or the straw rims miss their targets.
Used by: tools/studio.py when building the model and the illustrated lab opening.
"""

from math import cos, hypot, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _straw(d, ink, paper):
    """Wrap coloured bands around an open tube, leaving both end faces square."""
    half, radius = d["length"] / 2, d["diameter"] / 2
    bore = radius - d["wall"]
    if not 0 < bore < radius < half / 8:
        raise ValueError("Check the straw wall, diameter and length")
    points, faces = [], []
    # Tilt only the internal colour boundaries to suggest diagonally printed paper.
    for i in range(64):
        angle = tau * i / 64
        y, z = sin(angle), cos(angle)
        profile = [(-half, bore), (-half, radius)]
        profile.extend((half * (2 * j / 15 - 1) + y * radius * 0.65, radius) for j in range(1, 15))
        profile.extend([(half, radius), (half, bore)])
        count = len(profile)
        for j, (x, r) in enumerate(profile):
            points.append((x, r * y, r * z))
            a, b = i * count + j, i * count + (j + 1) % count
            faces.append((a, b, (b + count) % (64 * count), (a + count) % (64 * count)))
    mesh = bpy.data.meshes.new("Paper tube")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(paper)
    mesh.materials.append(ink)
    for face in mesh.polygons:
        segment = face.index % count
        if 1 <= segment <= 15:
            face.material_index = segment % 2
            face.use_smooth = True
    tube = bpy.data.objects.new(ink.name, mesh)
    bpy.context.collection.objects.link(tube)
    return tube


def assemble() -> None:
    """Check that the facing rims start above the dots and meet over the midpoint."""
    d = dimensions()
    width, depth, thickness = d["sheet"]
    gap, radius = d["gap"], d["dot_radius"]
    if not 0 < 2 * radius < gap or gap + 2 * radius > width or 2 * radius > depth or d["lift"] <= 0:
        raise ValueError("Leave room for two separate dots on the sheet and air under the straws")
    desk = material("Slate", (0.036, 0.12, 0.21), (3, 3, 3), 0.016)
    paper = material("Ivory paper", (0.95, 0.88, 0.73), (16, 16, 16), 0.009)
    wax = material("Orange wax", (0.78, 0.2, 0.012), (9, 9, 9), 0.035)
    box("Desk", (0, 0, -1), (120, 110, 2), desk, 0.2)
    box("Sheet", (0, 0, thickness / 2), (width, depth, thickness), paper, 0)
    pairs = []
    for side, name, colour in [(-1, "Jade", (0.002, 0.35, 0.32)), (1, "Coral", (0.92, 0.047, 0.018))]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=radius, depth=0.01, location=(side * gap / 2, 0, thickness + 0.005)
        )
        dot = bpy.context.object
        dot.name = "Start"
        dot.data.materials.append(wax)
        tube = _straw(d, material(name, colour, (16, 16, 16), 0.008), paper)
        pairs.append((side, dot, tube))

    def check(label, actual, expected):
        """Allow for Blender's single-precision mesh coordinates in centimetres."""
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    # Check the touch and the lifted start, then leave the resting start in the saved scene.
    for separation, lift in ((0, d["lift"]), (gap, d["lift"]), (gap, 0)):
        for side, dot, tube in pairs:
            tube.location.x = side * (d["length"] + separation) / 2
            tube.location.z = thickness + lift + d["diameter"] / 2
        bpy.context.view_layer.update()
        for side, dot, tube in pairs:
            vertices = [tube.matrix_world @ v.co for v in tube.data.vertices]
            tip = min(v.x for v in vertices) if side > 0 else max(v.x for v in vertices)
            check("End position", tip, dot.matrix_world.translation.x if separation else 0)
            check("Length", max(v.x for v in vertices) - min(v.x for v in vertices), d["length"])
            check("Centred over dots", (min(v.y for v in vertices) + max(v.y for v in vertices)) / 2, dot.location.y)
            check("Paper clearance", min(v.z for v in vertices) - thickness, lift)
            check("Diameter", max(v.z for v in vertices) - min(v.z for v in vertices), d["diameter"])
            bore = min(hypot(v.y, v.z - tube.location.z) for v in vertices)
            check("Inside radius", bore, d["diameter"] / 2 - d["wall"])
        print(f"Straw ends {separation:g} cm apart, paper clearance {lift:g} cm")
    light((-20, -23, 36), (0, 0, 0), 14500, 21)
    light((25, 16, 28), (0, 0, 0), 7700, 24)
