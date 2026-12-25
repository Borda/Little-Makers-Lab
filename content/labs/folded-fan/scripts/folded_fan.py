"""Model two open paper fans with equal projected widths.

Purpose: Check the developed width of two A5 sheets, the pleat counts, the card sticks with their stop thread and the
    space for the feather trial.
Scope: Dimensions are centimetres. The open fan meshes show the alternating pleats and pinch grip.
    Every panel keeps its length from the tape to the rim, so the open rim is an arc. The squeezed stack
    stays one pleat deep under the tape. The sticks follow the twist of the outer pleats. Motion, stiffness and
    airflow are outside the geometry check.
Usage: Run make model folded-fan or make render folded-fan from the project root.
Outputs: Log actual open-edge measurements for both fans and leave the models beside the ruler and feather.
Failure: Raise an error if a pleat width does not divide the sheet, the openings differ or a stroke reaches the feather.
Used by: The shared Blender studio for the opening illustration and chapter picture.
"""

from itertools import pairwise
from math import asin, cos, dist, isclose, sin, sqrt

import bpy
from geometry import mesh_object
from studio import box, dimensions, light, material

# Move the fans up on the table so that the longer handles stay clear of the ruler.
LIFT = 2.6


def _mix(a, b, share):
    """Return the point at a share of the way from a to b, also beyond it."""
    return tuple(p + (q - p) * share for p, q in zip(a, b, strict=True))


def _sticks(d, name, points, pleat, card, thread):
    """Glue a card stick to both outer pleats, join them below the paper and span the stop thread."""
    stick = d["stick"]
    free, below = d["sheet_height"] - d["grip_length"], stick["handle"] - d["grip_length"]
    over = stick["length"] - stick["handle"] - free
    if below <= 0 or not 0 <= stick["slit"] < over or stick["width"] > pleat:
        raise ValueError("The sticks must reach below the paper, end above it and fit on one pleat.")
    margin = (pleat - stick["width"]) / 2 / pleat
    tips = []
    for side, (a, b) in ((-1, (0, 3)), (1, (len(points) - 6, len(points) - 3))):
        lower, neck, rim = (
            [_mix(points[a + k], points[b + k], share) for share in (margin, 1 - margin)] for k in range(3)
        )
        foot = [(x, y - below, z) for x, y, z in lower]
        end = [_mix(p, q, 1 + over / free) for p, q in zip(neck, rim, strict=True)]
        if max(y for _, y, _ in end) >= max(y for _, y, _ in points[2::3]):
            raise ValueError("The sticks must not reach the table before the middle of the rim.")
        outline = [*foot, neck[1], end[1], end[0], neck[0]]
        # The stick lies on the outer face of the pleat.
        shift = side * (stick["thickness"] / 2 + d["paper_thickness"])
        up = side * (points[a + 2][2] - points[b + 2][2])
        lean = 0.12 if up > 0 else -0.12
        outline = [
            (x + shift * (4 if i in (3, 4) else 1), y, z + (lean if i in (3, 4) else 0.02))
            for i, (x, y, z) in enumerate(outline)
        ]
        strip = mesh_object(f"Card stick on {name}", outline, [(0, 1, 2, 5), (5, 2, 3, 4)], card)
        strip.modifiers.new("Card", "SOLIDIFY").thickness = stick["thickness"]
        tips.append(_mix(_mix(*neck, 0.5), _mix(*rim, 0.5), 1 + (over - stick["slit"]) / free))
    # The thread leaves one slit, runs in front of all ridges and enters the other slit.
    front = max(z for _, _, z in points[2::3]) + 0.08
    left, right = tips
    way = [left, (left[0] + 1.2, left[1], front), (right[0] - 1.2, right[1], front), right]
    curve = bpy.data.curves.new("Stop thread", "CURVE")
    curve.dimensions, curve.bevel_depth = "3D", 0.05
    line = curve.splines.new("POLY")
    line.points.add(len(way) - 1)
    for point, position in zip(line.points, way, strict=True):
        point.co = (*position, 1)
    curve.materials.append(thread)
    bpy.context.collection.objects.link(bpy.data.objects.new("Stop thread", curve))
    used = sum(dist(p, q) for p, q in pairwise(way))
    if used + 6 > d["thread_length"]:
        raise ValueError("The thread needs two free ends of 3 cm for the tape.")
    print(
        f"{name}: sticks {below:.1f} cm below the paper and {over:.1f} cm above it, thread {used:.1f} cm between slits, "
        f"tips {right[0] - left[0]:.1f} cm apart"
    )


def _fan(d, centre, pleat, paper, tape):
    """Fold a periodic profile and measure the material along its far edge."""
    count = round(d["sheet_width"] / pleat)
    if not isclose(count * pleat, d["sheet_width"]):
        raise ValueError(f"{pleat:g} cm pleats must divide the sheet width.")
    height, grip = d["sheet_height"], d["grip_length"]
    free = height - grip
    # The squeezed stack is one pleat deep and as wide as its layers. The gap allows for springy creases.
    stack = 0.04 * count
    half_angle = asin((d["open_span"] - stack) / 2 / free)
    neck = LIFT + grip - height / 2
    points = []
    for i in range(count + 1):
        across = (i / count - 0.5) * stack
        angle = (2 * i / count - 1) * half_angle
        points.extend(
            (
                (centre + across, LIFT - height / 2, 0.02 + pleat * (i % 2)),
                (centre + across, neck, 0.02 + pleat * (i % 2)),
                (centre + across + free * sin(angle), neck + free * cos(angle), 0),
            )
        )
    # Raise every other rim corner until each strip keeps its full pleat width.
    chord = dist(points[2][:2], points[5][:2])
    ridge = sqrt(pleat**2 - chord**2)
    points = [(x, y, 0.02 + ridge * (i // 3 % 2)) if i % 3 == 2 else (x, y, z) for i, (x, y, z) in enumerate(points)]
    faces = [(j, j + 3, j + 4, j + 1) for j in range(0, 3 * count, 3)] + [
        (j + 1, j + 4, j + 5, j + 2) for j in range(0, 3 * count, 3)
    ]
    name = f"Paper fan with {pleat:g} cm pleats"
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    fan = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(fan)
    mesh.materials.append(paper)
    fan.modifiers.new("Paper", "SOLIDIFY").thickness = d["paper_thickness"]
    bound = box(
        "Tape grip",
        (centre, LIFT + (grip - height) / 2, pleat / 2 + 0.05),
        (stack + 0.4, grip, pleat + 0.1),
        tape,
        0.05,
    )
    stick, below = d["stick"], d["stick"]["handle"] - grip
    box(
        "Taped stick ends",
        (centre, LIFT - (height + below) / 2, pleat / 2 + 0.05),
        (stack + 0.3, below + 0.1, stick["width"] + 0.1),
        tape,
        0.05,
    )
    edge = [vertex.co for vertex in mesh.vertices][2::3]
    developed = sum(dist(a, b) for a, b in pairwise(edge))
    span = edge[-1].x - edge[0].x
    lengths = [dist(a.co, b.co) for a, b in zip(mesh.vertices[:][1::3], mesh.vertices[:][2::3], strict=True)]
    if not (
        isclose(developed, d["sheet_width"], abs_tol=0.05)
        and all(isclose(length, free, abs_tol=0.05) for length in lengths)
        and isclose(span, d["open_span"], abs_tol=0.00001)
        and isclose(bound.dimensions.y, grip, abs_tol=0.00001)
    ):
        raise ValueError("Check the fold profile, projected width and grip.")
    print(f"{count} panels × {pleat:g} cm; {developed:.2f} cm of paper, open span {span:.2f} cm, tape {grip:g} cm")
    return points


def _feather(feather, quill):
    """Leave a small feather beside the ruler without covering its graduations."""
    start, turn, length = (12.6, -9.0), -0.22, 6.6
    points, faces = [], []
    for i in range(23):
        t = i / 22
        # Two curved vanes meet at the shaft. Every fifth edge point steps in like a split in a real feather.
        half = 1.15 * sin(3.14159 * t**0.8) ** 0.7 * (0.8 if i % 5 == 4 else 1) + 0.02
        for side in (-half, 0, half):
            x, y = length * t + 0.35 * abs(side), side
            points.append(
                (
                    start[0] + x * cos(turn) - y * sin(turn),
                    start[1] + x * sin(turn) + y * cos(turn),
                    0.05 + 0.14 * (side == 0) + 0.12 * t,
                )
            )
        if i:
            k = 3 * i
            faces += [(k - 3, k, k + 1, k - 2), (k - 2, k + 1, k + 2, k - 1)]
    mesh = bpy.data.meshes.new("Feather vane")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("Feather vane", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(feather)
    shaft = box("Feather shaft", (15.15, -9.57, 0.26), (8.0, 0.07, 0.05), quill, 0.018)
    shaft.rotation_euler.z = -0.22


def assemble() -> None:
    """Compare the two developed widths and confirm free space ahead of each stroke."""
    d = dimensions()
    if not 0 < d["open_span"] < d["sheet_width"] or not 0 < d["grip_length"] < d["sheet_height"]:
        raise ValueError("Leave a pleated opening and paper beyond the grip.")
    paper = material("Terracotta paper", (0.79, 0.20, 0.095), (16, 16, 16), 0.011)
    tape = material("Cream paper tape", (0.90, 0.68, 0.35), (14, 14, 14), 0.01)
    card = material("Kraft card", (0.55, 0.34, 0.16), (12, 12, 12), 0.01)
    thread = material("Dark thread", (0.05, 0.07, 0.16), (20, 20, 20), 0.002)
    for centre, pleat in zip((-9.1, 9.1), d["pleat_widths"], strict=True):
        points = _fan(d, centre, pleat, paper, tape)
        _sticks(d, f"Fan with {pleat:g} cm pleats", points, pleat, card, thread)

    # In the trial, one fan is upright. These flat display positions expose the folds.
    start = d["start_gap"]
    stroke = d["stroke"]
    if not 0 < stroke < start:
        raise ValueError("The end of the fan stroke must stay short of the starting feather.")
    print(f"Common starting gap {start:g} cm; travel {stroke:g} cm; remaining gap {start - stroke:g} cm")

    wood = material("Beech ruler", (0.69, 0.45, 0.22), (1.0, 9, 8), 0.013)
    ink = material("Ruler marks", (0.14, 0.085, 0.055), (14, 14, 14), 0.002)
    box("30 cm ruler", (-3.5, -9.9, 0.13), (30.4, 1.4, 0.26), wood, 0.075)
    for i in range(31):
        length = 0.86 if i % 5 == 0 else 0.43
        box("Ruler centimetre mark", (i - 18.5, -9.3 - length / 2, 0.263), (0.04, length, 0.006), ink, 0)
    _feather(
        material("Russet feather", (0.42, 0.18, 0.08), (2, 26, 11), 0.022),
        material("Quill", (0.81, 0.69, 0.51), (10, 10, 10), 0.007),
    )
    table = material("Pale green worktop", (0.54, 0.69, 0.62), (4, 4, 6), 0.006)
    box("Background table", (0, 0, -1), (125, 150, 2), table, 0.17)
    light((-20, -23, 41), (0, 0, 0), 13800, 25)
    light((22, 16, 32), (0, 0, 0), 7200, 24)
