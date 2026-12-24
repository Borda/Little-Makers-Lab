"""Build and measure a marked string loop at a sheet of paper.

Purpose: Show how redistributing twelve equal lengths of cord changes the angle at the first corner.
Scope: Read centimetres from out/geometry.json and build a round cord with mitred bends on an A4 sheet.
    The simplified knot is indicated by a thicker junction. Its binding strength and the elasticity of
    the string are outside the static geometry model.
Usage: Run make model string-triangle or make render string-triangle from the repository root.
Outputs: Report mesh side lengths and the distance of the tip from the paper edge for all trials. Save the
    first trial, taped along the edge, so the opening does not show which loop fits.
Failure: Raise ValueError before export on invalid triangle lengths or unexpected measured alignment.
Used by: The shared Blender studio for model checks and illustrated publication builds.
"""

from math import cos, degrees, isclose, sin, sqrt, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _loop(corners, counts, radius, cotton, ink):
    """Sweep a round cord with mitred bends and dark marks at the section boundaries."""
    rings = []
    corner_indices = []
    for side, count in enumerate(counts):
        start = corners[side]
        previous = (start - corners[side - 1]).normalized()
        end = corners[(side + 1) % 3]
        forward = (end - start).normalized()
        incoming = Vector((previous.y, -previous.x, 0))
        outgoing = Vector((forward.y, -forward.x, 0))
        mitre = (incoming + outgoing) / (1 + incoming.dot(outgoing))
        corner_indices.append(len(rings))
        rings.append((start, mitre, 1.65 if side == 1 else 1, True))
        for index in range(count):
            # Two narrow boundaries frame each ink mark, including the marks at a bend.
            rings.append((start.lerp(end, (index + 0.06) / count), outgoing, 1, False))
            rings.append((start.lerp(end, (index + 0.94) / count), outgoing, 1, True))
    vertices = []
    faces = []
    samples = 16
    for ring, (centre, outward, bulge, _) in enumerate(rings):
        for index in range(samples):
            angle = index * tau / samples
            point = centre + outward * (radius * bulge * cos(angle))
            point.z += radius * sin(angle)
            vertices.append(point)
            this = ring * samples + index
            next_ring = (ring + 1) % len(rings) * samples
            neighbour = (index + 1) % samples
            faces.append((this, ring * samples + neighbour, next_ring + neighbour, next_ring + index))
    mesh = bpy.data.meshes.new("Marked cotton loop")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cord = bpy.data.objects.new("Marked cotton loop", mesh)
    bpy.context.collection.objects.link(cord)
    mesh.materials.append(cotton)
    mesh.materials.append(ink)
    for face in mesh.polygons:
        face.use_smooth = True
        face.material_index = int(rings[face.index // samples][3])

    # Recover the path centre and table height from opposite vertices on each bend.
    bases = [mesh.vertices[index * samples + 3 * samples // 4].co for index in corner_indices]
    tops = [mesh.vertices[index * samples + samples // 4].co for index in corner_indices]
    centres = [(base + top) / 2 for base, top in zip(bases, tops, strict=True)]
    return cord, centres, bases


def _tail(name, start, points, radius, table_z, cotton):
    """Lay one free cord end on the table beside the paper."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.use_fill_caps = True
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points))
    places = [start, *(Vector((start.x + x, start.y + y, table_z + radius)) for x, y in points)]
    for knot, place in zip(spline.bezier_points, places, strict=True):
        knot.co = place
        knot.handle_left_type = knot.handle_right_type = "AUTO"
    tail = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(tail)
    curve.materials.append(cotton)


def _tape(name, x, edge, d, radius, paper):
    """Press one strip of tape over the cord, half on the paper and half on the table."""
    width, length, thickness = d["tape"]
    top = d["paper_thickness"] + 2 * radius
    profile = [
        (-length / 2, 0),
        (-2.2 * radius, 0),
        (-0.8 * radius, top),
        (0.8 * radius, top),
        (2.2 * radius, d["paper_thickness"]),
        (length / 2, d["paper_thickness"]),
    ]
    vertices = [
        (x + side * width / 2, edge + y, z + lift)
        for lift in (0.002, 0.002 + thickness)
        for side in (-1, 1)
        for y, z in profile
    ]
    n = len(profile)
    faces = []
    for i in range(n - 1):
        faces += [(i, i + 1, n + i + 1, n + i), (2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1)]
        faces += [(i, 2 * n + i, 2 * n + i + 1, i + 1), (n + i, n + i + 1, 3 * n + i + 1, 3 * n + i)]
    faces += [(0, n, 3 * n, 2 * n), (n - 1, 3 * n - 1, 4 * n - 1, 2 * n - 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(strip)
    mesh.materials.append(paper)


def assemble() -> None:
    """Check all three cord loops against one paper corner and keep the first trial."""
    d = dimensions()
    unit, radius = d["unit"], d["diameter"] / 2
    width, height = d["paper"]
    thickness = d["paper_thickness"]
    origin = Vector((-4.6, -3.2, thickness + radius))
    ivory = material("Ivory paper", (0.95, 0.89, 0.73), (55, 55, 55), 0.004)
    sheet = box(
        "Square paper corner",
        (origin.x + width / 2, origin.y + height / 2, thickness / 2),
        (width, height, thickness),
        ivory,
        0,
    )
    paper_corner = sheet.location - sheet.dimensions / 2
    paper_top = sheet.location.z + sheet.dimensions.z / 2
    cotton = material("Amber cotton", (0.95, 0.23, 0.026), (34, 34, 34), 0.018)
    ink = material("Blue marker", (0.012, 0.06, 0.13), (34, 34, 34), 0.018)
    masking = material("Masking tape", (0.93, 0.66, 0.22), (60, 60, 60), 0.004)
    for trial, counts in enumerate(d["trials"]):
        a, b, c = (length * unit for length in counts)
        if sum(counts) != d["sections"] or 2 * max(a, b, c) >= a + b + c:
            raise ValueError(f"{counts} must make a triangle from one loop")
        # A is the test corner, B the knot and C the other marked bend.
        x = (a * a + b * b - c * c) / (2 * a)
        y = sqrt(b * b - x * x)
        corners = [origin, origin + Vector((a, 0, 0)), origin + Vector((x, y, 0))]
        cord, (test, knot, bend), bases = _loop(corners, counts, radius, cotton, ink)
        sides = (knot - test, bend - test, bend - knot)
        if any(
            not isclose(side.length, expected, abs_tol=0.00001) for side, expected in zip(sides, (a, b, c), strict=True)
        ):
            raise ValueError(f"{counts} differs from its measured centreline lengths")
        if any(not isclose(base.z, paper_top, abs_tol=0.00001) for base in bases):
            raise ValueError("The cord must stay level with the paper surface")
        if (test.xy - paper_corner.xy).length > 0.00001 or abs(sides[0].y) > 0.00001:
            raise ValueError("The first side must align with the same paper edge in every trial")
        gap = bend.x - paper_corner.x
        matches = abs(gap) < 0.00001
        if matches != (trial == 1):
            raise ValueError(f"Unexpected paper-corner fit for {counts}: tip {gap:g} cm from the edge")
        print(
            f"Loop verified: {a:g}, {b:g}, {c:g} cm; {degrees(sides[0].angle(sides[1])):.2f} degrees; tip {abs(gap):.2f} cm from the paper edge"
        )
        strip_middle = d["tape_gap"] + d["tape"][0] / 2
        if 2 * strip_middle + d["tape"][0] > a:
            raise ValueError(f"Two strips of tape do not fit on the first side of {counts}")
        if trial:
            bpy.data.objects.remove(cord, do_unlink=True)
            continue
        for name, x in (
            ("Tape at the paper corner", test.x + strip_middle),
            ("Tape at the knot", knot.x - strip_middle),
        ):
            _tape(name, x, test.y, d, radius, masking)
        reach = d["tail"]
        _tail("Upper tail", knot, [(0.35 * reach, -0.5), (0.95 * reach, -0.35)], radius, 0, cotton)
        _tail("Lower tail", knot, [(0.3 * reach, -0.95), (0.9 * reach, -1.25)], radius, 0, cotton)

    table = material("Deep teal tabletop", (0.028, 0.18, 0.24), (0.50, 15, 15), 0.016)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    light((-8, 3, 14), (0, 0, 0), 1400, 8)
    light((8, -8, 10), (0, 0, 0), 560, 7)
