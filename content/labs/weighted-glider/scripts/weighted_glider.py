"""Assemble the twice-folded paper dart and check the removable weight.

Purpose: Give the illustrator the folded A4 silhouette and the three positions for one plasticine ball.
Scope: Read centimetres from out/geometry.json. Represent the mid-surfaces and the flaps folded inwards. Check each
    position of the ball along the lower edge and the clear length for the fingers without simulating flight.
Usage: Run make model weighted-glider or make lab weighted-glider from the repository root.
Outputs: Add the glider, ball and floor to the shared Blender scene.
Failure: Raise an error before saving the model if the outlines or attachment points are inconsistent.
Used by: The weighted-glider fitting check and illustrated opening image.
"""

from math import isclose, pi, tan

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _paper(name, vertices, thickness, color, pose):
    """Build one folded paper panel in its resting pose with a thin edge."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([pose @ Vector(v) for v in vertices], [], [tuple(range(len(vertices)))])
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(color)
    modifier = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 0
    return paper


def _resting_pose(length, spine, span, radius, position) -> Matrix:
    """Turn the glider so that the ball, the tail and the far wing tip touch the floor."""
    pitch, roll = radius / (length - position), spine / span
    up = Vector((-pitch, -roll, 1)).normalized()
    along = Vector((1, 0, pitch)).normalized()
    turn = Matrix((along, up.cross(along), up)).to_4x4()
    return Matrix.Translation((-length / 2, 0, 0)) @ turn @ Matrix.Translation((0, 0, length * pitch))


def _check_fit(d, wing_start, span) -> None:
    """Keep the ball on the body at every mark and leave room for the launching fingers."""
    radius = d["ball_diameter"] / 2
    first, middle, last = d["positions"]
    if not 0 < 2 * radius < d["body"] < d["width"] / 2 < d["length"]:
        raise ValueError("Both wing folds must fit the A4 sheet and leave room for the ball")
    if not isclose(2 * span, d["width"] - 2 * d["body"], abs_tol=0.00001):
        raise ValueError("Spread wing width does not match the two crease positions")
    for position in d["positions"]:
        # The body reaches its full height only behind the slanted nose.
        height = min(d["body"], position * d["body"] / wing_start)
        if position - radius < 0 or position + radius > d["length"] or height < radius:
            raise ValueError("The ball does not fit on the body at the specified mark")
        print(f"Ball fit verified: {position:g} cm from nose, body {height:.2f} cm high there")
    clear = last - middle - 2 * radius
    if clear < d["finger_room"]:
        raise ValueError("The fingers need a clear length between the second and the third mark")
    print(
        f"Finger room verified: {clear:.1f} cm between the balls at {middle:g} and {last:g} cm, first mark {first:g} cm"
    )


def assemble() -> None:
    """Fold two matching wings and rest the glider on the floor with the ball at the first mark."""
    d = dimensions()
    length, body, thickness = d["length"], d["body"], d["paper_thickness"]
    slope = tan(pi / 8)
    # The second fold meets the sheet edge here. Its flap ends on the centre crease at the same length as the slant.
    corner = d["width"] / 2 / slope
    wing_start = body / slope
    span = d["width"] / 2 - body
    slant = d["width"] / 2 * 2**0.5
    flap_end = slant + body * (corner - slant) / (d["width"] / 2)
    _check_fit(d, wing_start, span)

    radius = d["ball_diameter"] / 2
    position = d["positions"][0]
    pose = _resting_pose(length, body, span, radius, position)
    blue = material("Pale blue copy paper", (0.4, 0.66, 0.86), (20, 20, 20), 0.005)
    inner = material("Folded blue paper", (0.2, 0.47, 0.74), (20, 20, 20), 0.005)
    for side in (-1, 1):
        gap = side * thickness
        edge = side * span
        wing = [(wing_start, gap, body), (corner, edge, body), (length, edge, body), (length, gap, body)]
        _paper("Wing", wing, thickness, blue, pose)
        flap = [(wing_start, gap, body), (flap_end, gap, body), (corner, edge, body)]
        _paper("Folded flap", [(x, y, z + thickness * 1.5) for x, y, z in flap], thickness, inner, pose)
        panel = [(0, gap, 0), (length, gap, 0), (length, gap, body), (wing_start, gap, body)]
        _paper("Body side", panel, thickness, inner, pose)
        for mark in d["positions"]:
            y = side * thickness * 1.8
            _paper(
                "Pencil mark",
                [(mark - 0.06, y, 0), (mark + 0.06, y, 0), (mark + 0.06, y, 0.9), (mark - 0.06, y, 0.9)],
                thickness / 4,
                material("Pencil graphite", (0.05, 0.06, 0.08), (20, 20, 20), 0.002),
                pose,
            )

    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=radius, location=pose @ Vector((position, 0, 0))
    )
    weight = bpy.context.object
    weight.name = "Plasticine ball"
    weight.data.materials.append(material("Orange plasticine", (0.9, 0.2, 0.05), (18, 18, 18), 0.004))
    for polygon in weight.data.polygons:
        polygon.use_smooth = True

    contacts = [weight.location.z - radius, (pose @ Vector((length, 0, 0))).z, (pose @ Vector((length, span, body))).z]
    if max(map(abs, contacts)) > 0.02:
        raise ValueError("The ball, tail and wing tip must rest on the floor")
    print(f"Glider fit verified: body {body:g} cm, spread wings {2 * span:.2f} cm, wings start {wing_start:.2f} cm")
    surface = material("Apricot floor", (0.78, 0.55, 0.34), (11, 11, 11), 0.009)
    box("Floor", (0, 0, -0.52), (140, 120, 1), surface, 0.15)
    light((-30, -15, 36), (0, 0, 2), 9000, 22)
    light((25, 17, 23), (0, 0, 2), 5000, 29)
