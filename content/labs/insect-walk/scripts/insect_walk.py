"""Build the six-legged cardboard beetle and check its tabletop supports.

Purpose: Model the sandwiched body, the leg folds and the balance on three feet before producing the opening picture.
Scope: Read centimetres and card weights from the prepared geometry. Compare two alternating support triangles with the
    three feet on a single side, for the cut beetle and for the plain rectangular body of the simpler start.
Usage: Run make model insect-walk or make render insect-walk from the repository root.
Outputs: Populate the shared Blender scene with the finished beetle on all six feet and print measured support checks.
Failure: Raise an error on inconsistent strip dimensions, a visible plate, wrong contacts or a wrong support margin.
Used by: The shared Blender studio when building the insect gait lab.
"""

from itertools import pairwise
from math import hypot, isclose

import bpy
from studio import box, dimensions, light, material

POSES = {"blue": {0, 2, 4}, "orange": {1, 3, 5}, "same side": {0, 1, 2}, "all six": set(range(6))}


def _mesh(name, vertices, faces, ink):
    """Add one part from its corner points."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(ink)
    return part


def _sheet(name, outline, low, thickness, ink):
    """Cut a flat part out of card along its outline."""
    n = len(outline)
    vertices = [(x, y, low + dz) for dz in (0, thickness) for x, y in outline]
    walls = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return _mesh(name, vertices, [tuple(range(n)), tuple(range(n, 2 * n)), *walls], ink)


def _rectangle(left, right, width):
    """Return the corners of a rectangle centred across the beetle."""
    return [(right, width / 2), (left, width / 2), (left, -width / 2), (right, -width / 2)]


def _profile(d, lifted):
    """Fold one strip and return its path as distance from the middle line and height."""
    toe = d["leg_length"] - d["tab"] - d["reach"] - d["drop"]
    if min(toe, d["tab"], d["reach"], d["drop"]) <= 0:
        raise ValueError("The folds must leave material for the attachment and foot")
    edge, knee, high = d["plate_width"] / 2, d["plate_width"] / 2 + d["reach"], d["drop"]
    path = [(edge - d["tab"], high), (edge, high), (knee, high), (knee, 0), (knee + toe, 0)]
    # Turn the free part of the strip half a turn around the knee without changing its length.
    if lifted:
        path[3:] = [(2 * knee - y, 2 * high - z) for y, z in path[3:]]
    return path


def _leg(name, x, side, d, ink, lifted):
    """Fold a strip at the side of the beetle."""
    half = d["leg_width"] / 2
    vertices = [(x + dx, side * y, z) for y, z in _profile(d, lifted) for dx in (-half, half)]
    return _mesh(name, vertices, [(i, i + 1, i + 3, i + 2) for i in range(0, 8, 2)], ink)


def _centroid(outline):
    """Return the area and the balance point of a flat part."""
    pairs = list(zip(outline, outline[1:] + outline[:1], strict=True))
    crosses = [x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in pairs]
    area = sum(crosses) / 2
    x, y = (sum((a[k] + b[k]) * c for (a, b), c in zip(pairs, crosses, strict=True)) / (6 * area) for k in (0, 1))
    return abs(area), x, y


def _balance(d, body, stations, down):
    """Weigh the body, the plate and six folded legs and return the balance point of the whole beetle."""
    plate = _rectangle(-d["plate_length"] / 2, d["plate_length"] / 2, d["plate_width"])
    parts = [(area * d["cereal_card"], x, y) for area, x, y in map(_centroid, (body, plate))]
    for i, (x, side) in enumerate(stations):
        path = _profile(d, i not in down)
        for (y0, z0), (y1, z1) in pairwise(path):
            weight = hypot(y1 - y0, z1 - z0) * d["leg_width"] * d["drawing_card"]
            parts.append((weight, x, side * (y0 + y1) / 2))
    total = sum(weight for weight, _, _ in parts)
    return total, *(sum(part[0] * part[k] for part in parts) / total for k in (1, 2))


def _margin(point, feet):
    """Return the distance of a point inside the nearest side of the triangle of toes, or None without a triangle."""
    pairs = list(zip(feet, feet[1:] + feet[:1], strict=True))
    turn = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in pairs)
    if isclose(turn, 0, abs_tol=1e-6):
        return None
    sides = (
        ((x1 - x0) * (point[1] - y0) - (y1 - y0) * (point[0] - x0)) / hypot(x1 - x0, y1 - y0)
        for (x0, y0), (x1, y1) in pairs
    )
    return min(side if turn > 0 else -side for side in sides)


def _check_body(d, outline):
    """Keep the cut body over the plate and clear of the knees."""
    widths = d["outline"]
    if not isclose(max(x for x, _ in widths) - widths[-1][0], d["body_length"]) or not isclose(
        2 * max(half for _, half in widths), d["body_width"]
    ):
        raise ValueError("The outline does not fill its card rectangle")
    if d["leg_offset"] + d["leg_width"] / 2 > d["plate_length"] / 2:
        raise ValueError("A leg tab extends beyond the plate")
    ends = d["plate_length"] / 2
    for (x0, w0), (x1, w1) in pairwise(widths):
        for x in (x0, x1, max(min(ends, x0), x1), max(min(-ends, x0), x1)):
            half = w1 if isclose(x0, x1) else w1 + (w0 - w1) * (x - x1) / (x0 - x1)
            if abs(x) <= ends and half < d["plate_width"] / 2:
                raise ValueError(f"The plate shows beside the beetle at {x:g} cm")
    clearance = d["plate_width"] / 2 + d["reach"] - d["body_width"] / 2
    if clearance < 0.5:
        raise ValueError("The body is in the way of the knees")
    print(f"body {_centroid(outline)[0]:.1f} cm2, knee {clearance:g} cm outside its edge")


def _check_supports(d, bodies, stations):
    """Compare the balance point with the three contact arrangements."""
    toe = _profile(d, False)[-1][0]
    for name, body in bodies.items():
        for label in ("blue", "orange", "same side"):
            total, x, y = _balance(d, body, stations, POSES[label])
            margin = _margin((x, y), [(stations[i][0], stations[i][1] * toe) for i in sorted(POSES[label])])
            if label == "same side":
                # The flat feet reach from the knee to the toe, all on the near side.
                gap = toe - 1 + y
                if margin is not None or gap < 2:
                    raise ValueError(f"{name}, {label}: the feet hold the beetle")
                note = f"{gap:.2f} cm beside the feet"
            else:
                if margin is None or margin < 1:
                    raise ValueError(f"{name}, {label}: the balance point is too close to the edge")
                note = f"{margin:.2f} cm inside the triangle of toes"
            print(f"{name}, {label}: {total:.1f} g, balance point ({x:.2f}, {y:.2f}), {note}")


def _legs(d, stations, inks):
    """Check the contacts of every pose and leave the beetle on six feet."""
    for label, down in POSES.items():
        for i, (x, side) in enumerate(stations):
            leg = _leg(f"Leg {i + 1}", x, side, d, inks[i % 2], i not in down)
            low = min(vertex.co.z for vertex in leg.data.vertices)
            # Only the selected legs may touch the reference plane in the level pose.
            if (i in down and not isclose(low, 0, abs_tol=1e-6)) or (i not in down and low < d["drop"] - 1e-6):
                raise ValueError(f"{label}: wrong ground contact for leg {i + 1}")
            if label != "all six":
                bpy.data.objects.remove(leg, do_unlink=True)
            else:
                leg.modifiers.new("Paper thickness", "SOLIDIFY").thickness = d["leg_thickness"]


def _pencil(d, top, black):
    """Draw the lines and eyes of the beetle on its back."""
    snout = d["tail"] + d["body_length"]
    neck, waist = snout - d["head"], snout - d["chest"]
    box("Pencil wing line", ((waist + d["tail"]) / 2 + 0.1, 0, top), (waist - d["tail"] - 0.2, 0.1, 0.008), black, 0)
    for name, x, width in (("neck", neck, 2.3), ("waist", waist, 4.4)):
        box(f"Pencil {name} line", (x, 0, top), (0.1, width, 0.008), black, 0)
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.27, depth=0.008, location=(snout - 1.15, side * 0.85, top))
        bpy.context.object.name = "Pencil eye"
        bpy.context.object.data.materials.append(black)


def assemble() -> None:
    """Check the body, the balance and the contacts and leave the beetle on six feet, so no answer is given away."""
    d = dimensions()
    outline = [(x, half) for x, half in d["outline"]] + [(x, -half) for x, half in d["outline"][-2:0:-1]]
    stations = [(x, s) for s in (-1, 1) for x in (-d["leg_offset"], 0, d["leg_offset"])]
    _check_body(d, outline)
    snout = d["tail"] + d["body_length"]
    _check_supports(d, {"beetle": outline, "rectangle": _rectangle(d["tail"], snout, d["body_width"])}, stations)
    green = material("Leaf green cardboard", (0.15, 0.41, 0.09), (4, 4, 16), 0.011)
    kraft = material("Grey cardboard", (0.45, 0.36, 0.25), (4, 4, 16), 0.011)
    blue = material("Blue paper", (0.025, 0.38, 0.65), (8, 8, 16), 0.007)
    gold = material("Amber paper", (0.91, 0.40, 0.05), (8, 8, 16), 0.007)
    black = material("Pencil marks", (0.04, 0.05, 0.03), (9, 9, 9), 0.001)
    thickness, height = d["body_thickness"], d["drop"]
    above = height + d["leg_thickness"]
    _sheet("Cardboard beetle", outline, above, thickness, green)
    plate = _rectangle(-d["plate_length"] / 2, d["plate_length"] / 2, d["plate_width"])
    _sheet("Cardboard plate", plate, height - thickness, thickness, kraft)
    _pencil(d, above + thickness + 0.004, black)
    _legs(d, stations, (blue, gold))
    table = material("Neutral tabletop", (0.75, 0.68, 0.57), (3, 5, 5), 0.005)
    box("Table", (0, 0, -0.5), (90, 90, 1), table, 0.1)
    light((-12, -9, 19), (0, 0, 3), 2800, 12)
    light((10, 10, 15), (0, 0, 3), 1800, 12)
