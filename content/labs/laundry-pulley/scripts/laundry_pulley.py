"""Model an open clothesline on a table and check the room for each pull.

Purpose: Show how to route one string around a stationary cup and where to clip the sock.
Scope: Build the cup, line, peg and flat sock in centimetres from the studio's out/geometry.json.
    The peg jaws stand in for the grip on the cloth and string. The three positions assume a taut line
    sliding freely. They do not predict friction, peg pressure or the motion of the fabric.
Usage: Run make model laundry-pulley or make render laundry-pulley at the project root.
Outputs: Leave the starting arrangement, tabletop and lights in the shared Blender scene.
Failure: Raise ValueError before export on a bad line length, misplaced grip or insufficient travel.
Used by: tools/studio.py during model preparation and illustration of the laundry pulley card.
"""

from math import cos, dist, hypot, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _cup(d):
    """Turn a thin plastic wall around the base and leave the top open."""
    radius, height = d["cup_base"] / 2, d["cup_height"]
    profile = [(radius, 0), (radius, height), (radius - 0.18, height), (radius - 0.18, 0.2)]
    n = 96
    vertices = [(r * cos(2 * pi * i / n), r * sin(2 * pi * i / n), z) for r, z in profile for i in range(n)]
    faces = [list(reversed(range(n))), list(range(3 * n, 4 * n))]
    for j in range(0, 3 * n, n):
        for i in range(n):
            a, b = j + i, j + (i + 1) % n
            faces.append([a, b, b + n, a + n])
    mesh = bpy.data.meshes.new("Tumbler")
    mesh.from_pydata(vertices, [], faces)
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(material("Teal plastic", (0.01, 0.45, 0.54), (12, 12, 12), 0.005, 0.35))
    bevel = cup.modifiers.new("Soft rim", "BEVEL")
    bevel.width = 0.07
    bevel.segments = 4
    return cup


def _laundry(d, x, jaw):
    """Pin the near edge of a striped ankle sock with the handles facing into the U."""
    width, length, foot = d["cuff_width"], d["sock_length"], d["foot_length"]
    h = width / 2
    toe = h - foot
    outline = [
        (0, -h),
        (length - width - 1, -h),
        (length - width, -h - 1),
        (length - width, toe + 2),
        (length - width + 0.6, toe + 0.5),
        (length - width + 2, toe),
        (length - 2, toe),
        (length - 0.6, toe + 0.5),
        (length, toe + 2),
        (length, h - 2),
        (length - 0.5, h - 0.5),
        (length - 2, h),
        (0, h),
    ]
    # Turn the knit in soft curves everywhere except at the straight cuff.
    curved = [outline[0]]
    for before, corner, after in zip(outline, outline[1:-1], outline[2:]):
        start, end = ([(p + q) / 2 for p, q in zip(corner, other)] for other in (before, after))
        for i in range(9):
            t = i / 8
            curved.append(
                tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t**2 * r for p, q, r in zip(start, corner, end))
            )
    outline = [*curved, outline[-1]]
    mesh = bpy.data.meshes.new("Flattened sock")
    # The cuff rides up onto the lower jaw. The rest of the knit rests on the table.
    mesh.from_pydata([(u, v, jaw if u == 0 else 0) for u, v in outline], [], [list(range(len(outline)))])
    sock = bpy.data.objects.new("Sock", mesh)
    bpy.context.collection.objects.link(sock)
    sock.location.x = x + d["diameter"] / 2
    sock.data.materials.append(material("Coral knit", (0.95, 0.05, 0.085), (32, 18, 24), 0.09))
    thickness = sock.modifiers.new("Knit", "SOLIDIFY")
    thickness.thickness = d["diameter"]
    thickness.offset = 1
    bevel = sock.modifiers.new("Seams", "BEVEL")
    bevel.width = 0.12
    bevel.segments = 5
    cream = material("Cream knit", (1, 0.86, 0.65), (30, 18, 12), 0.07)
    for u in (1, 1.9):
        stripe = box(
            "Stripe",
            (sock.location.x + u, 0, jaw * (1 - u / (length - width)) + d["diameter"]),
            (0.43, width - 0.08, 0.13),
            cream,
            0.06,
        )
        stripe.rotation_euler.y = jaw / (length - width)
    wood = material("Beech wood", (0.83, 0.44, 0.13), (1, 16, 16), 0.025)
    peg = d["peg_length"]
    for z in (jaw / 2, 1.5 * jaw + d["diameter"]):
        handle = box("Peg jaw", (x + 0.6 - peg / 2, 0, z), (peg, d["peg_width"], jaw), wood, 0.065)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.33,
        depth=d["peg_width"] + 0.08,
        location=(x - 1.8, 0, jaw + d["diameter"] / 2),
        rotation=(pi / 2, 0, 0),
    )
    bpy.context.object.data.materials.append(material("Steel spring", (0.14, 0.17, 0.2), (10, 10, 10), 0.01))
    return sock, handle


def _bounds(graph, obj, axis):
    """Measure one finished mesh extent in world coordinates."""
    obj = obj.evaluated_get(graph)
    # Curve bounds include the control point radii. Use the actual bevel surface.
    mesh = obj.to_mesh()
    values = [(obj.matrix_world @ v.co)[axis] for v in mesh.vertices]
    obj.to_mesh_clear()
    return min(values), max(values)


def assemble() -> None:
    """Check all three cord positions and leave only the no-pull view in the studio."""
    d = dimensions()
    cup = _cup(d)
    r = d["diameter"] / 2
    turn = d["cup_base"] / 2 + r
    jaw = 0.32
    # Account for the two short slopes up to the jaw, preserving equal end positions at rest.
    leg = (d["string"] - pi * turn) / 2 - (hypot(2, jaw) - 2)
    start = leg / 2
    sock, handle = _laundry(d, turn, jaw)
    moving_parts = [part for part in bpy.context.scene.objects if part != cup]
    cord = material("Indigo string", (0.036, 0.043, 0.43), (16, 12, 16), 0.045)
    arc = [(turn * cos(pi * i / 96), turn * sin(pi * i / 96), r) for i in reversed(range(97))]
    for pull in (-d["pull"], d["pull"], 0):
        y = pull - start
        path = [
            (-turn, -leg - pull, r),
            *arc,
            (turn, y + 2.6, r),
            (turn, y + 0.6, r + jaw),
            (turn, y - 0.6, r + jaw),
            (turn, y - 2.6, r),
            (turn, -leg + pull, r),
        ]
        curve = bpy.data.curves.new("Open line", "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = r
        curve.use_fill_caps = True
        spline = curve.splines.new("POLY")
        spline.points.add(len(path) - 1)
        for point, position in zip(spline.points, path):
            point.co = (*position, 1)
        line = bpy.data.objects.new("String", curve)
        bpy.context.collection.objects.link(line)
        line.data.materials.append(cord)
        # Translate the whole grip together for each static fit check.
        for part in moving_parts:
            part.location.y = y
        graph = bpy.context.evaluated_depsgraph_get()

        length = sum(dist(a.co, b.co) for a, b in zip(spline.points, list(spline.points)[1:]))
        if not isclose(length, d["string"], abs_tol=0.001):
            raise ValueError(f"Incorrect line length {length:g} cm")
        left, right = _bounds(graph, line, 0)
        inner, tip = _bounds(graph, handle, 0)
        clearance = _bounds(graph, cup, 1)[0] - max(_bounds(graph, sock, 1)[1], _bounds(graph, handle, 1)[1])
        if not isclose(right - left, d["cup_base"] + 4 * r, abs_tol=0.005):
            raise ValueError(f"String does not hug the cup: outer width {right - left:g} cm")
        if inner <= left + 2 * r or tip <= _bounds(graph, sock, 0)[0] or not inner < right - r < tip:
            raise ValueError("Peg must catch the right strand and sock and clear the left strand")
        if clearance <= 0 or y + 2.6 >= 0 or -leg - pull >= 0:
            raise ValueError("The grip or a free end reaches the cup")
        print(
            f"Left pull {pull:+g} cm, cord {length:.3f} cm, laundry clearance {clearance:.2f} cm, "
            f"peg to left line {inner - left - 2 * r:.2f} cm"
        )
        if pull:
            bpy.data.objects.remove(line, do_unlink=True)
    table = material("Pale tabletop", (0.72, 0.76, 0.86), (10, 10, 10), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.2)
    light((-20, -14, 35), (4, -7, 0), 12000, 18)
    light((24, -23, 24), (4, -7, 0), 4800, 24)
