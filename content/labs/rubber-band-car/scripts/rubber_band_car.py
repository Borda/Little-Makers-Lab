"""Construct the working geometry of the rubber band car in Blender.

Purpose: Check the assembled proportions and create a realistic view of the finished car.
Scope: Use the validated centimetre dimensions prepared for the vector step illustrations. The band and tape are
    static approximations. The scene does not simulate travel.
Usage: Use make model rubber-band-car to save the scene or make render rubber-band-car to also render the cover.
    The Blender-only --views option includes assembly studies.
Outputs: Supply the assembled car to the shared studio and optionally draw eight step views.
Failure: Let missing geometry, Blender API and rendering errors abort the build.
Used by: The shared model runner in tools/build.py and the illustrated edition.
"""

import math
from itertools import pairwise
from math import pi
from pathlib import Path

import bpy as b
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, frame, light, material

scene = b.context.scene
d = dimensions()
length, width, board = d["length"], d["width"], d["board"]
notch_width, notch_depth = d["notch_width"], d["notch_depth"]
straw_inner, straw_outer = d["straw_inner"], d["straw_outer"]
axle_diameter, axle_length = d["axle_diameter"], d["axle_length"]
anchor_x, anchor_diameter = d["anchor_x"], d["anchor_diameter"]
wheel_diameter, pin_length, inset = d["wheel_diameter"], d["pin_length"], d["inset"]
kraft = material("Kraft", (0.61, 0.33, 0.13), (27, 27, 27), 0.019, 0.79)
skin = material("Liner", (0.72, 0.44, 0.205), (45, 45, 45), 0.019, 0.8)
wood = material("Bamboo", (0.94, 0.65, 0.31), (14, 14, 14), 0.019)
teal = material("Paper straw", (0.018, 0.40, 0.42), (1, 1, 1), 0, 0.43)
tape = material("Blue tape", (0.025, 0.19, 0.32), (1, 1, 1), 0, 0.39)
band = material("Rubber", (0.98, 0.075, 0.015), (1, 1, 1), 0, 0.54)
floor = material("Matte blue work mat", (0.016, 0.102, 0.23), (15, 15, 15), 0.008, 0.93)


def finish(o, n, m, bev=0):
    o.name = n
    o.data.materials.append(m)
    if bev:
        mod = o.modifiers.new("Edges", "BEVEL")
        mod.width = bev
        mod.segments = 3
    return o


def cyl(n, p, r, depth, m, axis="y", bev=0.008):
    b.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=r, depth=depth, location=p, rotation=(pi / 2, 0, 0) if axis == "y" else (0, 0, 0)
    )
    return finish(b.context.object, n, m, bev)


def minus(o, cut):
    mod = o.modifiers.new("Cut", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.object = cut
    b.context.view_layer.objects.active = o
    b.ops.object.modifier_apply(modifier=mod.name)
    b.data.objects.remove(cut, do_unlink=True)


def path(n, pts, r, m):
    c = b.data.curves.new(n, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r
    c.bevel_resolution = 3
    c.use_fill_caps = True
    poly = c.splines.new("POLY")
    poly.points.add(len(pts) - 1)
    for v, p in zip(poly.points, pts):
        v.co = (*p, 1)
    o = b.data.objects.new(n, c)
    b.context.collection.objects.link(o)
    return finish(o, n, m)


wheel_radius = wheel_diameter / 2
straw_radius = straw_outer / 2
axle_radius = axle_diameter / 2
disc_seam = 0.003  # Keep the two layers visible in the render.


def boardpiece():
    o = box("Chassis", (length / 2, 0, straw_radius + board / 2), (length, width, board), kraft, 0)
    minus(o, box("notch", (notch_depth / 2 - 0.1, 0, straw_radius), (notch_depth + 0.2, notch_width, 3), kraft, 0))
    minus(o, cyl("hole", (anchor_x, 0, straw_radius), anchor_diameter / 2, 2, kraft, "z", 0))
    mod = o.modifiers.new("Cut edges", "BEVEL")
    mod.width = 0.018
    mod.segments = 2


def sleeve(x, y, tube_length):
    o = cyl("Tube", (x, y, 0), straw_radius, tube_length, teal, bev=0)
    minus(o, cyl("hollow", (x, y, 0), straw_inner / 2, tube_length + 0.2, kraft, bev=0))
    for j in [-1, 1] if y == 0 else [0]:
        yy = y + j * 2.35
        pts = (
            [(x - 0.99, yy, straw_radius - 0.012), (x - 0.64, yy, straw_radius - 0.012)]
            + [(x + 0.32 * math.sin(a * 0.1), yy, -0.32 * math.cos(a * 0.1)) for a in range(-16, 17)]
            + [(x + 0.64, yy, straw_radius - 0.012), (x + 0.99, yy, straw_radius - 0.012)]
        )
        mesh = b.data.meshes.new("Ribbon")
        mesh.from_pydata(
            [(u, v + q, w) for u, v, w in pts for q in (-0.49, 0.49)],
            [],
            [(i, i + 1, i + 3, i + 2) for i in range(0, len(pts) * 2 - 2, 2)],
        )
        ob = b.data.objects.new("Tape", mesh)
        b.context.collection.objects.link(ob)
        finish(ob, "Tape", tape)
        ob.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.012


def wheel(x, side, explode):
    for j in range(2):
        y = side * (axle_length / 2 - (1.5 - j) * board + explode * (1.1 + j * 0.72))
        o = cyl("Wheel disc", (x, y, 0), wheel_radius, board - disc_seam, kraft, bev=0)
        minus(o, cyl("bore", (x, y, 0), axle_radius, 2 * board, kraft, bev=0))
        mod = o.modifiers.new("Card edges", "BEVEL")
        mod.width = 0.012
        mod.segments = 2
        for s in [-1, 1]:
            b.ops.mesh.primitive_torus_add(
                major_radius=wheel_radius - 0.018,
                minor_radius=0.017,
                major_segments=96,
                minor_segments=6,
                location=(x, y + s * (board / 2 - 0.022), 0),
                rotation=(pi / 2, 0, 0),
            )
            finish(b.context.object, "Liner", skin)


def drive():
    z = straw_radius + board + axle_radius
    cyl("Stop pin", (anchor_x, 0, z), axle_radius, pin_length, wood)
    for sign in (-1, 1):
        pts = [
            (-1, 0.012),
            (-0.49, 0.012),
            (-0.16, 0.22),
            (-0.1, 0.29),
            (0, 0.319),
            (0.1, 0.29),
            (0.16, 0.22),
            (0.49, 0.012),
            (1, 0.012),
        ]
        mesh = b.data.meshes.new("Pin tape")
        mesh.from_pydata(
            [(anchor_x + u, sign * 0.91 + q, straw_radius + board + w) for u, w in pts for q in (-0.28, 0.28)],
            [],
            [(i, i + 1, i + 3, i + 2) for i in range(0, len(pts) * 2 - 2, 2)],
        )
        ob = b.data.objects.new("Retainer", mesh)
        b.context.collection.objects.link(ob)
        finish(ob, "Retainer", tape)
        ob.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.012
    pts = []
    for s in [-1, 1]:
        p = [
            (inset, s * 0.11, -0.205),
            (anchor_x - 0.34, s * 0.095, -0.08),
            (anchor_x - 0.16, s * 0.085, 0.15),
            (anchor_x - 0.16, s * 0.085, z),
        ]
        pts += p if s < 0 else p[::-1]
    pts.insert(4, (anchor_x - 0.13, 0, z + 0.19))
    # round loop above pin, in the vertical x-z plane
    pts = (
        pts[:3]
        + [(anchor_x - 0.19 * math.cos(a * pi / 24), 0, z + 0.19 * math.sin(a * pi / 24)) for a in range(25)]
        + [(anchor_x + 0.18, 0.08, 0.23), (anchor_x - 0.21, 0.11, -0.18), (inset, 0.11, -0.205)]
    )
    path("Elastic loop", pts + [(inset - 0.08, 0, -0.205), pts[0]], 0.044, band)
    o = cyl("Drive tape", (inset, 0, 0), 0.26, 0.78, tape, bev=0)
    minus(o, cyl("bore", (inset, 0, 0), axle_radius, 0.95, tape, bev=0))


def _check_fit() -> None:
    """Measure the finished meshes after cutting the bores and rounding the edges."""
    graph = b.context.evaluated_depsgraph_get()

    def check(label, actual, expected):
        """Allow for single-precision coordinates in centimetres."""
        if not math.isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    def vertices(obj):
        """Measure each part in the common coordinates of the assembled car."""
        return [obj.matrix_world @ v.co for v in obj.data.vertices]

    body = scene.objects["Chassis"].evaluated_get(graph)
    xs, ys, zs = zip(*vertices(body))
    check("Chassis length", max(xs) - min(xs), length)
    check("Chassis width", max(ys) - min(ys), width)
    check("Chassis thickness", max(zs) - min(zs), board)
    check("Sleeve contact", min(zs), straw_radius)

    # Probe the voids halfway through the board, clear of the bevels.
    def cut_edge(x, direction):
        """Locate the first wall of a cut from its centre in the board plane."""
        start = body.matrix_world.inverted() @ Vector((x, 0, straw_radius + board / 2))
        hit, point, _, _ = body.ray_cast(start, direction)
        if not hit:
            raise ValueError(f"Missing cut edge at {x:g} cm in direction {direction}")
        return (point - start).length

    check("Notch depth", cut_edge(inset, (1, 0, 0)) + inset, notch_depth)
    for sign in (-1, 1):
        check("Notch half-width", cut_edge(inset, (0, sign, 0)), notch_width / 2)
        for direction in ((sign, 0, 0), (0, sign, 0)):
            check("Anchor radius", cut_edge(anchor_x, direction), anchor_diameter / 2)

    def cylinders(name, positions, radius, bore=None, z=0):
        """Compare each cylinder's ends and radii to its intended axis, from rear to front."""
        parts = [obj.evaluated_get(graph) for obj in scene.objects if obj.name.partition(".")[0] == name]
        if len(parts) != len(positions):
            raise ValueError(f"Found {len(parts)} {name} parts, expected {len(positions)}")
        for part, (x, start, end) in zip(sorted(parts, key=lambda o: (o.location.x, o.location.y)), positions):
            points = vertices(part)
            radii = [math.hypot(p.x - x, p.z - z) for p in points]
            check(f"{part.name} radius", max(radii), radius)
            if bore is not None:
                check(f"{part.name} bore", min(radii), bore)
            check(f"{part.name} start", min(p.y for p in points), start)
            check(f"{part.name} end", max(p.y for p in points), end)

    rear, front = min(xs) + inset, max(xs) - inset
    half = axle_length / 2
    cylinders("Axle", [(x, -half, half) for x in (rear, front)], axle_radius)
    sleeves = [(rear, min(ys), -notch_width / 2), (rear, notch_width / 2, max(ys)), (front, min(ys), max(ys))]
    cylinders("Tube", sleeves, straw_radius, straw_inner / 2)
    cylinders("Stop pin", [(anchor_x, -pin_length / 2, pin_length / 2)], axle_radius, z=max(zs) + axle_radius)
    discs = []
    for x in (rear, front):
        for edge in (-half, half - 2 * board):
            for start in (edge, edge + board):
                discs.append((x, start + disc_seam / 2, start + board - disc_seam / 2))
    cylinders("Wheel disc", discs, wheel_radius, axle_radius)
    print(f"Car fit verified: {front - rear:g} cm wheelbase, {len(discs)} wheel discs, {len(sleeves)} sleeves")


def _paper_body():
    """Fold the actual print artwork onto the two sides and seven upper panels."""
    profile = d["body_profile"]
    half = d["body_width"] / 2
    foot = d["body_foot"]
    start = (length - profile[-1][0]) / 2
    deck = straw_radius + board
    if start <= 0 or half + foot >= width / 2 or half + foot >= axle_length / 2 - 2 * board:
        raise ValueError("The feet must clear the wheels and fit on the deck.")
    if half <= max(pin_length, notch_width) / 2 or min(z for _, z in profile[1:-1]) <= 0.32:
        raise ValueError("Leave the drive and taped stop pin clear inside the shell.")
    # Assign the UVs in millimetres on the same sheet the child cuts out.
    points = []
    faces = []
    uv = []
    for sign, origin in [(-1, 6), (1, 165)]:
        offset = len(points)
        points.extend((start + x, sign * half, deck + z) for x, z in profile)
        faces.append(list(range(offset, len(points))))
        uv.extend((origin - sign * 10 * z, 4 + 10 * x) for x, z in profile)
    y = 8
    for i, (a, c) in enumerate(pairwise(profile)):
        end = y + 10 * math.dist(a, c)
        faces.append([i, i + 1, i + 1 + len(profile), i + len(profile)])
        uv.extend([(57, y), (57, end), (117, end), (117, y)])
        y = end
    for sign in (-1, 1):
        for x in (3.4, 9.7):
            box("Paper foot", (start + x + 1.05, sign * (half + foot / 2), deck + 0.01), (2.1, foot, 0.02), skin, 0)
    mesh = b.data.meshes.new("Folded card")
    mesh.from_pydata(points, [], faces)
    layer = mesh.uv_layers.new()
    for loop, (u, v) in zip(layer.data, uv, strict=True):
        loop.uv = (u / 170, 1 - v / 215)
    shell = b.data.objects.new("Removable racing body", mesh)
    b.context.collection.objects.link(shell)
    paper = material("Printed card", (1, 1, 1), (35, 35, 35), 0.008)
    tree = paper.node_tree
    image = tree.nodes.new("ShaderNodeTexImage")
    image.image = b.data.images.load(str(Path("out/body.png").resolve()))
    image.image.pack()
    tree.links.new(image.outputs["Color"], tree.nodes.get("Principled BSDF").inputs["Base Color"])
    finish(shell, "Removable racing body", paper)
    print(f"Paper body: {y - 8:g} mm wrap, {width / 2 - half - foot:g} cm outer margin per side")


def assemble(stage=5, inv=1):
    """Build the complete car or one intermediate assembly for a study."""
    for o in list(b.context.scene.objects):
        b.data.objects.remove(o, do_unlink=True)
    boardpiece()
    if stage >= 1:
        sleeve(length - inset, 0, width)
        for s in [-1, 1]:
            sleeve(inset, s * (width + notch_width) / 4, (width - notch_width) / 2)
    if stage >= 2:
        for x in [inset, length - inset]:
            cyl("Axle", (x, 0, 0), axle_radius, axle_length, wood)
    if stage >= 3:
        for x in [inset, length - inset]:
            for s in [-1, 1]:
                wheel(x, s, stage == 3)
    if stage >= 5:
        drive()
        _check_fit()
        if inv > 0:
            _paper_body()
    ground = -wheel_radius if inv > 0 else 2.6 if stage >= 3 else 1.25
    if stage == 5 and inv > 0:
        floorboards(ground, cool=True)
    else:
        box("Surface", (8, 0, ground - inv * 0.15), (150, 150, 0.3), floor, 0)
    light((0, -7, inv * 18), (8, 0, 0), 4400, 10)
    light((17, 12, inv * 12), (8, 0, 0), 2500, 9)


def view(name, stage, cam, focus, scale, w=920, h=540):
    """Render a construction study from the requested side of the chassis."""
    assemble(stage, -1 if cam[2] < 0 else 1)
    frame(scene, cam, focus, scale=scale, size=(w, h))
    if cam[0] == 8 and cam[2] < 0:
        scene.camera.rotation_euler.rotate_axis("Z", pi)
    scene.render.filepath = "//" + name + ".png"
    b.ops.render.render(write_still=True)


def assembly_views() -> None:
    """Render eight additional construction studies after saving the finished scene."""
    view("base", 0, (8, 0, 28), (8, 0, 0), 19)
    view("straw", 1, (8, 0, -28), (8, 0, 0), 19)
    view("axle", 2, (8, 0, -28), (8, 0, 0), 20)
    view("parts", 3, (15, -18, -32), (8, 0, 0), 28, 1050, 840)
    view("roll", 4, (8, 0, -28), (8, 0, 0), 21)
    view("drive", 5, (8, 0, -28), (8, 0, 0), 21)
    view("pin", 5, (17, -16, 19), (12, 0, 0.62), 7)
    view("rear", 5, (-5, 9, -18), (2, 0, 0), 7)
