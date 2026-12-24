"""Model a box automaton with three interchangeable cams and a paper dancer.

Purpose: Check the card's frame, sliding follower and fit of each rotating profile.
Scope: Import dimensions in centimetres and sweep the cam outlines underneath a flat follower.
    This checks rigid geometry and identifies the rise pattern. It does not simulate friction,
    tape strength, bending of the card, rebound or the speed of the dancer.
Usage: Run make model cam-dancer or make lab cam-dancer from the repository root.
Outputs: Add the box, follower and one fitted cam to the scene used by the shared studio.
Failure: Raise ValueError if a moving part intersects the box or loses cam contact.
Used by: The shared Blender studio for model checks and the lab and chapter openings.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, length, rotation=(0, 0, 0), finish=None):
    """Build a shaft, straw sleeve or temporary circular punch."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=radius, depth=length, location=location, rotation=rotation)
    obj = bpy.context.object
    obj.name = name
    if finish:
        obj.data.materials.append(finish)
    return obj


def _drill(part, punch):
    """Cut a real opening so the wall does not intersect the finished shaft."""
    cutter = part.modifiers.new("Opening", "BOOLEAN")
    cutter.object = punch
    cutter.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = part
    if len(part.modifiers) > 1:
        bpy.ops.object.modifier_move_up(modifier=cutter.name)
    bpy.ops.object.modifier_apply(modifier=cutter.name)
    bpy.data.objects.remove(punch, do_unlink=True)


def _profile(name, d, axes, offset, y, finish):
    """Connect the edge of a disc or oval to a centred pencil opening."""
    thickness = d["cam_thickness"] / 2
    count = 72
    # The outer circle can be shifted in its own plane while its bore stays on the axle.
    angles = [2 * pi * i / count for i in range(count)]
    bore = d["axle_diameter"] / 2
    points = []
    for side in (-thickness, thickness):
        points.extend((side, axes[0] * cos(t) + offset, axes[1] * sin(t)) for t in angles)
        points.extend((side, bore * cos(t), bore * sin(t)) for t in angles)
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, j + count, i + count),
                (i + 2 * count, i + 3 * count, j + 3 * count, j + 2 * count),
                (i, i + 2 * count, j + 2 * count, j),
                (i + count, j + count, j + 3 * count, i + 3 * count),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    obj.location = (0, y, d["axle_height"])
    return obj


def _bounds(obj, axis):
    """Measure finished mesh bounds in the studio's world coordinates."""
    positions = [(obj.matrix_world @ Vector(vertex))[axis] for vertex in obj.bound_box]
    return min(positions), max(positions)


def _check_fit(d, cam, shoe, straw, follower, expected):
    """Sweep real mesh outlines in five-degree increments under the flat follower."""
    _, depth, _ = d["frame"]
    z = d["axle_height"]
    roof_clearance = float("inf")
    heights = []
    shoe_limits = _bounds(shoe, 1)
    for i in range(72):
        cam.rotation_euler.x = 2 * pi * i / 72
        bpy.context.view_layer.update()
        points = [cam.matrix_world @ vertex.co for vertex in cam.data.vertices]
        contact = max(points, key=lambda point: point.z)
        heights.append(contact.z - z)
        gap = _bounds(straw, 2)[0] - contact.z - d["shoe_thickness"]
        roof_clearance = min(roof_clearance, gap)
        if gap <= 0 or contact.z + d["follower_length"] <= _bounds(straw, 2)[1]:
            raise ValueError(f"{cam.name} traps the follower at the straw")
        if not shoe_limits[0] < contact.y < shoe_limits[1]:
            raise ValueError(f"{cam.name} runs out from under the follower square")
        if (
            min(point.z for point in points) <= d["wall"]
            or max(abs(point.y) for point in points) >= depth / 2 - d["wall"]
        ):
            raise ValueError(f"{cam.name} reaches the floor or back wall")
    travel = max(heights) - min(heights)
    peaks = sum(
        value - max(heights[i - 1], heights[(i + 1) % len(heights)]) > 0.0001 for i, value in enumerate(heights)
    )
    width = _bounds(follower, 0)[1] - _bounds(follower, 0)[0]
    if peaks != expected or width >= d["straw_bore"]:
        raise ValueError(f"{cam.name} has an unexpected rise pattern or rod fit")
    expected_travel = (0, 2 * d["eccentricity"], (d["oval_axes"][0] - d["oval_axes"][1]) / 2)
    if not isclose(travel, expected_travel[expected], abs_tol=0.005):
        raise ValueError(f"{cam.name} stroke differs from the intended profile")
    print(f"{cam.name}: {peaks} rises, {travel:.2f} cm travel, {roof_clearance:.2f} cm clear above foot")
    cam.rotation_euler.x = 0


def _dancer(z, paper_y):
    """Cut a raised-arm dancer silhouette from a single sheet for the opening view."""
    # The outline follows the cutting sheet, measured from the lowest foot.
    outline = [(0.78 * cos(pi * a / 180), 5.35 + 0.78 * sin(pi * a / 180)) for a in range(-60, 241, 30)]
    outline += [
        (-0.75, 4.35),
        (-1.3, 4.8),
        (-1.75, 5.75),
        (-2.3, 5.75),
        (-2.05, 4.45),
        (-1.05, 3.4),
        (-0.8, 2.6),
        (-1.35, 1.75),
        (-2.35, 1.25),
        (-2.45, 0.65),
        (-1.9, 0.5),
        (-0.6, 1.1),
        (0, 1.35),
        (0.45, 1.0),
        (0.4, 0.1),
        (1.35, 0),
        (1.35, 1.6),
        (0.8, 2.6),
        (1.05, 3.4),
        (2.05, 4.45),
        (2.3, 5.75),
        (1.75, 5.75),
        (1.3, 4.8),
        (0.75, 4.35),
    ]
    size = 1.15
    paper = material("Coral paper dancer", (0.84, 0.12, 0.10), (15, 15, 15), 0.019)
    mesh = bpy.data.meshes.new("Paper dancer")
    mesh.from_pydata([(size * x, paper_y, z - 3.6 + size * y) for x, y in outline], [], [list(range(len(outline)))])
    obj = bpy.data.objects.new("Paper dancer", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(paper)
    obj.modifiers.new("Paper", "SOLIDIFY").thickness = 0.055


def assemble() -> None:
    """Check all cams and show the centred oval below the paper figure."""
    d = dimensions()
    width, depth, roof = d["frame"]
    wall, z, y = d["wall"], d["axle_height"], 0
    tan = material("Corrugated carton", (0.53, 0.30, 0.15), (16, 16, 26), 0.045)
    yellow = material("Ochre pencil lacquer", (0.92, 0.45, 0.045), (21, 21, 3), 0.009)
    blue = material("Blue cam", (0.016, 0.25, 0.51), (16, 16, 16), 0.015)
    green = material("Teal guide", (0.04, 0.45, 0.41), (16, 16, 16), 0.008)
    wood = material("Bamboo follower", (0.86, 0.58, 0.24), (15, 15, 2), 0.012)
    for x in (-width / 2 + wall / 2, width / 2 - wall / 2):
        side = box("Box side", (x, 0, roof / 2), (wall, depth, roof - 2 * wall), tan, 0.05)
        _drill(side, _cylinder("Shaft opening", (x, y, z), d["axle_hole"] / 2, 1, (0, pi / 2, 0)))
    box("Back", (0, (depth - wall) / 2, roof / 2), (width, wall, roof), tan, 0.05)
    box("Floor", (0, 0, wall / 2), (width, depth, wall), tan, 0.05)
    lid = box("Lid", (0, 0, roof - wall / 2), (width, depth, wall), tan, 0.05)
    _drill(lid, _cylinder("Straw opening", (0, y, roof), 0.36, 1))
    straw_level = roof + 0.65
    straw = _cylinder("Short straw", (0, y, straw_level), 0.36, d["straw_length"], finish=green)
    _drill(straw, _cylinder("Straw bore", (0, y, straw_level), d["straw_bore"] / 2, d["straw_length"] + 1))

    shaft = _cylinder("Pencil shaft", (0, y, z), d["axle_diameter"] / 2, d["axle_length"], (0, pi / 2, 0), yellow)
    span = d["crank"]
    # The hole sits half a strip width from the lower end, and the strip runs close to the box.
    x = width / 2 + 0.7
    crank = box(
        "Card crank",
        (x, y, z + span / 2 - d["crank_width"] / 2),
        (d["cam_thickness"], d["crank_width"], span),
        green,
        0.05,
    )
    _drill(crank, _cylinder("Crank opening", (x, y, z), d["axle_diameter"] / 2, 2, (0, pi / 2, 0)))
    stick = d["follower_length"]
    major, minor = (value / 2 for value in d["oval_axes"])
    shoe_top = z + minor + d["shoe_thickness"]
    shoe = box(
        "Follower square",
        (0, y, shoe_top - d["shoe_thickness"] / 2),
        (d["shoe"], d["shoe"], d["shoe_thickness"]),
        tan,
        0.062,
    )
    follower = _cylinder("Blunt skewer", (0, y, shoe_top + stick / 2), d["follower_diameter"] / 2, stick, finish=wood)
    _dancer(shoe_top + stick, y - d["follower_diameter"] / 2)

    bpy.context.view_layer.update()
    if _bounds(shaft, 0)[1] <= width / 2 or _bounds(crank, 0)[0] <= width / 2:
        raise ValueError("Shaft and crank must extend outside the box")
    if span - d["crank_width"] / 2 >= z:
        raise ValueError("The crank must clear the table")
    if d["axle_hole"] <= d["axle_diameter"]:
        raise ValueError("Shaft holes require running clearance")
    r = d["round_diameter"] / 2
    for name, axes, offset, peaks in (
        ("Cam A", (r, r), 0, 0),
        ("Cam B", (r, r), d["eccentricity"], 1),
        ("Cam C", (major, minor), 0, 2),
    ):
        cam = _profile(name, d, axes, offset, y, blue)
        _check_fit(d, cam, shoe, straw, follower, peaks)
        if peaks != 2:
            bpy.data.objects.remove(cam, do_unlink=True)
    table = material("Pale blue desktop", (0.54, 0.71, 0.75), (8, 8, 8), 0.009)
    box("Table", (0, 0, -0.75), (150, 150, 1.5), table, 0.14)
    light((-20, -25, 36), (0, 0, 13), 14500, 13)
    light((25, -10, 28), (0, 0, 13), 8500, 16)
