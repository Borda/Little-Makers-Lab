"""Assemble the uphill rolling track and check the ball at every release mark.

Purpose: Give the lab illustration a dimensioned card track between two cardboard sides that carry the height marks.
Scope: Read centimetres from the isolated lab's prepared geometry. The deck follows the arc cut into both sides.
    The checked ball touches the deck and clears both sides in each release position, then rests in the valley.
Usage: Run make model uphill-track or make render uphill-track from the project root.
Outputs: Populate the shared Blender studio with the track, its tabs, sides, ends, tape, height marks and ball.
Failure: Invalid dimensions and failed mesh checks propagate before the studio saves or renders the scene.
Used by: The local build workflow for the uphill-track lab.
"""

from itertools import pairwise
from math import acos, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label: str, actual: float, expected: float, tolerance: float = 0.001) -> None:
    """Compare measured mesh coordinates in centimetres."""
    if not isclose(actual, expected, abs_tol=tolerance):
        raise ValueError(f"{label}: got {actual:.4f} cm, expected {expected:.4f} cm")


def _deck_radius(half_length: float, rise: float) -> float:
    """Solve the rise of a circular sag with the sheet length fixed."""
    if not 0 < rise < half_length * (1 - cos(1.5)) / 1.5:
        raise ValueError("The rise must suit the length of the card")
    low, high = 0.0, 1.5
    for _ in range(40):
        angle = (low + high) / 2
        if half_length * (1 - cos(angle)) / angle < rise:
            low = angle
        else:
            high = angle
    return half_length / ((low + high) / 2)


def _surface(name: str, vertices: list, faces: list, finish, thickness: float = 0):
    """Create a surface with optional sheet thickness behind its visible face."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    if thickness:
        solid = obj.modifiers.new("Card thickness", "SOLIDIFY")
        solid.thickness = thickness
        solid.offset = -1
    return obj


def _slab(name: str, outline: list, near: float, far: float, finish) -> bpy.types.Object:
    """Give a flat outline in x and z its cardboard thickness along y."""
    count = len(outline)
    vertices = [(x, y, z) for y in (near, far) for x, z in outline]
    edges = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    return _surface(name, vertices, [tuple(range(count))[::-1], tuple(range(count, 2 * count)), *edges], finish)


def _numeral(value: int, place: tuple, size: float, finish) -> None:
    """Write one height on the outer face of the near side."""
    bpy.ops.object.text_add(location=place, rotation=(pi / 2, 0, 0))
    label = bpy.context.object
    label.name = "Pencil number"
    label.data.body, label.data.size = str(value), size
    label.data.align_x, label.data.align_y = "CENTER", "CENTER"
    label.data.offset = 0.02
    label.data.materials.append(finish)


def assemble() -> None:
    """Build the static scene and leave the ball at rest in the valley."""
    d = dimensions()
    length, thickness = d["card_length"], d["card_thickness"]
    overlap, height = d["end_length"], d["end_height"]
    rim = d["rim_height"]
    half_width = d["card_width"] / 2 - rim
    half_arc = length / 2 - overlap
    radius = _deck_radius(half_arc, height)
    span = radius * sin(half_arc / radius)
    starts = d["release_heights"]
    ball_radius = d["ball_diameter"] / 2
    if not 0 < starts[0] < starts[1] < starts[2] < height:
        raise ValueError("Release marks must increase along the suspended section")
    board = d["board_thickness"]
    if half_width <= ball_radius or rim >= ball_radius:
        raise ValueError("The ball must fit between the sides and show its middle above them")

    def deck_point(s: float) -> tuple[float, float]:
        """Trace the card from one taped end to the other by length along it."""
        if abs(s) <= half_arc:
            return radius * sin(s / radius), thickness + radius * (1 - cos(s / radius))
        return (-1 if s < 0 else 1) * (span + abs(s) - half_arc), thickness + height

    def tab_point(s: float, lift: float) -> tuple[float, float]:
        """Move a deck point along the fold's upward normal, as a real tab stands."""
        x, z = deck_point(s)
        angle = s / radius if abs(s) <= half_arc else 0
        return x - lift * sin(angle), z + lift * cos(angle)

    paper = material("Ochre card", (0.95, 0.40, 0.018), (15, 15, 15), 0.009)
    pencil = material("Graphite marks", (0.046, 0.038, 0.026), (10, 10, 10), 0.002)
    tape = material("Cream paper tape", (0.82, 0.80, 0.65), (3, 10, 10), 0.007)
    kraft = material("Kraft cardboard side", (0.56, 0.36, 0.19), (10, 10, 10), 0.006)
    ball_finish = material("Cerulean play ball", (0.035, 0.38, 0.83), (6, 6, 6), 0.005, 0.23)

    cuts = sorted(
        {
            -(length / 2),
            length / 2,
            -(length / 2 - overlap),
            length / 2 - overlap,
            *[s - length / 2 for s in range(d["snip_spacing"], length, d["snip_spacing"])],
        }
    )
    deck_sections = sorted({*cuts, -half_arc, half_arc, *[half_arc * i / 80 for i in range(-80, 81)]})
    vertices = [(x, y, z) for x, z in map(deck_point, deck_sections) for y in (-half_width, half_width)]
    deck = _surface(
        "Continuous card bed",
        vertices,
        [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)],
        paper,
        thickness,
    )
    for sign in (-1, 1):
        for start, end in pairwise(cuts):
            # A narrow visible slit separates the folded tabs without breaking the bed.
            points = [
                [tab_point(s, lift) for lift in (0, rim)]
                for s in [start + 0.035, *[s for s in deck_sections if start < s < end], end - 0.035]
            ]
            wall = [(x, sign * half_width, z) for pair in points for x, z in pair]
            _surface("Folded rim tab", wall, [(i, i + 2, i + 3, i + 1) for i in range(0, len(wall) - 2, 2)], paper)

    # Each side is a plain rectangle with an arc cut 2 cm above the bed, so the tabs end level with its edge.
    inner = radius - rim
    turns = [half_arc / radius * i / 60 for i in range(-60, 61)]
    arc = [(inner * sin(a), thickness + radius - inner * cos(a)) for a in turns]
    top, wide = thickness + height + rim, span + overlap
    outline = [(-wide, 0), (wide, 0), (wide, top), (span, top), *arc[::-1], (-span, top), (-wide, top)]
    face = half_width + 0.06
    sides = [_slab("Cardboard side", outline, sign * face, sign * (face + board), kraft) for sign in (-1, 1)]
    ends = []
    for sign in (-1, 1):
        ends.append(
            box(
                "Cardboard end",
                (sign * (wide - board / 2), 0, height / 2),
                (board, 2 * half_width, height),
                kraft,
                0.02,
            )
        )
        box("Tape over the end", (sign * (wide - 0.9), 0, top - rim + 0.03), (1.8, 5, 0.05), tape, 0.02)
        box("Tape down the end", (sign * (wide + 0.03), 0, height - 0.8), (0.05, 5, 1.7), tape, 0.02)
        for y in (-1, 1):
            box(
                "Tape round the corner",
                (sign * (wide + 0.03), y * (half_width - 0.9), 3.5),
                (0.05, 2.8, 1.8),
                tape,
                0.02,
            )
            box(
                "Tape along the side",
                (sign * (wide - 0.85), y * (face + board + 0.03), 3.5),
                (1.8, 0.05, 1.8),
                tape,
                0.02,
            )

    def above_mark(mark: float, sign: int) -> tuple[Vector, Vector]:
        """Place a point and upward normal on the deck at a floor-based height."""
        angle = sign * acos(1 - (mark - thickness) / radius)
        return Vector((radius * sin(angle), 0, mark)), Vector((-sin(angle), 0, cos(angle)))

    for sign in (-1, 1):
        for mark in d["height_marks"]:
            point, normal = above_mark(mark, sign)
            middle, front = point + normal * (rim - 0.5), -(face + board + 0.02)
            line = box("Pencil height mark", (middle.x, front, middle.z), (0.16, 0.03, 1), pencil, 0)
            line.rotation_euler.y = -sign * acos(normal.z)
            place = point + normal * (rim - 1.55)
            _numeral(mark, (place.x, front, place.z), 1.0, pencil)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius, segments=64, ring_count=32)
    ball = bpy.context.object
    ball.name = "Play ball"
    ball.data.materials.append(ball_finish)
    bpy.ops.object.shade_smooth()
    floor = material("Pale cool linoleum", (0.47, 0.58, 0.63), (6, 6, 6), 0.013)
    box("Floor", (0, 0, -0.5), (160, 140, 1), floor, 0)
    target = Vector((0, 0, 4))
    light((-30, -35, 38), target, 23000, 25)
    light((26, 22, 43), target, 17000, 32)

    graph = bpy.context.evaluated_depsgraph_get()
    finished = deck.evaluated_get(graph)
    mesh = finished.data
    _check("Track on floor", min(v.co.z for v in mesh.vertices), 0, tolerance=0.005)
    _check("Clear bed width", max(v.co.y for v in mesh.vertices) - min(v.co.y for v in mesh.vertices), 2 * half_width)
    _check(
        "Bed length with tabs",
        sum((Vector(b) - Vector(a)).length for a, b in zip(vertices[::2], vertices[2::2])),
        length,
        0.005,
    )
    lowest = min(z for _, z in arc)
    _check("Side above the floor in the middle", lowest, rim + thickness)
    for side in sides:
        _check("Side length", side.dimensions.x, d["side_length"], 0.1)
        _check("Side height", side.dimensions.z, d["side_height"], 0.1)
    for end in ends:
        _check("End reaches the bed", max((end.matrix_world @ v.co).z for v in end.data.vertices), height)
    _check("Clear width at the ends", ends[0].dimensions.y, d["card_width"] - 2 * rim)

    for mark in (starts[0], starts[2], starts[1]):
        point, normal = above_mark(mark, -1)
        ball.location = point + normal * ball_radius
        found, nearest, _, _ = finished.closest_point_on_mesh(ball.location)
        if not found or abs(point.x) >= span:
            raise ValueError("Release mark must be on the curved deck")
        _check("Ball touches deck", (nearest - ball.location).length, ball_radius, 0.005)
        _check("Measured start", nearest.z, mark, 0.08)
        clearance = half_width - max(abs(v.co.y) for v in ball.data.vertices)
        rise = ball_radius - rim
        if clearance <= 0:
            raise ValueError("The ball must clear both sides at every mark")
        print(
            f"Start {mark:g} cm: deck contact at {nearest.z:.2f} cm, {clearance:.2f} cm clear on both sides, middle {rise:.2f} cm above the cut edge"
        )
    ball.location = Vector((0, 0, thickness + ball_radius))
    print(
        f"Track fit verified: {length:g} cm card, {2 * wide:.2f} x {top:.2f} cm sides, {height:g} cm ends, "
        f"{2 * (face + board):.2f} cm wide, {lowest:.2f} cm of cardboard in the middle"
    )
