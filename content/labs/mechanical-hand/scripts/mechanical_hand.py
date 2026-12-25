"""Fit a folding cardboard hand around a paper ball.

Purpose: Check that the thumb meets the ball from the side opposite the fingers and that
    folds, straws, holes and bands stay clear of each other before the steps are drawn.
Scope: Dimensions in centimetres describe one outline of corrugated card folded at ideal hinge
    lines on the printed face, with a straight strip glued and taped behind arm and palm. The two ball poses share the same four finger angles.
    The bands on the hidden back are checked on the flat pattern only.
    Sampling poses cannot predict live folds, grip, stiffness or recovery.
Usage: Run make model mechanical-hand from the project root.
Outputs: Populate the Blender scene with the resting hand and a separate crumpled paper ball.
Failure: Reject a thumb that misses the ball or pushes from the wrong side, covered holes,
    straws across a fold and collisions with the nominal ball or tabletop.
Used by: The shared Blender studio when building the illustrated mechanical hand lab.
"""

import json
from itertools import combinations, pairwise
from math import acos, cos, degrees, pi, radians, sin, tan
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material

UP = Vector((0, 0, 1))


def _flat(pair):
    """Lift a point or direction of the pattern into space."""
    return Vector((*pair, 0))


def _mesh(name, points, faces, finish):
    """Add one mesh with its material to the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _plate(name, front, normal, thickness, finish):
    """Extrude a flat outline behind its front face."""
    n = len(front)
    points = [*front, *(p - normal * thickness for p in front)]
    sides = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    return _mesh(name, points, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1)), *sides], finish)


def _line(name, points, radius, finish):
    """Thread a round cord through successive points on the guide axes."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points, strict=True):
        vertex.co = (*point, 1)
    strand = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(strand)
    strand.data.materials.append(finish)


class Bent:
    """Follow one digit from the pattern into space for a pair of fold angles."""

    def __init__(self, digit, angles):
        """Keep the direction and the normal of the palm and of both panels."""
        self.root, self.fold, out = _flat(digit["root"]), _flat(digit["fold"]), _flat(digit["normal"])
        self.out, self.first = out, digit["segments"][0]
        turns = [0, *map(radians, angles)]
        self.runs = [out * cos(a) + UP * sin(a) for a in turns]
        self.normals = [UP * cos(a) - out * sin(a) for a in turns]

    def __call__(self, point, part):
        """Place a point of the pattern on the front face of the palm (0) or of a panel (1, 2)."""
        offset = _flat(point) - self.root
        across, along = offset.dot(self.fold), offset.dot(self.out)
        start = self.root + self.fold * across
        if part < 2:
            return start + self.runs[part] * along
        return start + self.runs[1] * self.first + self.runs[2] * (along - self.first)


def _guide(d, ends, normal, finish):
    """Build both walls of a hollow straw lying on the card."""
    axis = (ends[1] - ends[0]).normalized()
    across = axis.cross(normal)
    points = []
    sides = 32
    for end, diameter in [(0, "diameter"), (1, "diameter"), (1, "bore"), (0, "bore")]:
        for i in range(sides):
            angle = 2 * pi * i / sides
            points.append(ends[end] + (normal * cos(angle) + across * sin(angle)) * (d[diameter] / 2))
    faces = []
    for row in range(4):
        for i in range(sides):
            j = (i + 1) % sides
            k, m = row * sides, (row + 1) % 4 * sides
            faces.append((k + i, k + j, m + j, m + i))
    return _mesh("Guide", points, faces, finish)


def _saddle(d, centre, axis, normal, finish):
    """Follow the upper half of the straw with a yellow tape strip."""
    across = axis.cross(normal)
    radius = d["diameter"] / 2 + 0.006
    arch = [(radius * sin(j * pi / 16), radius * (1 + cos(j * pi / 16))) for j in range(-8, 9)]
    profile = [(-0.7, 0.012), *arch, (0.7, 0.012)]
    points = [centre + axis * x + across * y + normal * z for y, z in profile for x in (-0.24, 0.24)]
    _mesh("Guide tape", points, [(j, j + 1, j + 3, j + 2) for j in range(0, len(points) - 2, 2)], finish)


def _strip(bent, part, start, end, width, lift):
    """Return the corners of a strip that lies on one panel between two points of the pattern."""
    a, b = (bent(p, part) + bent.normals[part] * lift for p in (start, end))
    side = (b - a).normalized().cross(bent.normals[part]) * (width / 2)
    return [a - side, b - side, b + side, a + side]


def _digit(d, digit, angles, finishes, display):
    """Place two panels, three guides and a pull string of one digit."""
    card, straw, tape, string, printed, ink = finishes
    bent = Bent(digit, angles)
    panels, guides, route = [], [], []
    axis = _flat(digit["axis"])
    for part, centre in enumerate(digit["guides"]):
        normal = bent.normals[part]
        if part:
            outline = [bent(p, part) for p in digit["panels"][part - 1]]
            if (outline[1] - outline[0]).cross(outline[2] - outline[1]).dot(normal) < 0:
                outline.reverse()
            panels.append(_plate("Card segment", outline, normal, d["card"], card))
            if display:
                _plate("Template", [p + normal * 0.012 for p in outline], normal, 0.011, printed)
        ends = [_flat(centre) + axis * (k * d["guide"] / 2) for k in (-1, 1)]
        ends = [bent(p.xy, part) + normal * (d["diameter"] / 2) for p in ends]
        guides.append(_guide(d, ends, normal, straw))
        route.extend(ends)
        if display:
            _saddle(d, bent(centre, part), (ends[1] - ends[0]).normalized(), normal, tape)
            if part < 2:
                (ax, ay), (bx, by) = digit["folds"][part]
                for k in range(7):
                    cut = [(ax + (bx - ax) * t, ay + (by - ay) * t) for t in ((k + 0.25) / 7, (k + 0.75) / 7)]
                    _plate("Fold mark", _strip(bent, part, *cut, 0.05, 0.02), normal, 0.006, ink)
    if display:
        hole, knot = digit["hole"], digit["knot"]
        front = _flat(hole) + UP * (d["diameter"] / 2)
        route = [_flat(hole) - UP * (2 * d["card"]), front, *route, bent(knot, 2) + bent.normals[2] * 0.06]
        _line("Drawstring", route, d["cord"] / 2, string)
        side = Vector((-axis.y, axis.x, 0)) * (d["fingertip"] / 2 - 0.05)
        ends = [(_flat(knot) + side * k).xy for k in (-1, 1)]
        _plate("Anchor tape", _strip(bent, 2, *ends, 0.5, 0.13), bent.normals[2], 0.03, tape)
    return bent, panels, guides


def _inside(point, polygon):
    """Count the edges crossed by a ray to the right."""
    x, y = point
    odd = False
    for (ax, ay), (bx, by) in zip(polygon, [*polygon[1:], polygon[0]], strict=True):
        if (ay > y) != (by > y) and x < ax + (y - ay) / (by - ay) * (bx - ax):
            odd = not odd
    return odd


def _edge_gap(point, polygon):
    """Measure the distance from a point to the nearest edge of the outline."""
    gaps = []
    p = Vector(point)
    for a, b in zip(polygon, [*polygon[1:], polygon[0]], strict=True):
        a, b = Vector(a), Vector(b)
        t = min(1, max(0, (p - a).dot(b - a) / (b - a).length_squared))
        gaps.append((a + (b - a) * t - p).length)
    return min(gaps)


def _check_pattern(d, form):
    """Check the flat hand: straws, knots, holes, bands and the free length of every string."""
    straw, knot, tape, hole, spare = [], [], [], [], []
    for digit in form["digits"]:
        axis, normal = _flat(digit["axis"]), _flat(digit["normal"])
        slope = axis.dot(normal)
        root = _flat(digit["root"])
        # Half a straw is as wide as its radius, so an oblique fold cuts in earlier on one side.
        skew = d["diameter"] / 2 * (1 - slope**2) ** 0.5 / slope
        stops = [(_flat(p) - root).dot(axis) for p in digit["guides"]]
        second = digit["segments"][0] / slope
        half = d["guide"] / 2 + skew
        straw += [-stops[0] - half, stops[1] - half, second - stops[1] - half, stops[2] - second - half]
        knot.append((_flat(digit["knot"]) - root).dot(axis) - 0.25 - stops[2] - d["guide"] / 2)
        start = -(_flat(digit["band"][0]) - root).dot(axis)
        exit_at = (_flat(digit["hole"]) - root).length
        tape += [start - d["band_tape"] / 2 - skew, exit_at - start - (d["band_tape"] + d["hole"]) / 2]
        # A hole goes right through the strip or misses it. It never breaks its edge.
        hole.append(_edge_gap(digit["hole"], form["brace"]) - d["hole"] / 2)
        across = Vector((-axis.y, axis.x))
        patch = [
            Vector(digit["band"][0]) + axis.xy * (k * d["band_tape"] / 2) + across * (m * d["band_tape_width"] / 2)
            for k, m in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ]
        if len({_inside(p, form["brace"]) for p in patch}) > 1 or any(_inside(p, patch) for p in form["brace"]):
            raise ValueError(f"The band tape at {digit['root']} lies over the edge of the strip")
        used = (_flat(digit["knot"]) - _flat(digit["hole"])).length + 2 * d["card"] + 0.5
        reach = ((_flat(digit["hole"]).xy - Vector(d["centre"])).length_squared + d["tab"] ** 2) ** 0.5
        spare.append(d["length"] - used - reach)
    results = {
        "straw to fold": min(straw),
        "knot tape to straw": min(knot),
        "band tape to fold or hole": min(tape),
        "hole to edge of strip": min(hole),
        "string left beyond the tab": min(spare),
    }
    middle = sum((Vector(p) for p in form["brace"]), Vector((0, 0))) / 4
    if not all(_inside(Vector(p).lerp(middle, 0.005), form["palm"]) for p in form["brace"]):
        raise ValueError("The strip shows beside the hand")
    if max(y for _, y in form["end_tape"]) >= 0:
        raise ValueError("The tape at the end of the strip crosses the finger folds")
    if min(results.values()) <= 0:
        raise ValueError(f"The flat hand does not fit: {results}")
    print("Flat hand: " + ", ".join(f"{name} {value:.3f}" for name, value in results.items()) + " cm")


def _tree(parts):
    """Join meshes that are already in world coordinates into one search tree."""
    points, faces = [], []
    for obj in parts:
        base = len(points)
        points += [v.co.copy() for v in obj.data.vertices]
        faces += [tuple(base + i for i in face.vertices) for face in obj.data.polygons]
    return BVHTree.FromPolygons(points, faces), points, faces


def _spacing(trees):
    """Sample the edges of each digit against the surfaces of the others."""
    gap = float("inf")
    for (one, points, faces), (two, *rest) in combinations(trees, 2):
        if one.overlap(two):
            return 0
        for tree, (spots, sides) in ((two, (points, faces)), (one, rest)):
            for face in sides:
                for i, j in pairwise([*face, face[0]]):
                    for k in range(5):
                        gap = min(gap, tree.find_nearest(spots[i].lerp(spots[j], k / 4))[3])
    return gap


def _measure(d, pose, digits):
    """Measure the digits against each other, the test ball and the table."""
    centre = Vector((*d["centre"], d["ball_height"]))
    radius = d["ball"] / 2
    high = max(v.co.z for _, panels, guides in digits for obj in [*panels, *guides] for v in obj.data.vertices)
    clearance = min(_tree([*p, *g])[0].find_nearest(centre)[3] for _, p, g in digits) - radius
    spacing = _spacing([_tree(panels) for _, panels, _ in digits])
    floor = d["ball_height"] + radius - high
    if min(spacing, clearance, floor) <= 0:
        raise ValueError(f"{pose}: collision {spacing=}, {clearance=}, {floor=}")
    print(f"{pose}: digit spacing {spacing:.3f}, ball margin {clearance:.3f}, table margin {floor:.3f} cm")
    # The nearest point of each folded digit is where its pad will touch the ball.
    pads = []
    for bent, panels, _ in digits:
        point, normal, _, gap = _tree(panels)[0].find_nearest(centre)
        if bent.runs[1].z > 0.5:
            pads.append((point, normal, gap - radius))
    return centre, pads


def _check_grip(centre, thumb, fingers):
    """Require the pad of the thumb to face the fingers across the ball."""
    point, normal, gap = thumb
    square = degrees(acos(min(1, (centre - point).normalized().dot(normal))))
    if square > 8:
        raise ValueError(f"The edge of the thumb meets the ball, {square:.1f}° away from its pad")

    def heading(spots):
        total = sum(((p - centre).xy.normalized() for p in spots), Vector((0, 0)))
        return total.normalized()

    near = [p for p, _, distance in fingers if distance < 1]
    angle = degrees(acos(max(-1, min(1, heading([point]).dot(heading(near))))))
    held = [_flat(p.xy).xy - centre.xy for p in [point, *near]]
    # Opposed pads leave no half-plane free around the centre of the ball.
    if angle < 140 or all(p.dot(heading(near)) > 0 for p in held):
        raise ValueError(f"The thumb pushes from the side, {angle:.1f}° from the fingers")
    print(
        f"Opposition: {len(near)} finger pads within 1 cm, thumb pad {gap:.3f} cm from the ball and {square:.1f}° off square, "
        f"{angle:.1f}° across from the fingers, friction needed {tan(radians((180 - angle) / 2)):.2f}"
    )


def _strings(d, digits, string, tape):
    """Lead the free ends from the back to their two pull tabs beside the hand."""
    low = -2 * d["card"] - 0.06
    for group, tab in ((digits[1:], (6, -3.4)), (digits[:1], (5.6, -7))):
        spot = Vector((*tab, low))
        for i, digit in enumerate(group):
            hole = Vector((*digit["hole"], low))
            end = spot + Vector((0, (i - (len(group) - 1) / 2) * 0.22, 0))
            sag = Vector((0, 0.9 * (i - 1), 0)) if len(group) > 1 else Vector((0, -0.8, 0))
            points = [hole.lerp(end, t / 12) + sag * sin(pi * t / 12) for t in range(13)]
            _line("Drawstring", [*points, end + Vector((d["tab_size"][0] - 0.4, 0, 0))], d["cord"] / 2, string)
        middle = spot + Vector((d["tab_size"][0] / 2, 0, 0.06))
        box("Pull tab", middle, (*d["tab_size"], 0.05), tape, 0.02)


def assemble() -> None:
    """Check all three poses and leave the resting hand on a blue work surface."""
    d = dimensions()
    form = json.loads(Path("out/shape.json").read_text(encoding="utf-8"))
    if not 0 < d["cord"] < min(d["hole"], d["bore"]) <= d["bore"] < d["diameter"]:
        raise ValueError("String must pass through both straw and palm")
    finishes = [
        material("Corrugated card", (0.62, 0.36, 0.17), (12, 22, 10), 0.018),
        material("Turquoise paper straw", (0.014, 0.52, 0.49), (20, 15, 20), 0.01),
        material("Yellow tape", (1, 0.63, 0.015), (10, 10, 10), 0.004),
        material("Crimson cotton string", (0.60, 0.012, 0.035), (25, 25, 25), 0.01),
        material("Printed template paper", (0.93, 0.88, 0.76), (18, 18, 18), 0.006),
        material("Fold ink", (0.02, 0.05, 0.09), (10, 10, 10), 0),
    ]
    _check_pattern(d, form)
    palm = [_flat(p) for p in reversed(form["palm"])]
    layers = [
        _plate("Hand layer", palm, UP, d["card"], finishes[0]),
        _plate("Strip", [_flat(p) - UP * (d["card"] + 0.01) for p in form["brace"]], UP, d["card"] - 0.01, finishes[0]),
        _plate("Template", [p + UP * 0.012 for p in palm], UP, 0.011, finishes[4]),
    ]
    for digit in form["digits"]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=d["hole"] / 2, depth=3, location=(*digit["hole"], 0))
        punch = bpy.context.object
        for layer in layers:
            hole = layer.modifiers.new("String exit", "BOOLEAN")
            hole.object = punch
            hole.operation = "DIFFERENCE"
            bpy.context.view_layer.objects.active = layer
            bpy.ops.object.modifier_apply(modifier=hole.name)
        bpy.data.objects.remove(punch, do_unlink=True)
    for pose in ("A", "B", "rest"):
        digits = []
        for i, digit in enumerate(form["digits"]):
            angles = d["rest"] if pose == "rest" else d["bend"] if i or pose == "B" else (0, 0)
            digits.append(_digit(d, digit, angles, finishes, pose == "rest"))
        if pose == "rest":
            break
        centre, pads = _measure(d, pose, digits)
        if pose == "B":
            _check_grip(centre, pads[0], pads[1:])
        for _, panels, guides in digits:
            for obj in [*panels, *guides]:
                bpy.data.objects.remove(obj, do_unlink=True)
    for wrap in form["wraps"]:
        centre = sum((_flat(p) for p in wrap), Vector()) / 4
        tape = box(
            "Arm tape",
            centre - UP * d["card"],
            (d["arm"] + 0.05, d["wrap_tape"], 2 * d["card"] + 0.05),
            finishes[2],
            0.01,
        )
        tape.rotation_euler.z = radians(d["lean"])
    for row in form["ribs"]:
        _line("Rib mark", [_flat(p) + UP * 0.016 for p in row], 0.025, finishes[5])
    _strings(d, form["digits"], finishes[3], finishes[2])
    floor = -2 * d["card"] - 0.13
    paper = material("Scrap paper", (0.97, 0.95, 0.88), (18, 18, 18), 0.024)
    radius = d["ball"] / 2
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=radius, location=(9.2, 4.2, radius))
    ball = bpy.context.object
    ball.name = "Crumpled paper"
    rng = Random(31)
    for vertex in ball.data.vertices:
        vertex.co *= rng.uniform(0.83, 1)
    ball.location.z = floor - min(v.co.z for v in ball.data.vertices)
    ball.data.materials.append(paper)
    blue = material("Blue tabletop", (0.06, 0.22, 0.39), (8, 8, 8), 0.015)
    box("Table", (0, 0, floor - 1), (120, 120, 2), blue, 0.1)
    light((-12, -12, 28), (0, 0, 0), 9600, 16)
    light((10, 12, 16), (0, 0, 0), 3800, 20)
