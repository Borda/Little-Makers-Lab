"""Build the globe on its slanted skewer, the box that holds it and the LED torch for the seasons card.

Purpose: Check the ball, the skewer in its two box holes and the light for three positions at one orbital radius.
Scope: Read centimetres from out/geometry.json and place marked pole patches on a smooth sphere. The two holes
    alone set the slant. The angle of incidence is evaluated against an ideal point at the lens centre and excludes reflection and room light.
Usage: Run make model tilted-seasons or make render tilted-seasons from the repository root.
Outputs: Populate the Blender scene for position A before the test, with the torch still off, and print the verified dimensions and incidence for A, B and C.
Failure: Raise ValueError if the holes miss the slant, the slant changes between places, the globe tips or touches
    its box, the skewer is too short or meets the table, or a position fails its illumination check.
Used by: tools/studio.py in the isolated lab directory prepared by tools/build.py.
"""

from math import atan2, cos, degrees, isclose, pi

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

PLACES = [
    ("A", Vector((1, 0, 0)), [True, False]),
    ("B", Vector((0, -1, 0)), [False, False]),
    ("C", Vector((-1, 0, 0)), [False, True]),
]


def _axis(d, corner):
    """Return the two holes of a box, the ball centre and the direction of N, all from the measured offsets."""
    # The corner is the middle of the upper left edge of the box. Both holes lie equally far from it.
    top = corner + Vector((d["hole_offset"], 0, 0))
    side = corner - Vector((0, 0, d["hole_offset"]))
    north = (top - side).normalized()
    return top, side, top + d["hole_to_ball"] * north, north


def _check_slant(d):
    """Check that the holes give the planned slant and that it stays the same at A, B and C."""
    ball_from_corner = _axis(d, Vector((0, 0, 0)))[2]
    slants = []
    for name, towards_lens, _ in PLACES:
        # The box slides without turning until the ball stands over the mark, 30 cm from the cross.
        ball = Vector((0, 0, d["box_height"] + ball_from_corner.z)) - d["distance"] * towards_lens
        _, _, centre, north = _axis(d, ball - ball_from_corner)
        if (centre - ball).length > 1e-5:
            raise ValueError(f"{name}: the ball does not stand over its mark")
        slants.append(north)
        print(
            f"{name}: axis {degrees(north.angle(Vector((0, 0, 1)))):.1f} degrees from vertical, "
            f"towards the right at ({north.x:.3f}, {north.y:.3f}, {north.z:.3f})"
        )
    if any((north - slants[0]).length > 1e-6 for north in slants):
        raise ValueError("The axis must keep its direction all the way round")
    if not isclose(degrees(slants[0].angle(Vector((0, 0, 1)))), d["tilt_degrees"], abs_tol=0.01):
        raise ValueError("The two holes do not give the planned slant")


def _check_stand(d, radius, centre, side, north):
    """Check the length of the skewer, the gap to the box, the balance and the upright holes of the challenge."""
    inside = (centre - side).length
    above = d["skewer_length"] - d["skewer_out"] - inside - radius
    foot = side.z - d["skewer_out"] * north.z
    gap = centre.z - radius - d["box_height"]
    spare = min(centre.x + d["box_length"] / 2, d["box_length"] / 2 - centre.x)
    upright = d["skewer_out"] + inside
    if above < 1 or foot < 0.5:
        raise ValueError("The skewer is too short, or it meets the table")
    if gap < 0.3 or spare < 3 or upright - radius < d["box_height"] + 0.3:
        raise ValueError("The ball touches the box, or the globe tips over")
    print(
        f"Skewer stands {above:.2f} cm out of N and {foot:.2f} cm above the table, ball {gap:.2f} cm above the box, "
        f"its weight {spare:.2f} cm inside the base; upright, the ball centre is {upright:.2f} cm high"
    )


def _stand(d, side, north):
    """Build the box with its arrow, the skewer and the tape over its lower end."""
    card = material("Kraft card", (0.56, 0.37, 0.2), (0.4, 8, 6), 0.006)
    ink = material("Black ink paper", (0.02, 0.05, 0.09), (8, 8, 8), 0)
    tape = material("Paper tape", (1.0, 0.58, 0.07), (12, 12, 12), 0.006)
    wood = material("Birch skewer wood", (0.72, 0.5, 0.28), (8, 8, 1), 0.004)
    length, width, height = d["box_length"], d["box_width"], d["box_height"]
    box("Tea box", (0, 0, height / 2), (length, width, height), card, 0.12)
    front = -width / 2 - 0.01
    box("Arrow shaft", (0, front, height / 2), (6.4, 0.02, 0.42), ink, 0)
    for turn in (1, -1):
        head = box("Arrow head", (2.75, front, height / 2 + turn * 0.6), (1.9, 0.02, 0.42), ink, 0)
        head.rotation_euler.y = turn * pi / 4
    for offset in (-0.45, 0.45):
        box("Upright mark", (0, 0, height + 0.01), (1.2, 0.16, 0.02), ink, 0).rotation_euler.z = (
            pi / 4 * (1 if offset > 0 else -1)
        )
    low = side - d["skewer_out"] * north
    high = low + d["skewer_length"] * north
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=d["skewer_radius"], depth=d["skewer_length"], location=(low + high) / 2
    )
    skewer = bpy.context.object
    skewer.name = "Skewer"
    skewer.rotation_euler = north.to_track_quat("Z", "Y").to_euler()
    skewer.data.materials.append(wood)
    strip = box("Tape", side + Vector((-0.42, 0, -0.42)), (0.06, 2, 1.7), tape, 0)
    strip.rotation_euler.y = pi / 4


def _torch(d, height):
    """Seat the torch on four books with its lens facing the ball."""
    distance, radius, length = d["distance"], d["torch_radius"], d["torch_length"]
    slate = material("Blue rubber", (0.014, 0.075, 0.11), (10, 10, 10), 0.015)
    amber = material("Orange shell", (0.93, 0.22, 0.015), (20, 20, 20), 0.006, 0.33)
    glass = material("LED lens", (0.80, 0.95, 1.0), (1, 1, 1), 0, 0.2)
    height_under = height - radius
    for level, color in enumerate([(0.52, 0.11, 0.10), (0.10, 0.28, 0.23), (0.62, 0.40, 0.08), (0.08, 0.20, 0.42)]):
        cover = material("Book cover", color, (15, 15, 15), 0.015)
        pages = material("Paper edges", (0.83, 0.77, 0.61), (0.2, 0.2, 30), 0.012)
        z = height_under * level / 4
        centre = distance + length / 2
        box("Book", (centre, 0, z + height_under / 8), (13.7, 9.5, height_under / 4), cover, 0.08)
        box("Paper edges", (centre, -4.70, z + height_under / 8), (12.9, 0.16, height_under / 4 - 0.24), pages, 0.06)
    for name, offset, depth, width, finish in [
        ("LED lens", 0, 0.13, radius * 0.79, glass),
        ("Lens rim", 0.13, 0.40, radius, slate),
        ("Torch shell", 0.53, length - 1.14, radius, amber),
        ("Rubber cap", length - 0.61, 0.61, radius, slate),
    ]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=width,
            depth=depth,
            location=(distance + offset + depth / 2, 0, height),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        for face in part.data.polygons:
            face.use_smooth = len(face.vertices) == 4
    box("On switch", (distance + 4, 0, height + radius), (1.3, 0.8, 0.35), slate, 0.13)
    return bpy.data.objects["LED lens"]


def _card(d):
    """Lay the stiff paper under the ring with an arrow towards the tilt of N."""
    paper = material("White paper", (0.86, 0.86, 0.82), (8, 8, 8), 0.002)
    ink = material("Black ink paper", (0.02, 0.05, 0.09), (8, 8, 8), 0)
    thick = d["card_thickness"]
    box("Stiff paper", (0, 0, thick / 2), (d["card_length"], d["card_width"], thick), paper, 0.01)
    box("Arrow shaft", (4.8, 0, thick), (2.6, 0.24, 0.02), ink, 0.005)
    for side in (1, -1):
        head = box("Arrow head", (5.75, 0.32 * side, thick), (1, 0.24, 0.02), ink, 0.005)
        head.rotation_euler.z = -side * pi / 4


def _letter(value, centre, radius, normal):
    """Write a letter on the tape at the pole that the normal points to."""
    across = (Vector((normal.z, 0, -normal.x)) + Vector((0, 1, 0))).normalized()
    bpy.ops.object.text_add()
    letter = bpy.context.object
    letter.name = f"Letter {value}"
    letter.data.body = value
    letter.data.size = 2
    letter.data.offset = 0.03
    letter.data.align_x = letter.data.align_y = "CENTER"
    letter.data.materials.append(material("Black ink paper", (0.02, 0.05, 0.09), (8, 8, 8), 0))
    turn = Matrix((across, normal.cross(across), normal)).transposed().to_4x4()
    letter.matrix_world = Matrix.Translation(centre + normal * (radius + 0.03)) @ turn


def assemble() -> None:
    """Check the seat and incidences, then light the assembled first position."""
    d = dimensions()
    radius = d["ball_diameter"] / 2
    distance = d["distance"]
    _check_slant(d)
    corner = Vector((-d["box_length"] / 2, 0, d["box_height"]))
    _, side, centre, north = _axis(d, corner)
    _check_stand(d, radius, centre, side, north)
    _stand(d, side, north)
    lens = _torch({**d, "distance": centre.x + distance}, centre.z)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=96, radius=radius, location=centre)
    ball = bpy.context.object
    ball.name = "Foam ball with two polar tape patches"
    for name, color in [
        ("White foam", (0.80, 0.86, 0.87)),
        ("North pole tape", (1.0, 0.58, 0.07)),
        ("South pole tape", (1.0, 0.58, 0.07)),
    ]:
        ball.data.materials.append(material(name, color, (14, 14, 14), 0.016))
    patch_edge = cos(atan2(d["tape_width"] / 2, radius))
    for face in ball.data.polygons:
        face.use_smooth = True
        alignment = face.center.normalized().dot(north)
        if abs(alignment) > patch_edge:
            face.material_index = 1 if alignment > 0 else 2
    bpy.ops.mesh.primitive_torus_add(
        major_radius=radius,
        minor_radius=0.05,
        major_segments=128,
        location=centre,
        rotation=north.to_track_quat("Z", "Y").to_euler(),
    )
    bpy.context.object.name = "Equator line"
    bpy.context.object.data.materials.append(material("Blue ink paper", (0.05, 0.25, 0.6), (8, 8, 8), 0))
    for value, side in (("N", 1), ("S", -1)):
        _letter(value, ball.location, radius, side * north)
    bpy.context.view_layer.update()
    mesh_points = [ball.matrix_world @ v.co for v in ball.data.vertices]
    measured = (max(v.z for v in mesh_points) - min(v.z for v in mesh_points)) / 2
    if not isclose(measured, radius, abs_tol=0.001):
        raise ValueError("The ball does not have the planned size")
    lens_centre = lens.location.copy()
    lens_centre.x = min((lens.matrix_world @ v.co).x for v in lens.data.vertices)
    if not isclose((lens_centre - ball.location).length, distance, abs_tol=0.00001) or lens_centre.z != ball.location.z:
        raise ValueError("The centre of the lens must match the ball's centre height and radius")
    print(f"Ball diameter {2 * measured:.2f} cm, centre {centre.z:.2f} cm high, lens at {distance:g} cm")
    for station, heading, expected in PLACES:
        source = ball.location + distance * heading
        incidence = []
        for marker in (1, 2):
            patch = [face for face in ball.data.polygons if face.material_index == marker]
            values = [face.normal.dot(source - ball.matrix_world @ face.center) for face in patch]
            if station != "B" and min(values) <= 0 < max(values):
                raise ValueError(f"{station}: boundary cuts across marker {marker}")
            incidence.append(sum(values) / len(values))
            # The box must not shade a mark: at its ends each ray has to pass above the lid.
            for face in patch:
                point = ball.matrix_world @ face.center
                if point.z <= d["box_height"] + 0.5:
                    raise ValueError(f"{station}: the box shades marker {marker}")
        if [value > 0 for value in incidence] != expected:
            raise ValueError(f"{station}: unexpected incidence at the marked poles")
        print(f"{station}: projected light distance at N and S: {incidence[0]:.2f}, {incidence[1]:.2f} cm")
    table = material("Pale birch wood", (0.78, 0.62, 0.44), (8, 8, 8), 0.01)
    box("Table", (14, 0, -1), (200, 150, 2), table, 0.15)
    target = Vector((14, 0, 6))
    light((10, -26, 31), target, 12000, 30)
    light((34, 24, 25), target, 7000, 24)
