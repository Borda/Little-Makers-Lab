"""Build the two rotatable window screen squares for the mesh waves card.

Purpose: Model the actual repeating strands and the single-corner pivot on the paper.
Scope: Make matching screen meshes and check their overlap at each of the three named guide heights. Stage the
    first turned pose in the opening. The scene illustrates the mask overlap with solid strands and room lighting.
Usage: Run make model mesh-waves or make render mesh-waves at the repository root.
Outputs: Add the sheets, tape, guide marks, white paper, worktop and lights to the scene and print measured geometry.
Failure: Raise ValueError if the meshes lose their common pivot or expose the shared observation area.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from itertools import product
from math import asin, degrees, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _screen(name, side, intervals, strand, thickness, origin, finish):
    """Make every crossed strand from level strips with clipped square edges."""
    vertices = []
    faces = []
    for i in range(intervals + 1):
        centre = i * side / intervals
        a, b = max(0, centre - strand / 2), min(side, centre + strand / 2)
        for corners in (
            [(a, -side, 0), (b, -side, 0), (b, 0, 0), (a, 0, 0)],
            [(0, -b, 0.001), (side, -b, 0.001), (side, -a, 0.001), (0, -a, 0.001)],
        ):
            faces.append(tuple(range(len(vertices), len(vertices) + 4)))
            vertices.extend(corners)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    screen = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(screen)
    screen.location = origin
    solidify = screen.modifiers.new("Plastic strand thickness", "SOLIDIFY")
    solidify.thickness = thickness
    return screen


def assemble() -> None:
    """Verify all listed guide positions before showing the first turned pose."""
    d = dimensions()
    side, intervals, strand = d["mesh_side"], d["mesh_intervals"], d["strand_width"]
    thickness = d["mesh_thickness"]
    paper_w, paper_d = d["paper"]
    paper_t = d["paper_thickness"]
    card = material("White paper", (0.95, 0.91, 0.85), (17, 18, 19), 0.001)
    box("White paper", (0.8, -0.9, paper_t / 2), (paper_w, paper_d, paper_t), card, 0)
    plastic = material("Charcoal grey window screen", (0.033, 0.045, 0.046), (24, 24, 24), 0.001, 0.49)
    fixed = _screen(
        "Lower screen", side, intervals, strand, thickness, (-side / 2, side / 2, paper_t + thickness), plastic
    )
    top = fixed.copy()
    top.name = "Upper rotating screen"
    bpy.context.collection.objects.link(top)
    tape_w, tape_l, tape_t = d["tape"]
    # The upper mesh rests on the two strips that hold the lower one.
    tape_z = fixed.location.z + 0.002
    top.location.z = tape_z + tape_t + thickness + 0.001
    tape = material("Yellow paper tape", (0.86, 0.6, 0.12), (17, 18, 19), 0.001)
    for x in (-side / 2 + tape_w / 2, side / 2 - tape_w / 2):
        box("Tape strip", (x, -side / 2 - tape_l / 6, tape_z + tape_t / 2), (tape_w, tape_l, tape_t), tape, 0)
        if tape_l * 2 / 3 > paper_d / 2 + 0.9 - side / 2:
            raise ValueError("The tape must stay on the paper")
        if abs(x) - tape_w / 2 < d["observation_side"] / 2:
            raise ValueError("The tape must stay outside the measured middle")

    if not 0 < strand < side / intervals:
        raise ValueError("The plastic strands must leave regular gaps")
    marks = material("Graphite guide marks", (0.05, 0.06, 0.07), (10, 10, 10), 0, 0.8)
    pad_left, pad_right = 0.8 - paper_w / 2, 0.8 + paper_w / 2
    pad_near, pad_far = -0.9 - paper_d / 2, -0.9 + paper_d / 2
    half_area = d["observation_side"] / 2
    drops = d["corner_drops"]
    for drop in drops:
        angle = -asin(drop / side)
        top.rotation_euler.z = angle
        bpy.context.view_layer.update()
        frame = top.matrix_world
        origin = frame @ Vector((0, 0, 0))
        free_corner = frame @ Vector((side, 0, 0))
        actual_drop = origin.y - free_corner.y
        if not (isclose(origin.x, fixed.location.x) and isclose(origin.y, fixed.location.y)):
            raise ValueError("The screens must turn around their common upper-left corner")
        if not isclose(actual_drop, drop, abs_tol=1e-5):
            raise ValueError("The upper right corner must reach the requested guide height")
        for u, v in product((0, side), (-side, 0)):
            corner = frame @ Vector((u, v, 0))
            if not (pad_left < corner.x < pad_right and pad_near < corner.y < pad_far):
                raise ValueError("Both meshes must stay on the white paper")
        inverse = frame.inverted()
        for x, y in product((-half_area, half_area), repeat=2):
            sample = inverse @ Vector((x, y, top.location.z))
            if not (0 < sample.x < side and -side < sample.y < 0 and max(abs(x), abs(y)) < side / 2):
                raise ValueError("All trials must show the same central patch through both meshes")
        tick_length = side / 5
        box(
            "Pencil height mark",
            (side / 2 + tick_length / 2, free_corner.y, paper_t + 0.001),
            (tick_length, 0.08, 0.002),
            marks,
            0,
        )
        print(f"Corner drop {actual_drop:g} cm: turn {abs(degrees(angle)):.2f}°, common {2 * half_area:g} cm square")

    top.rotation_euler.z = -asin(drops[1] / side)
    desk = material("Soft terracotta table", (0.49, 0.27, 0.18), (12, 12, 12), 0.004)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.07)
    light((-8, 5, 20), (0, 0, 0), 4300, 14)
    light((10, -9, 15), (0, 0, 0), 1900, 12)
    print(f"Mesh pitch {10 * side / intervals:.2f} mm, strand width {10 * strand:.2f} mm.")
