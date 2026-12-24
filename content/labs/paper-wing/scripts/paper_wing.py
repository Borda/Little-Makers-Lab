"""Assemble the paper wing between two books and measure its level and tilted positions.

Purpose: Check the grip, the free length, the tilt that a third book gives and the start mark for the fan.
Scope: Read centimetres from out/geometry.json. The droop of the free paper is a nominal curve.
    Airflow, paper stiffness and the movement of the tip remain empirical.
Usage: Run make model paper-wing or make lab paper-wing from the repository root.
Outputs: Add the wing, three books, tape mark, cardboard fan and table to the current Blender scene.
Failure: Reject a weak grip, a wing over the table, an unequal tilt or a book past the edge before saving.
Used by: The paper-wing model check and the opening render in the illustrated edition.
"""

from itertools import pairwise
from math import asin, cos, degrees, isclose, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

TILTS = {"level": 0, "edge at the mark up": 1, "edge at the mark down": -1}


def _book(name, center, d, binding, pages):
    """Build one closed book with its spine along the left side."""
    length, width, thickness = d["book_width"], d["book_length"], d["book_thickness"]
    x, y, z = center
    cover = 0.18
    return [
        box(f"{name} lower cover", (x, y, z + cover / 2), (length, width, cover), binding, 0.05),
        box(f"{name} upper cover", (x, y, z + thickness - cover / 2), (length, width, cover), binding, 0.05),
        box(f"{name} spine", (x - length / 2 + 0.1, y, z + thickness / 2), (0.2, width, thickness), binding, 0.05),
        box(
            f"{name} pages",
            (x + 0.05, y, z + thickness / 2),
            (length - 0.5, width - 0.5, thickness - 0.36),
            pages,
            0.02,
        ),
    ]


def _wing(d, height, paper):
    """Lay the gripped end flat and let the free length droop without stretching it."""
    free = d["wing_length"] - d["grip_depth"]
    bend = 2 * d["wing_droop"] / free**2
    count = 30
    spine = [(d["grip_depth"], height), (0, height)]
    y, z = 0.0, height
    for i in range(count):
        angle = bend * (i + 0.5) * free / count
        y -= cos(angle) * free / count
        z -= sin(angle) * free / count
        spine.append((y, z))
    half = d["wing_chord"] / 2
    mesh = bpy.data.meshes.new("Paper wing")
    mesh.from_pydata(
        [(x, y, z) for y, z in spine for x in (-half, half)],
        [],
        [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(spine) - 1)],
    )
    wing = bpy.data.objects.new("Paper wing", mesh)
    bpy.context.collection.objects.link(wing)
    wing.data.materials.append(paper)
    skin = wing.modifiers.new("Paper thickness", "SOLIDIFY")
    skin.thickness, skin.offset = d["paper_thickness"], 0
    return wing


def _check(d, wing, stack):
    """Measure the paper and compare the three presentations with the same books."""
    points = [v.co.copy() for v in wing.data.vertices]
    near = points[::2]
    length = sum((b - a).length for a, b in pairwise(near))
    if not isclose(length, d["wing_length"], abs_tol=0.001):
        raise ValueError("The drooping paper no longer has its cut length")
    if not isclose(near[0].y, d["grip_depth"], abs_tol=0.001):
        raise ValueError("The books must hold the marked end of the wing")
    front = min((obj.matrix_world @ Vector(c)).y for obj in stack for c in obj.bound_box)
    if front < -0.001:
        raise ValueError("A book sticks out past the table edge")

    # The stack turns about its far lower edge, which stays on the table.
    arm = d["book_width"] - d["prop_overlap"]
    angle = asin(d["book_thickness"] / arm)
    tips = {}
    for name, side in TILTS.items():
        pivot = Vector((side * d["book_width"] / 2, 0, 0))
        turn = Matrix.Translation(pivot) @ Matrix.Rotation(side * angle, 4, "Y") @ Matrix.Translation(-pivot)
        left, right = turn @ points[-2], turn @ points[-1]
        rise = left.z - right.z
        if not isclose(rise, side * d["wing_chord"] * sin(angle), abs_tol=0.001):
            raise ValueError("The edge facing the fan is tilted the wrong way")
        tips[name] = (left.z + right.z) / 2
        print(
            f"{name}: {degrees(side * angle):.1f} degrees, edge at the mark {rise:+.2f} cm, tip {tips[name]:.2f} cm high"
        )
    if any(p.y > 0.001 for p in points[4:]):
        raise ValueError("The free paper must hang past the table edge, where it can move both ways")
    if not isclose(tips["edge at the mark up"], tips["edge at the mark down"], abs_tol=0.01):
        raise ValueError("Both tilts must hold the wing at the same height")
    print(
        f"Wing fit verified: {length:.2f} x {d['wing_chord']:g} cm paper, {d['grip_depth']:g} cm held, "
        f"{length - d['grip_depth']:.2f} cm free, books {front:.2f} cm behind the table edge"
    )


def assemble() -> None:
    """Hold the wing between two books at the table edge and lay out the fan and the third book."""
    d = dimensions()
    if not (0 < d["grip_depth"] < d["wing_length"] / 2 and 0 < d["prop_overlap"] < d["book_width"] / 2):
        raise ValueError("The books must hold the wing and leave its tip free")
    teal = material("Teal book cloth", (0.02, 0.25, 0.27), (18, 18, 13), 0.006)
    blue = material("Blue book cloth", (0.06, 0.16, 0.38), (18, 18, 13), 0.006)
    red = material("Red book cloth", (0.50, 0.07, 0.045), (18, 18, 13), 0.006)
    pages = material("Book page edges", (0.80, 0.73, 0.58), (1, 1, 34), 0.004)
    paper = material("Yellow paper", (0.90, 0.50, 0.06), (17, 17, 17), 0.003)
    thickness, deep = d["book_thickness"], d["book_length"] / 2
    gap = d["paper_thickness"]
    stack = _book("Lower book", (0, deep, 0), d, teal, pages)
    stack += _book("Upper book", (0, deep, thickness + gap), d, blue, pages)
    wing = _wing(d, thickness + gap / 2, paper)
    bpy.context.view_layer.update()
    _check(d, wing, stack)

    # The third book waits beside the stack and the fan lies ready behind the mark.
    _book("Third book", (19, deep + 2, 0), d, red, pages)
    mark = -d["wing_chord"] / 2 - d["mark_distance"]
    tape = material("Red masking tape", (0.72, 0.10, 0.05), (9, 9, 9), 0.004)
    box("Tape mark", (mark, 1.5, 0.015), (1, 3, 0.03), tape, 0)
    cardboard = material("Fan cardboard", (0.46, 0.26, 0.11), (8, 8, 19), 0.011)
    fan = box("Cardboard fan", (mark + 3, 13, 0.15), (d["fan_width"], d["fan_length"], 0.3), cardboard, 0.06)
    fan.rotation_euler.z = 0.12
    wood = material("Pale wooden tabletop", (0.50, 0.56, 0.60), (9, 9, 9), 0.01)
    box("Table", (0, 40, -1.5), (150, 80, 3), wood, 0.2)
    floor = material("Pale floor", (0.55, 0.60, 0.62), (4, 4, 4), 0.004)
    box("Floor", (0, 40, -70.5), (420, 420, 1), floor, 0)
    light((-10, -40, 45), (0, 0, 2), 15000, 30)
    light((-35, 25, 40), (0, 0, 2), 9000, 32)
