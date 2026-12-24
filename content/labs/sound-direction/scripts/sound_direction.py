"""Build the three rustling positions at one distance around a seated listener.

Purpose: Give the paper-rustling guide a measured setup view of the chair, floor marks and source.
Scope: Read centimetres from out/geometry.json. Wooden figures identify the listener and helper, with the
    paper model at the listener's ear height over the left tape mark. The scene checks placement only.
Usage: Run make model sound-direction for a geometry check or make render sound-direction for local artwork.
Outputs: Add the chair, markers, paper and wooden position figures. Report the checked distance and height.
Failure: Raise ValueError if any source position is at an unequal distance or fails to clear the chair.
Used by: The shared workshop studio for this lab's opening and publication cover images.
"""

from math import hypot, isclose, pi

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _oval(name, center, size, surface):
    """Make a rounded natural wood part for the role figures."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=18, radius=0.5, location=center)
    figure = bpy.context.object
    figure.name = name
    figure.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    figure.data.materials.append(surface)
    for face in figure.data.polygons:
        face.use_smooth = True
    return figure


def _bounds(item, graph):
    """Read the evaluated bounds in scene centimetres."""
    placed = item.evaluated_get(graph)
    points = [placed.matrix_world @ Vector(corner) for corner in placed.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _paper(d, surface):
    """Fold a sheet lengthwise into an open shallow V that reads as paper."""
    w, h = d["paper_width"] / 2, d["paper_depth"] / 2
    mesh = bpy.data.meshes.new("Folded paper sheet")
    mesh.from_pydata(
        [(-w, -h, 2), (0, -h, -2), (w, -h, 2), (-w, h, 2), (0, h, -2), (w, h, 2)],
        [],
        [(0, 1, 4, 3), (1, 2, 5, 4)],
    )
    mesh.update()
    paper = bpy.data.objects.new("Rustling sheet", mesh)
    bpy.context.collection.objects.link(paper)
    paper.location = (0, d["distance"], d["ear_height"])
    mesh.materials.append(surface)
    thickness = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    thickness.thickness = 0.03
    thickness.offset = 0
    return paper


def assemble() -> None:
    """Check all floor marks relative to the chair and place a paper sample."""
    d = dimensions()
    reach, ear = d["distance"], d["ear_height"]
    width, depth, seat = d["seat_width"], d["seat_depth"], d["seat_height"]
    tape_w, tape_d = d["tape_width"], d["tape_depth"]
    walnut = material("Warm varnished wood", (0.35, 0.14, 0.061), (6, 8, 24), 0.055)
    blue = material("Blue painted figure", (0.018, 0.27, 0.65), (8, 8, 18), 0.018)
    red = material("Rust painted figure", (0.70, 0.147, 0.075), (8, 8, 18), 0.018)
    beech = material("Light wood", (0.71, 0.43, 0.22), (6, 12, 21), 0.027)
    gold = material("Yellow masking tape", (0.94, 0.64, 0.07), (8, 8, 8), 0.007)
    white = material("Off-white paper", (0.96, 0.93, 0.78), (11, 11, 11), 0.008)

    chair = box("Chair seat", (0, 0, seat - 2), (width, depth, 4), walnut, 1.1)
    for x in (-width / 2 + 5, width / 2 - 5):
        for y in (-depth / 2 + 5, depth / 2 - 5):
            box("Chair leg", (x, y, (seat - 4) / 2), (4.8, 4.8, seat - 4), walnut, 0.65)
        box("Chair back upright", (x, -depth / 2 + 5, seat + 17), (4.8, 4.8, 34), walnut, 0.65)
    box("Chair back", (0, -depth / 2 + 5, seat + 28), (width - 1, 4.8, 12), walnut, 1.0)

    # The seated wooden figure looks forwards along the positive y axis.
    listener = _oval("Listener head", (0, 0, ear), (17, 18, 19), beech)
    _oval("Listener torso", (0, 0, (ear + seat) / 2), (27, 21, ear - seat), blue)
    for side in (-1, 1):
        _oval("Listener thigh", (side * 7, 11, seat + 3), (10, 28, 12), blue)
        _oval("Listener calf", (side * 7, 23, seat / 2 + 3), (8, 10, seat - 10), blue)
        _oval("Listener shoe", (side * 7, 27, 5), (10, 21, 10), walnut)

    # Build the helper facing the chair, then turn the setup onto the left-hand mark.
    helper = [
        _oval("Helper head", (0, reach + 26, 132), (19, 19, 21), beech),
        _oval("Helper torso", (0, reach + 26, 101), (37, 24, 49), red),
    ]
    for side in (-1, 1):
        helper.append(_oval("Helper leg", (side * 9, reach + 26, 42), (13, 15, 85), walnut))
        helper.append(_oval("Helper shoe", (side * 9, reach + 22, 6), (14, 26, 12), walnut))
        helper.append(_oval("Helper hand", (side * 12, reach + 4, ear), (8, 16, 8), beech))
        forearm = _oval("Helper forearm", (side * 17, reach + 17, ear + 3), (9, 25, 9), red)
        forearm.rotation_euler.z = side * -0.31
        helper.append(forearm)
    sheet = _paper(d, white)
    bpy.context.view_layer.update()
    turn = Matrix.Rotation(pi / 2, 4, "Z")
    for item in [*helper, sheet]:
        item.matrix_world = turn @ item.matrix_world

    marks = [
        box("Left position", (-reach, 0, 0.03), (tape_d, tape_w, 0.06), gold, 0.015),
        box("Front position", (0, reach, 0.03), (tape_w, tape_d, 0.06), gold, 0.015),
        box("Back position", (0, -reach, 0.03), (tape_w, tape_d, 0.06), gold, 0.015),
    ]
    graph = bpy.context.evaluated_depsgraph_get()
    head_x, head_y, head_z = (sum(axis) / 2 for axis in _bounds(listener, graph))
    (west, east), (back, front), _ = _bounds(chair, graph)
    for mark in marks:
        (x0, x1), (y0, y1), (floor, _) = _bounds(mark, graph)
        radius = hypot((x0 + x1) / 2 - head_x, (y0 + y1) / 2 - head_y)
        if not isclose(radius, reach, abs_tol=1e-4) or not isclose(floor, 0, abs_tol=1e-5):
            raise ValueError(f"{mark.name} must be flat and {reach:g} cm from the listener")
        if not (x1 < west or x0 > east or y0 > front or y1 < back):
            raise ValueError(f"{mark.name} overlaps the chair")
        print(f"{mark.name}: {radius:g} cm from listener, source height {head_z:g} cm")
    px, py, pz = (sum(axis) / 2 for axis in _bounds(sheet, graph))
    if not (
        isclose(px, marks[0].location.x, abs_tol=1e-4)
        and isclose(py, marks[0].location.y, abs_tol=1e-4)
        and isclose(pz, head_z, abs_tol=0.03)
    ):
        raise ValueError("The paper must be over the left mark and level with the listener's ears")
    print(f"Paper source checked: height {pz:.2f} cm above the left mark")

    floor = material("Quiet blue-green room floor", (0.26, 0.45, 0.46), (4, 6, 9), 0.06)
    box("Floor", (0, 0, -1), (620, 620, 2), floor, 0.8)
    light((120, 170, 330), (0, 40, 35), 1150000, 190)
    light((-190, 120, 220), (0, 40, 35), 550000, 135)
