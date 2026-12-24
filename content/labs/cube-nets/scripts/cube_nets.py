"""Model paper cube nets and check face coverage after folding, plus the optional toothpick cube and pyramid.

Purpose: Determine which of the three patterns covers the cube and render a flat row of four with two loose squares beside a folded sample,
    so the opening does not give away an answer.
    For the optional toothpick cube and square pyramid, count the corners, edges and faces of each assembled frame,
    compare them with the folded paper cube and check that every blunt stick end grips its clay ball without
    touching another stick inside it.
Scope: Dimensions are in centimetres. Each fold is an ideal 90-degree hinge. The folding check counts geometric faces
    and their edges without deforming the paper. The clay balls are spheres and the snipped toothpicks are straight
    rods of equal length. The frames are counted as built on the table, not tested for stiffness.
Usage: Run make model cube-nets or make render cube-nets from the repository root.
Outputs: Write face and edge counts to the Blender log and populate the shared studio scene with paper squares and a cube.
    The toothpick frames stand beside them, hidden from renders, and their checks are reported too.
Failure: Raise an error when the predicted face or edge counts do not match the assembled paper panels or frames.
Used by: The local Blender workflow for the standalone cube nets card, its cover and the optional toothpick sheet.
"""

from collections import Counter
from itertools import combinations
from math import isclose, sqrt

import bmesh
import bpy
from geometry import check_length, segment_gap, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# Each blunt stick end must stay at least this deep inside its clay ball.
MIN_GRIP = 0.4
# Expected corners, edges and faces of the folded paper cube and the two frames the child compares with it.
EXPECTED = {"paper cube": (8, 12, 6), "toothpick cube": (8, 12, 6), "square pyramid": (5, 8, 5)}
# Snipped toothpicks vary in length. Report the frame sizes across this range in centimetres.
LENGTH_RANGE = (5.5, 6.5)
# The frames stand beside the paper squares, hidden from renders so the opening image is unchanged.
FRAME_ORIGIN = Vector((30, 0, 0))
# Ball centres of a square, counted anticlockwise from the front left seen from above.
SQUARE = ((0, 0), (1, 0), (1, 1), (0, 1))
TOLERANCE = 1e-9


def _loose_parts(side: float, thickness: float, finish, extra, crease) -> None:
    """Lay out the row of four squares with its folds and the two squares the child has to place."""
    left, row = -8.8, 0.9
    for col in range(4):
        x = left + col * side
        box("Row square", (x, row, thickness / 2), (side, side, thickness), finish, 0)
        if col:
            box("Fold", (x - side / 2, row, thickness), (0.05, side, 0.003), crease, 0)
    for x, angle in ((-7.6, 0.12), (-3.2, -0.16)):
        part = box("Loose square", (x, -3.3, thickness / 2), (side, side, thickness), extra, 0)
        part.rotation_euler.z = angle


def _folded_mesh(label, tabs, side, finish, extra) -> tuple[int, int, int]:
    """Measure which full cube faces and edges the six folded squares cover.

    Returns the corners, paired edges and distinct faces of the folded paper.
    """
    # The four squares in the row wrap around one cross section. The tab's row chooses the cap.
    vertices = [(x * side, y * side, z * side) for z in (0, 1) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    sides = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    caps = {-1: (3, 2, 1, 0), 1: (4, 5, 6, 7)}
    panels = sides + [caps[row] for _, row in tabs]
    mesh = bpy.data.meshes.new(f"{label} folded paper")
    mesh.from_pydata(vertices, [], panels)
    mesh.update()
    coverage = Counter(frozenset(polygon.vertices) for polygon in mesh.polygons)
    edge_contacts = Counter(edge for polygon in mesh.polygons for edge in polygon.edge_keys)
    if any(not isclose(polygon.area, side**2, abs_tol=0.0001) for polygon in mesh.polygons):
        raise ValueError(f"{label} has a non-square panel")
    expected = (5, 4) if label == "C" else (6, 12)
    measured = len(coverage), sum(count == 2 for count in edge_contacts.values())
    if measured != expected:
        raise ValueError(f"{label}: expected {expected}, measured {measured}")
    print(f"{label}: {len(coverage)} distinct faces, {measured[1]} paired edges, each square {side:.2f} cm")
    if label == "A":
        sample = bpy.data.objects.new("Folded sample", mesh)
        bpy.context.collection.objects.link(sample)
        sample.location = (5.2, -1.4, 0)
        mesh.materials.append(finish)
        mesh.materials.append(extra)
        for polygon in mesh.polygons[len(sides) :]:
            polygon.material_index = 1
    return len(mesh.vertices), measured[1], measured[0]


def _net_folds(cells: set) -> int:
    """Count the edges two squares share in the flat net.

    Each one becomes a fold.
    """
    return sum((col + 1, row) in cells for col, row in cells) + sum((col, row + 1) in cells for col, row in cells)


def _frames(spacing: float) -> dict[str, tuple[list[Vector], list[tuple[int, int]]]]:
    """Place the ball centres and list the toothpick edges of the cube and the square pyramid."""
    base = [Vector((x * spacing, y * spacing, 0)) for x, y in SQUARE]
    ring = [(i, (i + 1) % 4) for i in range(4)]
    cube = base + [point + Vector((0, 0, spacing)) for point in base]
    cube_sticks = ring + [(a + 4, b + 4) for a, b in ring] + [(i, i + 4) for i in range(4)]
    # Four equal sloping sticks put the top ball above the middle of the square at this height.
    apex = Vector((spacing / 2, spacing / 2, spacing / sqrt(2)))
    pyramid_sticks = ring + [(i, 4) for i in range(4)]
    return {"toothpick cube": (cube, cube_sticks), "square pyramid": ([*base, apex], pyramid_sticks)}


def _hull_counts(points: list[Vector]) -> tuple[int, int, int, set]:
    """Wrap the ball centres in their convex hull, merge flat triangles and count corners, edges and faces."""
    mesh = bmesh.new()
    for point in points:
        mesh.verts.new(point)
    bmesh.ops.convex_hull(mesh, input=mesh.verts[:])
    bmesh.ops.dissolve_limit(mesh, angle_limit=0.001, verts=mesh.verts[:], edges=mesh.edges[:])

    def nearest(co: Vector) -> int:
        return min(range(len(points)), key=lambda i: (points[i] - co).length)

    edges = {frozenset(nearest(vertex.co) for vertex in edge.verts) for edge in mesh.edges}
    counts = len(mesh.verts), len(mesh.edges), len(mesh.faces)
    mesh.free()
    return (*counts, edges)


def _stick(a: Vector, b: Vector, d: dict, finish) -> tuple[float, float]:
    """Centre a snipped toothpick between two ball centres and return how far each end stops from its centre."""
    length = d["toothpick_length"] - 2 * d["tip_cut"]
    axis = (b - a).normalized()
    part = smooth_cylinder("Toothpick", (a + b) / 2, d["toothpick_diameter"] / 2, length, finish, sides=12)
    part.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
    part.hide_render = True
    bpy.context.view_layer.update()
    finished = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    reach = [(finished.matrix_world @ vertex.co - a).dot(axis) for vertex in finished.data.vertices]
    check_length("Snipped toothpick", max(reach) - min(reach), length)
    return min(reach), (b - a).length - max(reach)


def _fit_sticks(points: list[Vector], sticks: list, d: dict, finish) -> dict[int, list[Vector]]:
    """Fit every toothpick of one frame and list the directions of the stick ends inside each ball."""
    radius = d["ball_diameter"] / 2
    inside: dict[int, list[Vector]] = {i: [] for i in range(len(points))}
    for a, b in sticks:
        gaps = _stick(FRAME_ORIGIN + points[a], FRAME_ORIGIN + points[b], d, finish)
        axis = (points[b] - points[a]).normalized()
        for key, gap, direction in ((a, gaps[0], axis), (b, gaps[1], -axis)):
            if not 0 < gap <= radius - MIN_GRIP:
                raise ValueError(f"Each stick end must stop short of the ball centre and grip {MIN_GRIP} cm of clay")
            inside[key].append(direction)
    return inside


def _ball_margin(directions: list[Vector], d: dict) -> float:
    """Return the narrowest clearance between two stick ends inside one clay ball."""
    radius = d["ball_diameter"] / 2
    start = radius - d["toothpick_depth"]
    return min(
        segment_gap(u * start, u * radius, w * start, w * radius) - d["toothpick_diameter"]
        for u, w in combinations(directions, 2)
    )


def _shape_balls(points: list[Vector], d: dict, clay) -> None:
    """Add a clay ball at every corner of a frame, hidden from renders."""
    for point in points:
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=d["ball_diameter"] / 2, location=FRAME_ORIGIN + point, segments=24, ring_count=12
        )
        ball = bpy.context.object
        ball.name = "Clay ball"
        ball.data.materials.append(clay)
        ball.hide_render = True


def _check_frames(d: dict, paper_edges: int) -> None:
    """Count corners, edges and faces of both toothpick frames and check every joint inside the clay."""
    radius, depth = d["ball_diameter"] / 2, d["toothpick_depth"]
    length = d["toothpick_length"] - 2 * d["tip_cut"]
    spacing = length + 2 * (radius - depth)
    wood = material("Pale toothpick wood", (0.86, 0.7, 0.45), (40, 40, 4), 0.002)
    clay = material("Orange modelling clay", (0.85, 0.32, 0.12), (3, 3, 3), 0.01, 0.8)
    for name, (points, sticks) in _frames(spacing).items():
        for a, b in sticks:
            check_length(f"{name.capitalize()} ball spacing", (points[b] - points[a]).length, spacing)
        corners, edges, faces, outline = _hull_counts(points)
        if outline != {frozenset(stick) for stick in sticks}:
            raise ValueError(f"{name}: every outside edge needs exactly one toothpick")
        if (corners, edges, faces) != EXPECTED[name]:
            raise ValueError(f"{name}: expected {EXPECTED[name]}, measured {(corners, edges, faces)}")
        inside = _fit_sticks(points, sticks, d, wood)
        margin = min(_ball_margin(directions, d) for directions in inside.values())
        if margin <= 0:
            raise ValueError(f"{name}: two sticks would meet inside a clay ball")
        _shape_balls(points, d, clay)
        held = sorted(Counter(len(directions) for directions in inside.values()).items())
        height = max(point.z for point in points) + 2 * radius
        print(
            f"{name}: {corners} clay balls, {edges} toothpicks, {faces} faces; sticks per ball {held}; "
            f"grip {depth:.2f} cm; narrowest gap between sticks {margin:.3f} cm; "
            f"{spacing + 2 * radius:.2f} cm wide, {height:.2f} cm tall"
        )
    if paper_edges != EXPECTED["toothpick cube"][1]:
        raise ValueError("The folded paper cube and the toothpick cube must have the same number of edges")
    for snipped in LENGTH_RANGE:
        side = snipped + 2 * (radius - depth)
        print(
            f"Toothpicks snipped to {snipped:.1f} cm: cube {side + 2 * radius:.2f} cm wide, "
            f"pyramid {side / sqrt(2) + 2 * radius:.2f} cm tall"
        )


def assemble() -> None:
    """Check all three fold patterns and stage the loose squares with a finished cube."""
    d = dimensions()
    side, thickness = d["side"], d["paper_thickness"]
    paper = material("Mint paper", (0.18, 0.63, 0.48), (35, 38, 30), 0.003)
    extra = material("Yellow paper", (0.93, 0.62, 0.14), (35, 38, 30), 0.003)
    table = material("Slate table", (0.09, 0.19, 0.32), (4, 6, 9), 0.012)
    crease = material("Graphite folds", (0.045, 0.059, 0.086), (11, 12, 14), 0.003)
    box("Table", (0, 0, -0.5), (90, 75, 1), table, 0.08)
    measured = {label: _folded_mesh(label, tabs, side, paper, extra) for label, tabs in d["tabs"].items()}
    cells = {(i, 0) for i in range(4)} | {tuple(tab) for tab in d["tabs"]["A"]}
    _loose_parts(side, thickness, paper, extra, crease)
    if measured["A"] != EXPECTED["paper cube"]:
        raise ValueError(f"Paper cube A: expected {EXPECTED['paper cube']}, measured {measured['A']}")
    folds = _net_folds(cells)
    print(f"Paper cube A: {folds} folds and {measured['A'][1] - folds} taped seams make {measured['A'][1]} edges")
    _check_frames(d, measured["A"][1])
    light((-16, -12, 29), (0, 0, 0), 13500, 21)
    light((17, 15, 22), (0, 0, 0), 6800, 17)
