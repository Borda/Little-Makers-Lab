"""Assemble the carton plane with its paper wing and measure its level and tilted positions.

Purpose: Check the two slits, the free length, the tilt that one book gives and the start mark for the fan.
Scope: Read centimetres from out/geometry.json. The droop of the free paper is a nominal curve.
    Airflow, paper stiffness, slit friction and the movement of the tip remain empirical.
Usage: Run make model paper-wing or make lab paper-wing from the repository root.
Outputs: Add the carton plane, wing, book, tape mark, cardboard fan and table to the current Blender scene.
Failure: Reject a slit off the middle, ballast at the slits, a wing over the table or unequal tilts before saving.
Used by: The paper-wing model check and the opening render in the illustrated edition.
"""

from itertools import pairwise
from math import asin, cos, degrees, isclose, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

TILTS = {"level": 0, "nose up": 1, "nose down": -1}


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


def _solid(name, points, faces, finish, thickness):
    """Give a flat or bent sheet its real thickness."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    sheet = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sheet)
    sheet.data.materials.append(finish)
    skin = sheet.modifiers.new("Card thickness", "SOLIDIFY")
    skin.thickness, skin.offset = thickness, 0
    return sheet


def _wing(d, paper):
    """Lay the held part flat through both slits and let the free length droop without stretching it."""
    free, height = d["free_length"], d["slit_height"]
    bend = 2 * d["wing_droop"] / free**2
    count = 30
    spine = [(d["wing_length"] - free, height), (0, height)]
    y, z = 0.0, height
    for i in range(count):
        angle = bend * (i + 0.5) * free / count
        y -= cos(angle) * free / count
        z -= sin(angle) * free / count
        spine.append((y, z))
    half = d["wing_chord"] / 2
    return _solid(
        "Yellow card wing",
        [(x, y, z) for y, z in spine for x in (-half, half)],
        [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(spine) - 1)],
        paper,
        d["paper_thickness"],
    )


def _plane(d, paper):
    """Build the lying carton with its cap as the nose, a folded tail fin and a strip of windows."""
    length, height, depth = d["body_length"], d["body_height"], d["body_depth"]
    white = material("White milk carton paper", (0.80, 0.84, 0.86), (5, 5, 5), 0.001)
    blue = material("Blue printed paper", (0.05, 0.22, 0.55), (5, 5, 5), 0.001)
    cap = material("Red cap plastic", (0.70, 0.05, 0.03), (6, 6, 6), 0.002)
    body = box("Milk carton body", (0, depth / 2, height / 2), (length, depth, height), white, 0.12)
    box("Blue carton band", (0, -0.004, 1.1), (length - 0.4, 0.02, 1.4), blue, 0)
    turn = (0, radians(90), 0)
    center = (-length / 2 - d["cap_length"] / 2, depth / 2, height / 2)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=d["cap_diameter"] / 2, depth=d["cap_length"], location=center, rotation=turn
    )
    nose = bpy.context.object
    nose.name = "Carton cap nose"
    nose.data.materials.append(cap)
    rim = nose.modifiers.new("Rounded cap", "BEVEL")
    rim.width, rim.segments = 0.25, 5

    # The fin stands on the middle of the roof, flush with the tail. Its foot lies towards the wing.
    end, middle, top = length / 2, depth / 2, height + 0.02
    wide, tall, foot = d["fin_width"], d["fin_height"], d["fin_foot"]
    points = [
        (end - wide, middle, top),
        (end, middle, top),
        (end, middle, top + tall),
        (end - wide / 2, middle, top + tall),
        (end - wide, middle - foot, top),
        (end, middle - foot, top),
    ]
    _solid("Yellow card tail fin", points, [(0, 1, 2, 3), (0, 4, 5, 1)], paper, d["paper_thickness"])
    tape = material("Clear yellow tape", (0.85, 0.62, 0.18), (9, 9, 9), 0.002)
    box("Fin tape", (end - wide / 2, middle - foot, top + 0.02), (wide - 0.6, 1.5, 0.02), tape, 0)

    # The windows lie flat against the wall above the wing.
    level = height - 0.6 - d["window_height"] / 2
    box("Window strip card", (0, -0.013, level), (d["window_length"], 0.025, d["window_height"]), paper, 0)
    glass = material("Blue window ink", (0.03, 0.20, 0.50), (9, 9, 9), 0)
    for i in range(5):
        box("Drawn window", ((i - 2) * 1.9, -0.03, level), (1.1, 0.01, 1.2), glass, 0)
    return body


def _check(d, wing):
    """Measure the paper and compare the three positions of the same plane."""
    points = [v.co.copy() for v in wing.data.vertices]
    length = sum((b - a).length for a, b in pairwise(points[::2]))
    if not isclose(length, d["wing_length"], abs_tol=0.001):
        raise ValueError("The drooping paper no longer has its cut length")
    behind = points[0].y - d["body_depth"]
    if behind < 0.5:
        raise ValueError("The wing must pass through both slits")
    if any(p.y > 0.001 for p in points[4:]):
        raise ValueError("The free paper must hang past the table edge, where it can move both ways")
    if not isclose(d["slit_from_nose"] + d["wing_chord"] / 2, d["body_length"] / 2, abs_tol=0.001):
        raise ValueError("The slits must lie in the middle so that both sides carry the same mark")
    if d["ballast_depth"] > d["slit_height"] - 1:
        raise ValueError("The ballast must stay below the slits")
    roof = d["body_height"] - 0.6 - d["window_height"]
    if roof < d["slit_height"] + 1:
        raise ValueError("The window strip touches the slit")

    # The plane turns about its far lower edge, which stays on the table, and rests on the edge of the book.
    arm = d["body_length"] - d["prop_overlap"]
    if arm < d["body_length"] / 2 + 1:
        raise ValueError("The plane would tip over the edge of the book")
    angle = asin(d["book_thickness"] / arm)
    heights = {}
    for name, side in TILTS.items():
        pivot = Vector((side * d["body_length"] / 2, 0, 0))
        turn = Matrix.Translation(pivot) @ Matrix.Rotation(side * angle, 4, "Y") @ Matrix.Translation(-pivot)
        left, right = turn @ points[-2], turn @ points[-1]
        rise = left.z - right.z
        if not isclose(rise, side * d["wing_chord"] * sin(angle), abs_tol=0.001):
            raise ValueError("The edge facing the fan is tilted the wrong way")
        heights[name] = (left.z + right.z) / 2
        shift = (turn @ points[2]).x - points[2].x
        print(
            f"{name}: {degrees(side * angle):.1f} degrees, front edge {rise:+.2f} cm, tip {heights[name]:.2f} cm high, "
            f"front edge moved {shift:+.2f} cm along the table"
        )
    if not isclose(heights["nose up"], heights["nose down"], abs_tol=0.01):
        raise ValueError("Both tilts must hold the wing at the same height")
    clear = d["mark_distance"] - d["slit_from_nose"] - d["cap_length"]
    if clear < d["book_width"] - d["prop_overlap"] + 1:
        raise ValueError("The book or the nose reaches the mark")
    print(
        f"Wing fit verified: {length:.2f} x {d['wing_chord']:g} cm paper, {d['free_length']:g} cm free, "
        f"{behind:.2f} cm behind the plane, supports {d['body_depth']:g} cm apart, nose {clear:.1f} cm from the mark"
    )


def assemble() -> None:
    """Stand the plane at the table edge and lay out the fan and the book."""
    d = dimensions()
    paper = material("Yellow card paper", (0.90, 0.50, 0.06), (17, 17, 17), 0.003)
    _plane(d, paper)
    wing = _wing(d, paper)
    bpy.context.view_layer.update()
    _check(d, wing)

    # The book waits behind the tail and the fan lies ready behind the mark.
    teal = material("Teal book cloth", (0.02, 0.25, 0.27), (18, 18, 13), 0.006)
    pages = material("Book page edges", (0.80, 0.73, 0.58), (1, 1, 34), 0.004)
    _book("Book", (20.5, 15, 0), d, teal, pages)
    mark = -d["wing_chord"] / 2 - d["mark_distance"]
    tape = material("Red masking tape", (0.72, 0.10, 0.05), (9, 9, 9), 0.004)
    box("Tape mark", (mark, 1.5, 0.015), (1, 3, 0.03), tape, 0)
    cardboard = material("Fan cardboard", (0.46, 0.26, 0.11), (8, 8, 19), 0.011)
    fan = box("Cardboard fan", (mark + 3, 15, 0.15), (d["fan_width"], d["fan_length"], 0.3), cardboard, 0.06)
    fan.rotation_euler.z = 0.12
    wood = material("Pale wooden tabletop", (0.50, 0.56, 0.60), (9, 9, 9), 0.01)
    box("Table", (0, 40, -1.5), (150, 80, 3), wood, 0.2)
    floor = material("Pale floor", (0.55, 0.60, 0.62), (4, 4, 4), 0.004)
    box("Floor", (0, 40, -70.5), (420, 420, 1), floor, 0)
    light((-10, -40, 45), (0, 0, 2), 15000, 30)
    light((-35, 25, 40), (0, 0, 2), 9000, 32)
