"""Fit a folding card hand around a paper ball.

Purpose: Check the fingertip and guide positions before illustrating the two grips.
Scope: Dimensions in centimetres describe one sheet folded at ideal hinge lines. The two
    ball poses share the same four finger angles. The optional handle and tabletop pull
    get clearance checks. Sampling poses cannot predict live folds, grip or recovery.
Usage: Run make model mechanical-hand from the project root.
Outputs: Populate the Blender scene with the open hand and a separate crumpled paper ball.
Failure: Reject misplaced guides, obstructed string routes or collisions with the nominal
    ball or tabletop. Missing measurements propagate to the studio caller.
Used by: The shared Blender studio when building the illustrated mechanical hand lab.
"""

from itertools import pairwise
from math import cos, pi, radians, sin
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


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


def _guide(d, origin, axis, normal, finish):
    """Build both walls of a hollow straw and return the two centres of its openings."""
    centre = origin + normal * (d["diameter"] / 2)
    ends = [centre + axis * (side * d["guide"] / 2) for side in (-1, 1)]
    points = []
    sides = 32
    across = Vector((0, 1, 0))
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
    mesh = bpy.data.meshes.new("Straw")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    straw = bpy.data.objects.new("Guide", mesh)
    bpy.context.collection.objects.link(straw)
    mesh.materials.append(finish)
    return straw, ends


def _digit(d, sign, y, angles, finishes, display):
    """Place two panels, three guides, a pull string and a return strip at one station."""
    card, straw, tape, string, rubber = finishes
    segment = d["segment"]
    width = d["finger"] if sign > 0 else d["thumb"]
    root = Vector((sign * d["palm"] / 2, y, 0))
    axis = Vector((sign, 0, 0))
    normal = Vector((0, 0, 1))
    hole = root - axis * d["exit"]
    route = [hole, hole + normal * (d["diameter"] / 2)]
    back = [root - axis * (segment / 2)]
    panels = []
    guides = []
    start = root - axis * segment
    for i, angle in enumerate([0, *angles]):
        a = radians(angle)
        axis = Vector((sign * cos(a), 0, sin(a)))
        normal = Vector((-sign * sin(a), 0, cos(a)))
        middle = start + axis * (segment / 2)
        if i:
            panel = box("Card segment", middle - normal * (d["card"] / 2), (segment, width, d["card"]), card, 0.015)
            panel.rotation_euler.y = -sign * a
            panels.append(panel)
        guide, ends = _guide(d, middle, axis, normal, straw)
        guides.append(guide)
        route.extend(ends)
        if display:
            # Follow the upper half of the straw with a yellow tape saddle.
            radius = d["diameter"] / 2 + 0.006
            profile = [
                (-0.7, 0.01),
                *[(radius * sin(j * pi / 16), radius * (1 + cos(j * pi / 16))) for j in range(-8, 9)],
                (0.7, 0.01),
            ]
            mesh = bpy.data.meshes.new("Guide tape")
            points = [middle + Vector((x, y, z)) for y, z in profile for x in (-0.24, 0.24)]
            mesh.from_pydata(points, [], [(j, j + 1, j + 3, j + 2) for j in range(0, len(points) - 2, 2)])
            mesh.update()
            strap = bpy.data.objects.new("Guide tape", mesh)
            bpy.context.collection.objects.link(strap)
            mesh.materials.append(tape)
        start += axis * segment
        back.append(start if i < 2 else middle)
    if display:
        knot = start - axis * 0.4 + normal * 0.06
        route.append(knot)
        box("Anchor tape", knot + normal * 0.05, (0.55, width * 0.9, 0.04), tape, 0.018)
        _line("Return", [p - normal * (d["card"] + 0.045) for p in back], 0.045, rubber)
        for anchor in (back[0], back[-1]):
            box("Return tape", anchor - normal * (d["card"] + 0.09), (0.6, width * 0.9, 0.02), tape, 0.01)
        # Leave enough for a stopper knot and fan the five loose tails away from the back.
        remaining = d["length"] - 0.9 - sum((q - p).length for p, q in pairwise(route))
        tip = hole - Vector((0, 0, 0.2))
        tail = [tip]
        turn = 1 if y > 0 else -1
        spread = 1 if sign < 0 else (0.32 if abs(y) < d["pitch"] else 0.45)
        for offset in (0.1, 0.35, 0.7, 0.9, 1, 1.05, 1, 0.92, 0.8, 0.62, 0.42, 0.2, -0.05):
            tip = tip + Vector((sign * offset, turn * spread, 0)).normalized() * ((remaining - 0.2) / 13)
            tail.append(tip)
        _line("Drawstring", [*reversed(tail), *route], d["cord"] / 2, string)
    return panels, guides


def _measure(d, pose, parts):
    """Measure evaluated meshes against the opposite digits, the test ball and the table."""
    graph = bpy.context.evaluated_depsgraph_get()
    centre = Vector((0, 0, d["ball_height"]))
    clearance = float("inf")
    high = 0
    extents = []
    for panels, guides in parts:
        bounds = []
        for obj in [*panels, *guides]:
            evaluated = obj.evaluated_get(graph)
            matrix = evaluated.matrix_world
            world = [matrix @ v.co for v in evaluated.data.vertices]
            high = max(high, max(p.z for p in world))
            if obj in panels:
                bounds.extend(world)
            # Closest face, not just vertices: the broad thumb spans the centre line.
            ok, point, _, _ = evaluated.closest_point_on_mesh(matrix.inverted() @ centre)
            if not ok:
                raise ValueError("Missing surface")
            clearance = min(clearance, (matrix @ point - centre).length - d["ball"] / 2)
        extents.append([(min(col), max(col)) for col in zip(*bounds)])
    spacing = min(right[1][0] - left[1][1] for left, right in pairwise(extents[1:]))
    gap = min(finger[0][0] for finger in extents[1:]) - extents[0][0][1]
    floor = d["ball_height"] + d["ball"] / 2 - high
    if min(spacing, clearance, gap, floor) <= 0:
        raise ValueError(f"{pose}: collision {spacing=}, {clearance=}, {gap=}, {floor=}")
    print(
        f"{pose}: finger spacing {spacing:.3f}, opposing card gap {gap:.3f}, ball margin {clearance:.3f}, table margin {floor:.3f} cm"
    )


def _check_alternatives(d, stations, finishes):
    """Check the stick footprint and the rightmost finger's sample clearance at the table corner."""
    wrist = d["width"] / 2
    start = wrist - d["grip_overlap"]
    handle = box(
        "Optional craft-stick handle",
        (0, start + d["grip_length"] / 2, d["grip_thickness"] / 2),
        (d["grip_width"], d["grip_length"], d["grip_thickness"]),
        finishes[0],
        0,
    )
    tape_margin = d["palm"] / 2 - d["exit"] - (d["grip_tape"] + d["hole"]) / 2
    ball_margin = Vector((0, start, d["ball_height"] - d["grip_thickness"])).length - d["ball"] / 2
    if not 0 < d["grip_overlap"] < d["grip_length"] or d["grip_tape"] <= d["grip_width"]:
        raise ValueError("The grip must overlap the wrist and leave tape on both sides.")
    if min(tape_margin, ball_margin) <= 0 or start <= 0:
        raise ValueError("Keep the wrist handle clear of the pull holes and the ball.")
    bpy.data.objects.remove(handle, do_unlink=True)

    edge_x, edge_y = d["pull_corner"]
    corner_margin = float("inf")
    for sign, y in stations:
        angles = d["pull_bend"] if (sign, y) == stations[1] else (0, 0)
        panels, guides = _digit(d, sign, y, angles, finishes, False)
        for obj in [*panels, *guides]:
            bpy.context.view_layer.update()
            vertices = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
            margin = max(min(v.x for v in vertices) - edge_x, min(v.y for v in vertices) - edge_y)
            corner_margin = min(corner_margin, margin)
            bpy.data.objects.remove(obj, do_unlink=True)
    if corner_margin <= 0:
        raise ValueError("Keep each guide and folding digit outside the table corner.")
    print(
        f"Options: wrist tape to exit {tape_margin:.3f}, stick to ball {ball_margin:.3f}, table edge {corner_margin:.3f} cm"
    )


def assemble() -> None:
    """Check all three poses and leave the open hand on a blue work surface."""
    d = dimensions()
    if not 0 < d["cord"] < min(d["hole"], d["bore"]) <= d["bore"] < d["diameter"]:
        raise ValueError("String must pass through both straw and palm")
    if (d["segment"] - d["guide"]) / 2 <= d["diameter"] or d["exit"] - d["hole"] / 2 <= (d["segment"] + d["guide"]) / 2:
        raise ValueError("Keep the hinges and holes clear of the straw ends")
    if d["elastic"] != 2 * d["segment"] or d["length"] < 2 * d["segment"] + d["exit"] + 7:
        raise ValueError("Check relaxed elastic length and free string allowance")
    finishes = [
        material("Cereal carton", (0.79, 0.46, 0.20), (12, 22, 10), 0.018),
        material("Turquoise paper straw", (0.014, 0.52, 0.49), (20, 15, 20), 0.01),
        material("Yellow tape", (1, 0.63, 0.015), (10, 10, 10), 0.004),
        material("Crimson cotton", (0.60, 0.012, 0.035), (25, 25, 25), 0.01),
        material("Soft elastic", (0.38, 0.08, 0.5), (10, 10, 10), 0.004),
    ]
    palm = box("Palm", (0, 0, -d["card"] / 2), (d["palm"], d["width"], d["card"]), finishes[0], 0)
    stations = [(-1, 0), *((1, (i - 1.5) * d["pitch"]) for i in range(4))]
    _check_alternatives(d, stations, finishes)
    for sign, y in stations:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=32, radius=d["hole"] / 2, depth=1, location=(sign * (d["palm"] / 2 - d["exit"]), y, 0)
        )
        punch = bpy.context.object
        hole = palm.modifiers.new("String exit", "BOOLEAN")
        hole.object = punch
        hole.operation = "DIFFERENCE"
        bpy.context.view_layer.objects.active = palm
        bpy.ops.object.modifier_apply(modifier=hole.name)
        bpy.data.objects.remove(punch, do_unlink=True)
    for pose in ("A", "B", "open"):
        parts = []
        for sign, y in stations:
            angles = d["bend"] if pose == "B" or (pose == "A" and sign > 0) else (0, 0)
            parts.append(_digit(d, sign, y, angles, finishes, pose == "open"))
        _measure(d, pose, parts)
        if pose != "open":
            for panels, guides in parts:
                for obj in [*panels, *guides]:
                    bpy.data.objects.remove(obj, do_unlink=True)
    paper = material("Scrap paper", (0.97, 0.95, 0.88), (18, 18, 18), 0.024)
    radius = d["ball"] / 2
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=radius, location=(-5.8, 5.1, radius))
    ball = bpy.context.object
    ball.name = "Crumpled paper"
    rng = Random(31)
    for vertex in ball.data.vertices:
        vertex.co *= rng.uniform(0.83, 1)
    ball.location.z = -0.25 - min(v.co.z for v in ball.data.vertices)
    ball.data.materials.append(paper)
    blue = material("Blue tabletop", (0.06, 0.22, 0.39), (8, 8, 8), 0.015)
    box("Table", (0, 0, -1.25), (120, 120, 2), blue, 0.1)
    light((-12, -12, 28), (0, 0, 0), 9600, 16)
    light((10, 12, 16), (0, 0, 0), 3800, 20)
