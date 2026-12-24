"""Assemble the folded paper kite and check its three string positions.

Purpose: Give the card an editable view of the curled corners, taped fold and hand-held cotton line.
Scope: Import dimensions from the builder's prepared centimetre data. The kite rests with its fold up. The paper curl is
    representative and the line lies partly coiled to show its connection without expanding the camera to 1.5 metres.
Usage: Run make model short-kite to check the geometry or make render short-kite to inspect the two views.
Outputs: Add the paper surfaces, pierced fold, corner tape, line and lighting to the studio before it saves.
Failure: Raise an error before publishing if a corner misses its mark, the holes interfere or the line does not fit.
Used by: The studio loader for the short-string kite experiment. The model describes placement and does not simulate flight.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, sin, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

SEGMENTS = 128
DROP, CURL, SAG = 5.5, 6.5, 2.5


def _mesh(name, points, faces, surface):
    """Add a named mesh with one finish."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    thing = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(thing)
    thing.data.materials.append(surface)
    return thing


def _length(points):
    """Add the lengths of the straight pieces between neighbouring points."""
    return sum((end - start).length for start, end in pairwise(points))


def _front_edge(d, side):
    """Curl the short edge of one A5 panel from the nose back to the corner mark."""
    width, mark = d["sheet_length"] / 2, d["corner_at"]
    steps = [index / SEGMENTS for index in range(SEGMENTS + 1)]
    low, high = 0.0, width
    for _ in range(40):
        bulge = (low + high) / 2
        edge = [Vector((side * bulge * sin(pi * t), mark * t, sin(pi * t) * (CURL * t - SAG * (1 - t)))) for t in steps]
        if _length(edge) < width:
            low = bulge
        else:
            high = bulge
    if not isclose(_length(edge), width, abs_tol=0.00001):
        raise ValueError("Curled front edge must match the folded sheet width")
    if (edge[-1] - Vector((0, mark, 0))).length > 0.00001:
        raise ValueError("Both corners must reach their mark on the fold")
    return edge


def _wing_points(d, side):
    """Span the paper between the curled front edge and the straight rear edge."""
    width, length = d["sheet_length"] / 2, d["sheet_width"]
    front = _front_edge(d, side)
    rear = Vector((side * sqrt(width * width - DROP * DROP), 0, -DROP))
    rows = []
    for row in range(SEGMENTS + 1):
        for col, start in enumerate(front):
            rows.append(start.lerp(Vector((0, length, 0)) + rear * (col / SEGMENTS), row / SEGMENTS))
    return rows


def _resting(points):
    """Tilt the kite until its curls and rear corners touch the table together."""
    nose = [p for p in points if p.y < 8]
    tail = [p for p in points if p.y > 20]
    low, high = -0.6, 0.6
    for _ in range(40):
        angle = (low + high) / 2
        turn = Matrix.Rotation(angle, 4, "X")
        if min((turn @ p).z for p in tail) < min((turn @ p).z for p in nose):
            low = angle
        else:
            high = angle
    turn = Matrix.Rotation(angle, 4, "X") @ Matrix.Translation((0, -10.5, 0))
    lift = min((turn @ p).z for p in points)
    return Matrix.Translation((0, 0, 0.05 - lift)) @ turn


def _wing(d, place, points, side, surface):
    """Give the curled panel a small paper thickness and leave out the paper inside each hole."""
    at = _on_paper(d, points)
    centres = [at(d["hole_edge_distance"], hole, 0) for hole in d["holes_at"]]
    faces = []
    for row in range(SEGMENTS):
        for col in range(SEGMENTS):
            corner = row * (SEGMENTS + 1) + col
            face = (corner, corner + 1, corner + SEGMENTS + 2, corner + SEGMENTS + 1)
            if not any((points[index] - centre).length < d["hole_radius"] for index in face for centre in centres):
                faces.append(face)
    missing = SEGMENTS * SEGMENTS - len(faces)
    if missing < 3 * len(centres):
        raise ValueError("Paper still covers a hole")
    paper = _mesh(f"Coral paper wing {side}", [place @ p for p in points], faces, surface)
    for face in paper.data.polygons:
        face.use_smooth = True
    shell = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    shell.thickness = 0.035
    shell.offset = 0


def _on_paper(d, points):
    """Find a place on one wing from its distance to the fold and to the nose, lifted by a small height."""
    length = d["sheet_width"]
    rows = [points[row * (SEGMENTS + 1) : (row + 1) * (SEGMENTS + 1)] for row in range(SEGMENTS + 1)]

    def place_on(x, y, z):
        found = []
        for row in rows:
            for first, second in pairwise(row[: SEGMENTS // 3]):
                near, far = hypot(first.x, first.z), hypot(second.x, second.z)
                if near <= x <= far:
                    found.append(first.lerp(second, (x - near) / max(far - near, 0.000001)))
                    break
        for first, second in pairwise(found):
            if first.y <= y <= second.y:
                point = first.lerp(second, (y - first.y) / (second.y - first.y))
                return point + Vector((0, 0, z))
        # A strip that starts at the nose may begin just ahead of the curled edge.
        end = found[0] if y < length / 2 else found[-1]
        return end + Vector((0, 0, z))

    return place_on


def _pierced_tape(d, place, points, tape):
    """Tape one side of the fold and leave a real opening for each hole."""
    at = _on_paper(d, points)
    radius, inset, reach, holes = d["hole_radius"], d["hole_edge_distance"], d["tape_reach"], d["holes_at"]
    if radius >= inset or inset + radius > reach:
        raise ValueError("Each hole needs taped paper on both sides")
    if any(second - first <= 2 * radius for first, second in pairwise(holes)):
        raise ValueError("Neighbouring holes must not meet")
    if 2 * radius <= 4 * d["line_radius"]:
        raise ValueError("The doubled line must pass through each hole")
    margin = 0.5
    for start, stop in ((0, holes[0] - margin), (holes[-1] + margin, d["tape_length"])):
        steps = [start + (stop - start) * index / 16 for index in range(17)]
        strip = [at(x, y, 0.05) for y in steps for x in (0, reach)]
        _mesh(
            "Yellow tape on fold", [place @ p for p in strip], [(i, i + 1, i + 3, i + 2) for i in range(0, 32, 2)], tape
        )
    ring = [(cos(index * pi / 16), sin(index * pi / 16)) for index in range(32)]
    for hole in holes:
        opening = [at(inset + radius * x, hole + radius * y, 0.05) for x, y in ring]
        outline = []
        for x, y in ring:
            grow = margin / max(abs(x), abs(y))
            across = 2 * grow * x * (inset if x < 0 else reach - inset)
            outline.append(at(inset + across, hole + grow * y, 0.05))
        faces = [(i, (i + 1) % 32, (i + 1) % 32 + 32, i + 32) for i in range(32)]
        _mesh("Yellow tape at hole", [place @ p for p in opening + outline], faces, tape)


def _corner_tape(d, place, tape):
    """Hold both corners with one short strip on each side of the fold."""
    first, last = (d["corner_at"] + sign * d["corner_tape_width"] / 2 for sign in (-1, 1))
    if last + 0.05 > d["holes_at"][0] - d["hole_radius"]:
        raise ValueError("Corner tape must leave hole A open")
    for side in (-1, 1):
        points = [
            Vector((side * x, y, z))
            for x, y, z in ((0, first, 0.14), (0.8, first, 0.1), (0.8, last, 0.0), (0, last, 0.14))
        ]
        _mesh("Yellow tape on corner", [place @ p for p in points], [(0, 1, 2, 3)], tape)


def _line(d, place, panels, twine):
    """Loop the line round the fold through hole A and store the rest in a loose spiral."""
    length, radius, hole = d["line_length"], d["line_radius"], d["holes_at"][0]
    right, left = (_on_paper(d, panels[side]) for side in (1, -1))
    inset = d["hole_edge_distance"]
    tie = [right(inset, hole, -0.2), right(inset, hole, 0.2), Vector((0, hole, 0.25)), left(inset, hole, 0.2)]
    tie += [left(inset, hole, -0.2), Vector((0, hole, -0.4)), right(inset, hole, -0.2), right(inset, hole, 0.25)]
    tie += [Vector((0.1, 7.2, 0.4)), Vector((0, 5, 0.45)), Vector((0, 2.5, 0.4)), Vector((0.1, 0, 0.3))]
    led = [place @ p for p in tie]
    start = Vector((-1.5, -16, radius))
    led += [led[-1].lerp(start, t) + Vector((0, 0, -1.2 * sin(pi * t) * (1 - t))) for t in (0.25, 0.5, 0.75)]
    led = [Vector((p.x, p.y, max(p.z, radius))) for p in led]
    turns, spiral = 7, []
    for step in range(421):
        t = step / 420
        angle, r = pi + 2 * pi * turns * t, 4 - 2.8 * t
        spiral.append(Vector((r * cos(angle) + 4, r * sin(angle), 0)))
    spare = length - _length([*led, start])
    scale = spare / _length(spiral)
    points = [*led, *(start + point * scale for point in spiral)]
    if scale <= 0 or not isclose(_length(points), length, abs_tol=0.0001):
        raise ValueError("Coiled line must still have the full length")
    curve = bpy.data.curves.new("Full line", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, point in zip(path.points, points, strict=True):
        vertex.co = (*point, 1)
    cord = bpy.data.objects.new("Cotton line", curve)
    bpy.context.collection.objects.link(cord)
    cord.data.materials.append(twine)


def assemble() -> None:
    """Check the curled corners, pierced fold and the one line used in all three trials."""
    d = dimensions()
    if not d["corner_at"] < d["holes_at"][0] < d["holes_at"][-1] < d["tape_length"] < d["sheet_width"]:
        raise ValueError("The holes must lie behind the corners, inside the tape and before the rear edge")
    coral = material("Coral paper", (0.86, 0.16, 0.09), (16, 16, 16), 0.009)
    tape = material("Yellow paper tape", (0.99, 0.72, 0.2), (13, 13, 13), 0.006)
    twine = material("Dark teal cotton line", (0.026, 0.20, 0.18), (30, 30, 30), 0.005)
    panels = {side: _wing_points(d, side) for side in (-1, 1)}
    place = _resting([point for points in panels.values() for point in points])
    for side, points in panels.items():
        _wing(d, place, points, side, coral)
        _pierced_tape(d, place, points, tape)
    _corner_tape(d, place, tape)
    _line(d, place, panels, twine)
    print(f"Corners {d['corner_at']:g} cm; holes {d['holes_at']} cm from nose; line {d['line_length']:g} cm")
    worktop = material("Blue craft table", (0.36, 0.56, 0.65), (8, 8, 8), 0.007)
    box("Table", (0, 0, -1), (160, 150, 2), worktop, 0.12)
    light((-30, -22, 36), (0, 0, 1), 17000, 32)
    light((25, 16, 28), (0, 0, 1), 8500, 25)
