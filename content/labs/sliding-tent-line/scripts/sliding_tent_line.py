"""Hitch a cord round a table leg and to itself, with a small card tent on the line beside the hitch.

Purpose: Check the passes of the taut-line hitch, the length of the cord and the size of the tent.
Scope: Dimensions are nominal centimetres. The scene shows the whole hitch before the pull. One path runs from the
    hand through the tent, round the leg and through the hitch. The model has no friction or stiffness, so it cannot
    say how far the tent travels.
Usage: Run make model sliding-tent-line or make render sliding-tent-line from the repository root.
Outputs: Add a table leg, a cord, a card tent, a floor and lighting to the shared studio scene.
Failure: A short cord, a wrong number or side of the turns, an end that is not tucked or cords that run into each other
    stop the model.
Used by: The builder that prepares the illustrated image for the sliding-tent-line lab.
"""

from itertools import pairwise
from math import cos, dist, pi, sin, sqrt

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material

#: Height of the straight line where the turns pass under it.
AXIS = 0.8
#: Half turns round the line: angle in half turns, place along the line and distance from its middle.
#: Even angles face the reader, odd ones the far side; the end passes over the line between them.
WINDING = (
    (0.0, 0.10, 0.52),
    (1.0, -0.20, 0.52),
    (2.0, -0.50, 0.52),
    (3.0, -0.80, 0.52),
    (3.9, -1.10, 0.56),
    (4.2, -0.74, 1.02),
    (4.5, -0.10, 1.08),
    (4.8, 0.64, 1.08),
    (5.15, 1.16, 0.60),
    (6.0, 1.32, 0.52),
    (6.5, 0.72, 0.54),
    (6.9, 0.32, 0.58),
)


def _smooth(points: list, steps: int = 14) -> list:
    """Pass a Catmull-Rom curve through the given points of any dimension."""
    result = []
    for i, (a, b) in enumerate(pairwise(points)):
        before, after = points[max(i - 1, 0)], points[min(i + 2, len(points) - 1)]
        for k in range(steps):
            t = k / steps
            result.append(
                tuple(
                    0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t**2 + (3 * q - p - 3 * r + s) * t**3)
                    for p, q, r, s in zip(before, a, b, after, strict=True)
                )
            )
    return [*result, points[-1]]


def _winding(knot: float) -> list:
    """Turn the table of half turns into points round the straight line."""
    return [
        (knot + x, -r * cos(pi * half), AXIS + r * sin(pi * half))
        for half, x, r in _smooth([tuple(w) for w in WINDING])
    ]


def _place(half: float) -> tuple:
    """Return the place and the distance from the line at the given number of half turns."""
    table = _smooth([tuple(w) for w in WINDING])
    return min(table, key=lambda row: abs(row[0] - half))[1:]


def _check_passes(d: dict) -> None:
    """Rebuild the hitch from the order and the side of its passes over the line."""
    first, second, slant, tuck = (_place(half)[0] for half in (0.5, 2.5, 4.5, 6.5))
    inside = 1 + int(second < first)
    if inside != d["turns_inside"]:
        raise ValueError("Both turns must lie side by side, the second one nearer the table leg")
    lower, upper = _place(4.0)[0], _place(5.0)[0]
    if not (lower < second and upper > first and slant > second):
        raise ValueError("The slanting pass must cross both turns towards the tent")
    if _place(4.5)[1] < _place(0.5)[1] + d["cord_width"] * 0.9:
        raise ValueError("The slanting pass must lie over the turns")
    if not (_place(6.0)[0] > upper > tuck and _place(6.9)[0] < upper):
        raise ValueError("The end must pass from below under the slanting pass")
    print(
        f"Passes from the table leg: {second:.2f}, {first:.2f} cm; the end crosses at {slant:.2f}, tucks at {tuck:.2f}"
    )


def _tube(name: str, points: list, radius: float, finish) -> None:
    """Sweep a round cord along the given points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points, strict=True):
        point.co = (*position, 1)
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    curve.materials.append(finish)


def _clearance(points: list, width: float) -> float:
    """Return the smallest distance between two pieces of the cord that do not follow each other."""
    fine = [points[0]]
    for a, b in pairwise(points):
        count = max(1, int(dist(a, b) / 0.12))
        fine += [tuple(p + (q - p) * i / count for p, q in zip(a, b, strict=True)) for i in range(1, count + 1)]
    gone = [0.0]
    for a, b in pairwise(fine):
        gone.append(gone[-1] + dist(a, b))
    return min(
        dist(a, b)
        for i, a in enumerate(fine)
        for j, b in enumerate(fine[:i])
        if gone[i] - gone[j] > 3 * width and abs(a[0] - b[0]) < 1
    )


def _tent(d: dict, card, inner) -> None:
    """Fold one strip of card into a tunnel with a flat floor and a taped ridge."""
    half, start, end = d["tent_side"] / 2, d["tent_start"], d["tent_start"] + d["tent_length"]
    rise = sqrt(3) * half
    thick = d["card_thickness"]
    outline = [(-half, thick), (half, thick), (0, rise)]
    vertices = [(x, y, z) for x in (start, end) for y, z in outline]
    faces = [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
    mesh = bpy.data.meshes.new("Coral card tent")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(card)
    tent = bpy.data.objects.new("Coral card tent", mesh)
    bpy.context.collection.objects.link(tent)
    solid = tent.modifiers.new("Thickness", "SOLIDIFY")
    solid.thickness = thick
    # The last 2 cm of the strip lie over the side that faces the reader.
    share = d["overlap"] / d["tent_side"]
    flap = [(x, y, z) for x in (start, end) for y, z in ((0, rise + 0.03), (-half * share, rise * (1 - share) + 0.03))]
    mesh = bpy.data.meshes.new("Coral card overlap")
    mesh.from_pydata([(x, y - 0.05, z) for x, y, z in flap], [], [(0, 1, 3, 2)])
    mesh.materials.append(inner)
    part = bpy.data.objects.new("Coral card overlap", mesh)
    bpy.context.collection.objects.link(part)
    part.modifiers.new("Thickness", "SOLIDIFY").thickness = thick


def assemble() -> None:
    """Lay the hitched line on the floor and check its passes, its length and the tent."""
    d = dimensions()
    _check_passes(d)
    radius, knot = d["cord_width"] / 2, d["knot"]
    low = radius + 0.02
    round_leg = d["leg"] / 2 + radius + 0.02
    tent_end = d["tent_start"] + d["tent_length"]
    if knot + WINDING[9][1] + 2 * radius > d["tent_start"]:
        raise ValueError("The hitch runs into the tent")
    if d["tent_side"] * 3 + d["overlap"] != 20:
        raise ValueError("The strip in the supplies does not fold into this tent")

    straight = [(tent_end + d["behind_tent"], 0, low), (d["tent_start"] - 0.2, 0, low + d["card_thickness"])]
    rising = [(knot + 1.6, 0, AXIS), (knot - 1.7, 0, AXIS), (knot - 4, 0.25, low)]
    behind = [(round_leg * cos(a), round_leg * sin(a), low) for a in (pi * (0.46 + 1.08 * i / 48) for i in range(49))]
    back = [(knot - 6, -2.0, low), (knot - 2.6, -1.6, low), (knot - 0.5, -1.35, low + 0.04)]
    winding = _winding(knot)
    out = winding[-1]
    path = [*straight, *rising, *behind, *_smooth([behind[-1], *back, winding[0]], 10)[1:-1], *winding]
    used = sum(dist(a, b) for a, b in pairwise(path))
    left = d["cord"] - used
    print(f"Cord up to the end of the hitch: {used:.1f} cm, loose end {left:.1f} cm")
    if left < d["tail"]:
        raise ValueError("The cord leaves no loose end to hold and tighten")
    # The loose end drops to the floor on the far side and runs off in a gentle bend.
    path += _smooth([out, (out[0] + 0.05, 1.5, 0.75), (out[0] + 0.6, 5.0, low), (out[0] + 4.5, 9.0, low)], 10)[1:]
    gone = sum(dist(a, b) for a, b in pairwise(path))
    x, y, _ = path[-1]
    rest = d["cord"] - gone
    path.append((x + rest * cos(0.1), y + rest * sin(0.1), low))
    gap = _clearance(path, d["cord_width"])
    print(f"Closest pieces of cord: {gap:.2f} cm between their middles")
    if gap < d["cord_width"] * 0.9:
        raise ValueError("Two pieces of the cord run into each other")
    loop = 2 * knot + pi * round_leg / 2
    if loop - d["limit"] < 2 * pi * round_leg:
        raise ValueError("The loop closes on the table leg before the gap reaches the limit")
    print(f"Loop {loop:.1f} cm, closed round the leg {2 * pi * round_leg:.1f} cm")

    cord = material("Purple braided cord", (0.27, 0.12, 0.5), (14, 14, 14), 0.02)
    tape = material("Yellow masking tape", (0.95, 0.62, 0.14), (12, 12, 12), 0.004)
    wood = material("Beech wood", (0.72, 0.47, 0.25), (12, 12, 1), 0.01)
    card = material("Coral card", (0.9, 0.22, 0.13), (14, 14, 14), 0.004)
    flap = material("Coral card edge", (0.78, 0.17, 0.1), (14, 14, 14), 0.004)
    _tube("Purple braided cord", path, radius, cord)
    (ax, ay, az), (bx, by, bz) = path[-2:]
    share = 1 - 1.8 / dist(path[-2], path[-1])
    _tube(
        "Yellow tape on the cord",
        [(ax + (bx - ax) * share, ay + (by - ay) * share, az), (bx - 0.05, by + 0.02, bz)],
        radius + 0.03,
        tape,
    )
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=d["leg"] / 2, depth=70, location=(0, 0, 35))
    leg = bpy.context.object
    leg.name = "Beech wood table leg"
    leg.data.materials.append(wood)
    for face in leg.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    _tent(d, card, flap)
    # One piece of tape holds the edge of the narrow strip on the near side.
    seam = 1 - d["overlap"] / d["tent_side"]
    across, up = -d["tent_side"] / 2 * (1 - seam) - 0.14, sqrt(3) * d["tent_side"] / 2 * seam + 0.08
    strip = box("Yellow tape", (d["tent_start"] + d["tent_length"] / 2, across, up), (2.4, 1.8, 0.04), tape, 0.01)
    strip.rotation_euler.x = pi / 3
    floorboards()
    light((-20, -50, 70), (22, 0, 2), 42000, 40)
    light((70, -20, 60), (22, 0, 2), 24000, 40)
