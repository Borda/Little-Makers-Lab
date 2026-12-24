"""Assemble the uphill rolling track and check the ball at every release mark.

Purpose: Give the lab illustration a dimensioned card track with matched supports and a clear view of the height marks.
Scope: Read centimetres from the isolated lab's prepared geometry. The curved deck models a smooth sag between stacks.
    The checked ball touches the deck and clears both rims in each release position, then rests in the valley.
Usage: Run make model uphill-track or make render uphill-track from the project root.
Outputs: Populate the shared Blender studio with the track, tab rims, book stacks, tape, height marks and ball.
Failure: Invalid dimensions and failed mesh checks propagate before the studio saves or renders the scene.
Used by: The local build workflow for the uphill-track lab.
"""

from itertools import pairwise
from math import acos, cos, isclose, sin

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
        raise ValueError("Support rise must allow the card to bridge the gap")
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


def assemble() -> None:
    """Build the static scene and leave the ball at rest in the valley."""
    d = dimensions()
    length, thickness = d["card_length"], d["card_thickness"]
    overlap, height = d["end_overlap"], d["support_height"]
    rim = d["rim_height"]
    half_width = d["card_width"] / 2 - rim
    half_arc = length / 2 - overlap
    radius = _deck_radius(half_arc, height)
    span = radius * sin(half_arc / radius)
    starts = d["release_heights"]
    ball_radius = d["ball_diameter"] / 2
    if not 0 < starts[0] < starts[1] < starts[2] < height:
        raise ValueError("Release marks must increase along the suspended section")
    if half_width <= ball_radius or d["support_depth"] < d["card_width"] or d["support_length"] < overlap:
        raise ValueError("Ball and track must fit between the rims and on the stacks")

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
    book_cover = material("Teal book cloth", (0.018, 0.22, 0.22), (14, 14, 14), 0.029)
    pages = material("Warm paper edges", (0.85, 0.76, 0.63), (0.1, 0.1, 18), 0.028)
    ball_finish = material("Cerulean play ball", (0.035, 0.38, 0.83), (6, 6, 6), 0.005, 0.23)

    cuts = sorted(
        {-(length / 2), length / 2, *[s - length / 2 for s in range(d["snip_spacing"], length, d["snip_spacing"])]}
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

    covers = []
    for sign in (-1, 1):
        center = sign * (span + d["support_length"] / 2)
        for level in range(2):
            book_height = height / 2
            bottom = level * book_height
            top_cover = box(
                "Book cover",
                (center, 0, bottom + book_height - 0.09),
                (d["support_length"], d["support_depth"], 0.18),
                book_cover,
                0.025,
            )
            box(
                "Book cover",
                (center, 0, bottom + 0.09),
                (d["support_length"], d["support_depth"], 0.18),
                book_cover,
                0.025,
            )
            box(
                "Pages",
                (center, 0, bottom + book_height / 2),
                (d["support_length"] - 0.25, d["support_depth"] - 0.35, book_height - 0.35),
                pages,
                0.055,
            )
        covers.append(top_cover)
        box(
            "Tape across the end",
            (sign * (span + overlap), 0, height + thickness + 0.025),
            (1.2, 2 * half_width, 0.05),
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
            middle = point + normal * rim / 2
            for face in (-1, 1):
                line = box(
                    "Pencil height mark", (middle.x, face * (half_width + 0.02), middle.z), (0.18, 0.03, rim), pencil, 0
                )
                line.rotation_euler.y = -sign * acos(normal.z)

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
    for sign, cover in zip((-1, 1), covers):
        evaluated = cover.evaluated_get(graph)
        corners = [evaluated.matrix_world @ Vector(v) for v in evaluated.bound_box]
        tab_tip = max(sign * v.co.x for v in mesh.vertices)
        book_edge = min(sign * v.x for v in corners)
        _check("Card overlap", tab_tip - book_edge, overlap)
        _check("Card contact", max(v.co.z for v in mesh.vertices) - thickness, max(v.z for v in corners))

    for mark in (starts[0], starts[2], starts[1]):
        point, normal = above_mark(mark, -1)
        ball.location = point + normal * ball_radius
        found, nearest, _, _ = finished.closest_point_on_mesh(ball.location)
        if not found or abs(point.x) >= span:
            raise ValueError("Release mark must be on the curved deck")
        _check("Ball touches deck", (nearest - ball.location).length, ball_radius, 0.005)
        _check("Measured start", nearest.z, mark, 0.08)
        clearance = half_width - max(abs(v.co.y) for v in ball.data.vertices)
        if clearance <= 0:
            raise ValueError("The ball must clear both rims at every mark")
        print(f"Start {mark:g} cm: deck contact at {nearest.z:.2f} cm, rim clearance {clearance:.2f} cm on both sides")
    ball.location = Vector((0, 0, thickness + ball_radius))
    _check("Gap between stacks", 2 * span, d["support_gap"], 0.5)
    print(
        f"Track fit verified: {length:g} cm card, {height:g} cm supports, {overlap:g} cm overlap per end, {2 * half_width:g} cm bed"
    )
