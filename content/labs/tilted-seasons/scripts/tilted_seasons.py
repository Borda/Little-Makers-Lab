"""Build the tilted ball seat, its paper with an arrow and the LED torch for the seasons card.

Purpose: Check the chosen ball, modelling-clay ring and light geometry for three positions at one orbital radius.
Scope: Read centimetres from out/geometry.json and place marked pole patches on a smooth sphere. The angle of
    incidence is evaluated against an ideal point at the lens centre and excludes reflection and room light.
Usage: Run make model tilted-seasons or make render tilted-seasons from the repository root.
Outputs: Populate the Blender scene for position A before the test, with the torch still off, and print the verified dimensions and incidence for A, B and C.
Failure: Raise ValueError if the ring or beam height misses the ball or a position fails its illumination check.
Used by: tools/studio.py in the isolated lab directory prepared by tools/build.py.
"""

from math import atan2, cos, isclose, pi, radians, sin, sqrt, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _ring(opening, wall, height, base):
    """Make a low clay ring whose inner upper rim supports the ball."""
    clay = material("Terracotta clay", (0.66, 0.125, 0.058), (10, 10, 10), 0.015)
    profile = [(opening, height), (opening + wall, height), (opening + wall, 0), (opening, 0)]
    profile = [(r, base + z) for r, z in profile]
    vertices, faces = [], []
    for i in range(96):
        theta = tau * i / 96
        vertices.extend((r * cos(theta), r * sin(theta), z) for r, z in profile)
        a, b = 4 * i, 4 * ((i + 1) % 96)
        faces.extend((a + j, b + j, b + (j + 1) % 4, a + (j + 1) % 4) for j in range(4))
    mesh = bpy.data.meshes.new("Clay ring")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(clay)
    support = bpy.data.objects.new("Clay ring", mesh)
    bpy.context.collection.objects.link(support)
    return support


def _torch(d, height):
    """Seat the torch on a pair of books with its lens facing the ball."""
    distance, radius, length = d["distance"], d["torch_radius"], d["torch_length"]
    slate = material("Blue rubber", (0.014, 0.075, 0.11), (10, 10, 10), 0.015)
    amber = material("Orange shell", (0.93, 0.22, 0.015), (20, 20, 20), 0.006, 0.33)
    glass = material("LED lens", (0.80, 0.95, 1.0), (1, 1, 1), 0, 0.2)
    height_under = height - radius
    for level, color in [(0, (0.52, 0.11, 0.10)), (1, (0.10, 0.28, 0.23))]:
        cover = material("Book cover", color, (15, 15, 15), 0.015)
        pages = material("Paper edges", (0.83, 0.77, 0.61), (0.2, 0.2, 30), 0.012)
        z = height_under * level / 2
        centre = distance + length / 2
        box("Book", (centre, 0, z + height_under / 4), (13.7, 9.5, height_under / 2), cover, 0.08)
        box("Paper edges", (centre, -4.70, z + height_under / 4), (12.9, 0.16, height_under / 2 - 0.24), pages, 0.06)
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
    radius, opening = d["ball_diameter"] / 2, d["ring_opening"] / 2
    distance, angle = d["distance"], radians(d["tilt_degrees"])
    if not 0 < opening < radius < distance or not 0 < angle < pi / 2:
        raise ValueError("Check the seat, ball-to-lens distance and pole tilt")
    height = d["card_thickness"] + d["ring_height"] + sqrt(radius**2 - opening**2)
    ring = _ring(opening, d["ring_wall"], d["ring_height"], d["card_thickness"])
    _card(d)
    lens = _torch(d, height)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=96, radius=radius, location=(0, 0, height))
    ball = bpy.context.object
    ball.name = "Foam ball with two polar tape patches"
    for name, color in [
        ("Pale blue foam", (0.50, 0.76, 0.80)),
        ("North pole tape", (1.0, 0.58, 0.07)),
        ("South pole tape", (1.0, 0.58, 0.07)),
    ]:
        ball.data.materials.append(material(name, color, (14, 14, 14), 0.016))
    north = Vector((sin(angle), 0, cos(angle)))
    patch_edge = cos(atan2(d["tape_width"] / 2, radius))
    for face in ball.data.polygons:
        face.use_smooth = True
        alignment = face.center.normalized().dot(north)
        if abs(alignment) > patch_edge:
            face.material_index = 1 if alignment > 0 else 2
    for value, side in (("N", 1), ("S", -1)):
        _letter(value, ball.location, radius, side * north)
    bpy.context.view_layer.update()
    mesh_points = [ball.matrix_world @ v.co for v in ball.data.vertices]
    bottom = min(v.z for v in mesh_points)
    measured = (max(v.z for v in mesh_points) - bottom) / 2
    rim = [ring.matrix_world @ v.co for v in list(ring.data.vertices)[::4]]
    if bottom <= 0 or any(not isclose((v - ball.location).length, measured, abs_tol=0.00001) for v in rim):
        raise ValueError("The ball must touch the inner rim above the tabletop")
    lens_centre = lens.location.copy()
    lens_centre.x = min((lens.matrix_world @ v.co).x for v in lens.data.vertices)
    if not isclose((lens_centre - ball.location).length, distance, abs_tol=0.00001) or lens_centre.z != ball.location.z:
        raise ValueError("The centre of the lens must match the ball's centre height and radius")
    print(f"Ball diameter {2 * measured:.2f} cm, rim insertion {rim[0].z - bottom:.2f} cm, lens at {distance:g} cm")
    for station, heading, expected in [
        ("A", Vector((1, 0, 0)), [True, False]),
        ("B", Vector((0, -1, 0)), [False, False]),
        ("C", Vector((-1, 0, 0)), [False, True]),
    ]:
        source = ball.location + distance * heading
        incidence = []
        for marker in (1, 2):
            patch = [face for face in ball.data.polygons if face.material_index == marker]
            values = [face.normal.dot(source - ball.matrix_world @ face.center) for face in patch]
            if station != "B" and min(values) <= 0 < max(values):
                raise ValueError(f"{station}: boundary cuts across marker {marker}")
            incidence.append(sum(values) / len(values))
        if [value > 0 for value in incidence] != expected:
            raise ValueError(f"{station}: unexpected incidence at the marked poles")
        print(f"{station}: projected light distance at N and S: {incidence[0]:.2f}, {incidence[1]:.2f} cm")
    table = material("Pale birch wood", (0.78, 0.62, 0.44), (8, 8, 8), 0.01)
    box("Table", (12, 0, -1), (200, 150, 2), table, 0.15)
    target = Vector((14, 0, 4))
    light((10, -26, 31), target, 12000, 30)
    light((34, 24, 25), target, 7000, 24)
