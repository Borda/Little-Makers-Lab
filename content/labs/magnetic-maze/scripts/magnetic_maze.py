"""Build the shoebox maze table and check the available clearance.

Purpose: Give the studio the assembled table and verify that the sheet, clip, magnet and handle fit their places.
Scope: Read centimetres from the isolated lab's geometry settings. Check the drawn corridors and the room under the
    lid independently of attraction, cardboard sag and the child's ability to steer.
Usage: Run make model magnetic-maze or make render magnetic-maze from the repository root.
Outputs: Draw three right-angle routes in an upturned lid, a steel clip, a box with a window and a magnet on a tube
    and report fit measurements.
Failure: Reject route overlaps, a handle that cannot pass the window or reach a path and mismatched mesh sizes.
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


def _route(d, left, front, start, width, height, paper):
    """Lay a right-angle corridor with equal start and finish allowances."""
    half = width / 2
    x, first, turn = left + start, front + d["start_y"], front + d["turn_y"]
    # Half a clip beyond each marker lets the clip start and finish centred.
    arrival = x + d["run_x"] + d["clip_length"] / 2
    departure = first - d["clip_length"] / 2
    points = [
        (x - half, departure),
        (x + half, departure),
        (x + half, turn - half),
        (arrival, turn - half),
        (arrival, turn + half),
        (x - half, turn + half),
    ]
    mesh = bpy.data.meshes.new("Drawn corridor")
    mesh.from_pydata([(px, py, height) for px, py in points], [], [(0, 1, 2, 3, 4, 5)])
    mesh.update()
    route = bpy.data.objects.new(f"Corridor {width} cm", mesh)
    bpy.context.collection.objects.link(route)
    mesh.materials.append(paper)
    return route


def _lines(d, left, front, start, width, height, pencil, marker):
    """Draw the solid edges, open at both ends, the dashed middle line and both marks of one route."""
    half, line = width / 2, 0.12
    x, first, turn = left + start, front + d["start_y"], front + d["turn_y"]
    end = x + d["run_x"]
    near, far = first - d["clip_length"] / 2, end + d["clip_length"] / 2
    for side in (-1, 1):
        px, py = x - side * half, turn + side * half
        box("Path edge", (px, (near + py) / 2, height), (line, py - near, 0.01), pencil, 0.001)
        box("Path edge", ((px + far) / 2, py, height), (far - px, line, 0.01), pencil, 0.001)
    for i in range(6):
        box("Middle dash", (x, first + i + 0.5, height), (0.08, 0.6, 0.01), pencil, 0.001)
    for i in range(3):
        box("Middle dash", (x + i + 0.5, turn, height), (0.6, 0.08, 0.01), pencil, 0.001)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.25, depth=0.01, location=(x, first, height + 0.004))
    bpy.context.object.data.materials.append(marker)
    box("Finish mark", (end, turn, height + 0.004), (0.5, 0.5, 0.01), marker, 0.001)


def _bounds(obj):
    """Measure finished objects in table coordinates."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    if obj.type == "CURVE":
        points = [evaluated.matrix_world @ vertex.co for vertex in evaluated.to_mesh().vertices]
        evaluated.to_mesh_clear()
    else:
        points = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _shell(name, size, height, floor, wall, thick, card, gap=None):
    """Build an open tray from a floor and four walls.

    A gap is the margin and the depth of a window in the near wall.
    """
    width, depth = size
    parts = {"floor": box(f"{name} floor", (0, 0, floor + thick / 2), (width, depth, thick), card, 0.02)}
    middle = floor + height / 2
    x, y = (width - thick) / 2, (depth - thick) / 2
    parts["left"] = box(f"{name} left wall", (-x, 0, middle), (thick, depth, height), wall, 0.02)
    parts["right"] = box(f"{name} right wall", (x, 0, middle), (thick, depth, height), wall, 0.02)
    parts["far"] = box(f"{name} far wall", (0, y, middle), (width, thick, height), wall, 0.02)
    if gap is None:
        parts["near"] = box(f"{name} near wall", (0, -y, middle), (width, thick, height), wall, 0.02)
        return parts
    margin, cut = gap
    low = height - cut
    parts["sill"] = box(f"{name} sill", (0, -y, floor + low / 2), (width, thick, low), wall, 0.02)
    for key, side in (("near left", -1), ("near right", 1)):
        centre = (side * (width - margin) / 2, -y, floor + low + cut / 2)
        parts[key] = box(f"{name} {key} strip", centre, (margin, thick, cut), wall, 0.02)
    return parts


def _handle(d, x, y, kraft, red, tape):
    """Stand the cut tube on the table with the magnet taped on its folded tabs."""
    tall = d["roll_length"] - d["tab_length"]
    objects = []
    for name, radius, low, height, look in (
        ("Tube handle", d["roll_diameter"] / 2, 0, tall, kraft),
        ("Sealed magnet case", d["magnet_diameter"] / 2, tall, d["magnet_height"], red),
    ):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=height, location=(x, y, low + height / 2))
        part = bpy.context.object
        part.name = name
        part.data.materials.append(look)
        bevel = part.modifiers.new("Soft edge", "BEVEL")
        bevel.width, bevel.segments = 0.08, 4
        objects.append(part)
    top, reach = tall + d["magnet_height"], d["roll_diameter"] / 2
    drop = d["magnet_height"] + 1.6
    for along in (0, 1):
        size = (2 * reach + 0.06, 0.9, 0.03)
        box(
            "Tape over the case", (x, y, top + 0.01 + along * 0.02), (0.9, size[0], 0.03) if along else size, tape, 0.01
        )
        for side in (-1, 1):
            shift = side * (reach + 0.02)
            place = (x, y + shift, top - drop / 2) if along else (x + shift, y, top - drop / 2)
            box("Tape down the tube", place, (0.9, 0.03, drop) if along else (0.03, 0.9, drop), tape, 0.01)
    return objects


def _check_routes(d, sheet, clip, routes):
    """Check each corridor on the sheet and the clearance of the clip."""
    (left, right), (front, back), (_, top) = _bounds(sheet)
    measured = _bounds(clip)
    clip_width = measured[0][1] - measured[0][0]
    if not isclose(measured[2][0], top, abs_tol=0.0001):
        raise ValueError("The clip must lie on the sheet")
    previous = left
    for route, width, start in zip(routes, d["route_widths"], d["route_starts"]):
        (lo, hi), (near, far), _ = _bounds(route)
        if not (previous < lo < hi < right and front < near < far < back):
            raise ValueError("Corridors need clear separation on the sheet")
        previous = hi
        points = route.data.vertices
        legs = (points[1].co.x - points[0].co.x, points[4].co.y - points[3].co.y)
        if width <= clip_width or not all(isclose(leg, width, abs_tol=0.0001) for leg in legs):
            raise ValueError("Both legs need the planned width and clip clearance")
        print(f"Maze path {start:g}: {width:g} cm wide, {width - clip_width:.2f} cm straight clearance")


def _side_room(d, width, depth):
    """Find the least gap between the tube and a box wall while the magnet follows the middle lines."""
    radius, side = d["roll_diameter"] / 2, (width - d["sheet_width"]) / 2
    return min(
        side + d["route_starts"][0] - radius,
        width - side - d["route_starts"][-1] - d["run_x"] - radius,
        depth - d["sheet_front"] - d["turn_y"] - radius,
    )


def _check_table(d, body, lid, sheet, handle):
    """Check that the lid rests on the box and that the handle passes the window and reaches each path."""
    floor, far = _bounds(lid["floor"]), _bounds(body["far"])
    if not isclose(floor[2][0], far[2][1], abs_tol=0.0001):
        raise ValueError("The lid must rest on the box walls")
    if floor[0][0] > far[0][0] or floor[0][1] < far[0][1] or floor[1][1] < far[1][1]:
        raise ValueError("The lid must cover all box walls")
    paper = _bounds(sheet)
    walls = (
        _bounds(lid["left"])[0][1],
        _bounds(lid["right"])[0][0],
        _bounds(lid["near"])[1][1],
        _bounds(lid["far"])[1][0],
    )
    if not (walls[0] < paper[0][0] and paper[0][1] < walls[1] and walls[2] < paper[1][0] and paper[1][1] < walls[3]):
        raise ValueError("The sheet must lie inside the lid rims")
    tube, case = (_bounds(part) for part in handle)
    tall = case[2][1] - tube[2][0]
    window = (_bounds(body["near left"])[0][1], _bounds(body["near right"])[0][0])
    sill = _bounds(body["sill"])[2][1]
    if tall >= floor[2][0] - sill or tube[0][1] - tube[0][0] >= window[1] - window[0]:
        raise ValueError("The handle cannot pass the window")
    print(f"Maze window {window[1] - window[0]:g} × {floor[2][0] - sill:g} cm; handle {tall:g} cm tall")
    least = d["least_box"]
    for name, size in (("model", (d["lid_width"], d["lid_depth"], d["box_height"])), ("smallest", least)):
        room = _side_room(d, *size[:2])
        if room < d["finger_room"] or size[2] <= max(tall, d["window_depth"]):
            raise ValueError(f"The hand has no room in the {name} box")
        print(f"Maze {name} box {size[0]:g} × {size[1]:g} × {size[2]:g} cm: {room:.2f} cm beside the tube")


def assemble() -> None:
    """Assemble an upturned lid with drawn paths on a shoebox with a window."""
    d = dimensions()
    table = material("Blue painted wood", (0.42, 0.53, 0.58), (0.4, 7, 5), 0.008)
    inside = material("Kraft card", (0.72, 0.45, 0.23), (18, 18, 19), 0.01)
    outside = material("Coloured card", (0.03, 0.25, 0.33), (18, 18, 19), 0.006)
    paper = material("White paper", (0.86, 0.84, 0.78), (22, 22, 25), 0.003)
    marker = material("Dark pencil marks", (0.03, 0.09, 0.14), (21, 21, 20), 0.003)
    pencil = material("Brown pencil lines", (0.22, 0.08, 0.03), (20, 20, 20), 0.003)
    tape = material("Paper tape", (0.86, 0.72, 0.36), (20, 20, 20), 0.003)
    red = material("Coral case", (0.75, 0.047, 0.034), (21, 21, 22), 0.002, 0.29)
    thick, height = d["card_thickness"], d["box_height"]
    outer = (d["lid_width"] + 2 * thick, d["lid_depth"] + 2 * thick)
    base = (d["lid_width"] - 2 * d["lid_play"], d["lid_depth"] - 2 * d["lid_play"])
    body = _shell("Box", base, height, 0, outside, thick, inside, (d["window_margin"], d["window_depth"]))
    lid = _shell("Lid", outer, d["lid_wall"], height, outside, thick, inside)
    # Kraft linings show the unprinted inner faces of the lid.
    rim, middle = d["lid_wall"] - 0.06, height + d["lid_wall"] / 2
    for side in (-1, 1):
        box("Lid lining", (side * (d["lid_width"] / 2 - 0.02), 0, middle), (0.04, d["lid_depth"], rim), inside, 0.005)
        box("Lid lining", (0, side * (d["lid_depth"] / 2 - 0.02), middle), (d["lid_width"], 0.04, rim), inside, 0.005)
    left, front = -d["sheet_width"] / 2, -d["lid_depth"] / 2 + d["sheet_front"]
    surface = height + thick + d["sheet_thickness"]
    sheet = box(
        "Paper sheet",
        (0, front + d["sheet_depth"] / 2, surface - d["sheet_thickness"] / 2),
        (d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]),
        paper,
        0.001,
    )
    routes = []
    for start, width in zip(d["route_starts"], d["route_widths"]):
        routes.append(_route(d, left, front, start, width, surface + 0.002, paper))
        _lines(d, left, front, start, width, surface + 0.006, pencil, marker)
    for sx in (-1, 1):
        for sy in (0, 1):
            corner = (sx * d["sheet_width"] / 2, front + sy * d["sheet_depth"], surface + 0.01)
            strip = box("Corner tape", corner, (2.2, 1, 0.02), tape, 0.005)
            strip.rotation_euler.z = sx * (1 - 2 * sy) * pi / 4
    clip = _clip(d, left + d["route_starts"][1], front + d["start_y"], surface)
    x, y = outer[0] / 2 + 0.02, outer[1] / 2 + 0.02
    for px, py in ((-x + 1.6, -y), (x - 1.6, -y), (-6, y), (6, y)):
        box("Lid tape", (px, py, height), (1.9, 0.04, 4), tape, 0.01)
    for side in (-1, 1):
        box("Lid tape", (side * x, 0, height), (0.04, 1.9, 4), tape, 0.01)
    handle = _handle(d, 9, -15, inside, red, tape)
    _check_routes(d, sheet, clip, routes)
    _check_table(d, body, lid, sheet, handle)
    box("Table", (0, 0, -0.5), (110, 110, 1), table, 0.1)
    light((-20, -26, 36), (0, 0, 6), 7600, 20)
    light((18, 14, 26), (0, 0, 6), 3000, 16)
