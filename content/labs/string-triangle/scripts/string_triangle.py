"""Build and measure a marked string loop at a sheet of paper.

Purpose: Show how redistributing twelve equal lengths of cord changes the angle at the first corner.
Scope: Read centimetres from out/geometry.json and build a round cord with mitred bends and a paper corner.
    The simplified knot is indicated by a thicker junction. Its binding strength and the elasticity of
    the string are outside the static geometry model.
Usage: Run make model string-triangle or make render string-triangle from the repository root.
Outputs: Report mesh side lengths and paper-corner alignment for all trials. Save the middle trial in the scene.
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


def assemble() -> None:
    """Check all three cord loops against one paper corner and keep the middle trial."""
    d = dimensions()
    unit, radius = d["unit"], d["diameter"] / 2
    width, height = d["paper"]
    thickness = d["paper_thickness"]
    origin = Vector((-3, -4, thickness + radius))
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
        gap = sides[1].x / sides[1].y * height
        matches = abs(gap) < 0.00001
        if matches != (trial == 1):
            raise ValueError(f"Unexpected paper-corner fit for {counts}: {gap:g} cm offset")
        print(
            f"Loop verified: {a:g}, {b:g}, {c:g} cm; {degrees(sides[0].angle(sides[1])):.2f} degrees; {abs(gap):.2f} cm edge offset"
        )
        if not matches:
            bpy.data.objects.remove(cord, do_unlink=True)

    table = material("Deep teal tabletop", (0.028, 0.18, 0.24), (0.50, 15, 15), 0.016)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    light((-8, 3, 14), (0, 0, 0), 1400, 8)
    light((8, -8, 10), (0, 0, 0), 560, 7)
