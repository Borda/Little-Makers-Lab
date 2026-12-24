"""Build the three-route magnetic maze and check the available clearance.

Purpose: Give the studio the assembled maze and verify that the clip, magnet case and supports fit its layout.
Scope: Read centimetres from the isolated lab's geometry settings. Check the printed corridors and the handling
    gap independently of attraction, cardboard sag and the child's ability to steer.
Usage: Run make model magnetic-maze or make render magnetic-maze from the repository root.
Outputs: Draw three right-angle routes, a steel clip, two supports and a sealed magnet and report fit measurements.
Failure: Reject route overlaps, insufficient space under the board or mismatched mesh sizes before publication.
Used by: The shared Blender studio for chapter previews and the illustrated lab card.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _clip(d, x, y, z):
    """Build the nested turns of the steel paper clip as a single wire."""
    wire = d["wire_diameter"]
    radius = (d["clip_width"] - wire) / 2
    end = (d["clip_length"] - wire) / 2
    pitch = 1.5 * wire
    bends = [
        (0, end - radius, radius, 0),
        (-pitch / 2, -end + radius - pitch / 2, radius - pitch / 2, pi),
        (0, end - radius - pitch, radius - pitch, 0),
    ]
    path = [(radius, -end + 2 * radius)]
    for cx, cy, r, start in bends:
        for i in range(25):
            angle = start + i * pi / 24
            path.append((cx + r * cos(angle), cy + r * sin(angle)))
    path.append((-radius + pitch, -end + 2 * radius))
    curve = bpy.data.curves.new("Spring wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire / 2
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, (px, py) in zip(spline.points, path):
        point.co = (px, py, 0, 1)
    steel = material("Nickel finish", (0.2, 0.24, 0.28), (18, 18, 18), 0.001, 0.22)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.83
    curve.materials.append(steel)
    clip = bpy.data.objects.new("Steel paper clip", curve)
    bpy.context.collection.objects.link(clip)
    clip.location = (x, y, z + wire / 2)
    return clip


def _route(d, start, width, height, ink):
    """Paint a right-angle corridor with equal start and finish allowances."""
    half = width / 2
    first, turn, end = d["start_y"], d["turn_y"], start + d["run_x"]
    # Extra half-width beyond each marker lets the clip start and finish centred.
    arrival = end + d["clip_length"] / 2
    departure = first - d["clip_length"] / 2
    points = [
        (start - half, departure),
        (start + half, departure),
        (start + half, turn - half),
        (arrival, turn - half),
        (arrival, turn + half),
        (start - half, turn + half),
    ]
    mesh = bpy.data.meshes.new("Drawn corridor")
    mesh.from_pydata([(x, y, height) for x, y in points], [], [(0, 1, 2, 3, 4, 5)])
    mesh.update()
    route = bpy.data.objects.new(f"Corridor {width} cm", mesh)
    bpy.context.collection.objects.link(route)
    mesh.materials.append(ink)
    return route


def _lines(d, start, width, height, pencil):
    """Draw the solid edges, open at both ends, and the dashed middle line of one route."""
    half, line = width / 2, 0.12
    first, turn, end = d["start_y"], d["turn_y"], start + d["run_x"]
    near, far = first - d["clip_length"] / 2, end + d["clip_length"] / 2
    for side in (-1, 1):
        x, y = start - side * half, turn + side * half
        box("Path edge", (x, (near + y) / 2, height), (line, y - near, 0.01), pencil, 0.001)
        box("Path edge", ((x + far) / 2, y, height), (far - x, line, 0.01), pencil, 0.001)
    for i in range(6):
        box("Middle dash", (start, first + i + 0.5, height), (0.08, 0.6, 0.01), pencil, 0.001)
    for i in range(3):
        box("Middle dash", (start + i + 0.5, turn, height), (0.6, 0.08, 0.01), pencil, 0.001)


def _bounds(obj):
    """Measure finished objects in table coordinates."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    if obj.type == "CURVE":
        points = [evaluated.matrix_world @ vertex.co for vertex in evaluated.to_mesh().vertices]
        evaluated.to_mesh_clear()
    else:
        points = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, card, books, clip, magnet, routes):
    """Check board support, each corridor width and the magnet's routes between the books."""
    (left, right), (front, back), (base, top) = _bounds(card)
    lower, upper = sorted(_bounds(book) for book in books)
    if any(not isclose(book[2][1], base, abs_tol=0.0001) for book in (lower, upper)):
        raise ValueError("Both books must contact the board")
    opening = (lower[1][1], upper[1][0])
    # Support order follows the front-to-back axis; both books have equal x bounds.
    mass = _bounds(magnet)
    if mass[2][1] - mass[2][0] >= base:
        raise ValueError("The case cannot move beneath the cardboard")
    measured_clip = _bounds(clip)
    clip_width = measured_clip[0][1] - measured_clip[0][0]
    if not isclose(measured_clip[2][0], top, abs_tol=0.0001):
        raise ValueError("The clip must lie on the card")
    previous = left
    for route, width, start in zip(routes, d["route_widths"], d["route_starts"]):
        (lo, hi), (near, far), _ = _bounds(route)
        if not (previous < lo < hi < right and front < near < far < back):
            raise ValueError("Corridors need clear separation on the card")
        previous = hi
        diameter = mass[0][1] - mass[0][0]
        if not opening[0] < d["start_y"] - diameter / 2 < d["turn_y"] + diameter / 2 < opening[1]:
            raise ValueError("The case crosses a book along the centre path")
        points = route.data.vertices
        if (
            not all(
                isclose(measured, width, abs_tol=0.0001)
                for measured in (points[1].co.x - points[0].co.x, points[4].co.y - points[3].co.y)
            )
            or width <= clip_width
        ):
            raise ValueError("Both legs need the planned width and clip clearance")
        print(f"Maze path {start:g}: {width:g} cm wide, {width - clip_width:.2f} cm straight clearance")
    print(f"Maze board {right - left:g} × {back - front:g} cm; open along {opening[1] - opening[0]:g} cm")


def assemble() -> None:
    """Assemble a cardboard board with drawn paths above two clothbound supports."""
    d = dimensions()
    table = material("Blue painted wood", (0.19, 0.37, 0.49), (0.4, 7, 5), 0.008)
    board = material("Kraft card", (0.76, 0.44, 0.21), (18, 18, 19), 0.01)
    ink = material("Cream routes", (0.93, 0.76, 0.52), (22, 22, 25), 0.005)
    marker = material("Dark pencil marks", (0.03, 0.09, 0.14), (21, 21, 20), 0.003)
    pencil = material("Brown pencil lines", (0.22, 0.08, 0.03), (20, 20, 20), 0.003)
    cloth = material("Navy cloth", (0.043, 0.15, 0.24), (15, 15, 15), 0.023)
    pages = material("Paper edges", (0.82, 0.76, 0.63), (1, 1, 35), 0.02)
    red = material("Coral case", (0.75, 0.047, 0.034), (21, 21, 22), 0.002, 0.29)
    span, depth, thickness, height = (
        d[key] for key in ("board_width", "board_depth", "board_thickness", "support_height")
    )
    book_depth = d["support_depth"]
    books = []
    for side in (-1, 1):
        y = side * (depth - book_depth) / 2
        box("Page block", (0, y, height / 2), (span - 0.4, book_depth - 0.3, height - 0.34), pages, 0.04)
        box("Book spine", (0, y + side * (book_depth / 2 - 0.12), height / 2), (span, 0.24, height), cloth, 0.08)
        box("Lower cover", (0, y, 0.09), (span, book_depth, 0.18), cloth, 0.05)
        books.append(box("Upper cover", (0, y, height - 0.09), (span, book_depth, 0.18), cloth, 0.05))
    card = box("Cardboard board", (0, 0, height + thickness / 2), (span, depth, thickness), board, 0.015)
    surface = height + thickness
    routes = []
    for x, width in zip(d["route_starts"], d["route_widths"]):
        routes.append(_route(d, x, width, surface + 0.002, ink))
        _lines(d, x, width, surface + 0.006, pencil)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=32, radius=0.25, depth=0.01, location=(x, d["start_y"], surface + 0.01)
        )
        bpy.context.object.data.materials.append(marker)
        box("Finish mark", (x + d["run_x"], d["turn_y"], surface + 0.01), (0.5, 0.5, 0.01), marker, 0.001)
    clip = _clip(d, d["route_starts"][1], d["start_y"], surface)
    # Park the same case beside the gap so its intact housing is visible in the opening.
    h = d["magnet_height"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=d["magnet_diameter"] / 2, depth=h, location=(19, -4, h / 2))
    case = bpy.context.object
    case.name = "Sealed magnet case"
    case.data.materials.append(red)
    bevel = case.modifiers.new("Rounded case", "BEVEL")
    bevel.width = 0.14
    bevel.segments = 6
    _check_fit(d, card, books, clip, case, routes)
    box("Table", (0, 0, -0.5), (110, 110, 1), table, 0.1)
    light((-20, -18, 28), (0, 0, 2), 5700, 19)
    light((15, 12, 18), (0, 0, 2), 2600, 16)
