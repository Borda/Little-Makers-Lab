"""Model a horse chestnut shoot with three levels of winter buds and leaf scars.

Purpose: Give the lab opening a dimensioned view of the buds and marks left by the fallen leaves.
Scope: Read the lab's illustrative centimetre dimensions through the shared studio. The model shows one bare shoot
    with opposite pairs of buds and a terminal bud, with a scar under each side bud.
Usage: Run make model twig-buds or make lab twig-buds from the repository root.
Outputs: Populate the shared Blender scene with the shoot, buds, scars and contrasting backdrop.
Failure: Raise an error if the node order, bud contact or leaf scar placement fails the local geometry checks.
Used by: The lab render and the preview available to the chapter opening.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, *materials):
    """Place a smooth mesh and its materials in the studio scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for surface in materials:
        mesh.materials.append(surface)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _bud(name, base, direction, length, radius, scales):
    """Make a pointed bud with overlapping scale bands along its measured axis."""
    across = direction.cross(Vector((0, -1, 0))).normalized()
    normal = direction.cross(across)
    sides = 24
    rings = [
        (0.00, 0.60),
        (0.18, 0.90),
        (0.37, 1.00),
        (0.43, 0.91),
        (0.55, 0.90),
        (0.64, 0.78),
        (0.71, 0.77),
        (0.88, 0.49),
        (0.97, 0.17),
    ]
    vertices = []
    for fraction, width in rings:
        for index in range(sides):
            angle = 2 * pi * index / sides
            bent = fraction + 0.035 * sin(3 * angle) * sin(pi * fraction)
            radial = across * cos(angle) + normal * sin(angle)
            vertices.append(base + direction * (length * bent) + radial * (radius * width))
    vertices.append(base + direction * length)

    faces = [tuple(reversed(range(sides)))]
    for level in range(len(rings) - 1):
        for index in range(sides):
            a = level * sides + index
            b = level * sides + (index + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    start = sides * (len(rings) - 1)
    faces.extend((start + index, start + (index + 1) % sides, len(vertices) - 1) for index in range(sides))
    obj = _mesh(name, vertices, faces, *scales)
    for face in obj.data.polygons[1:]:
        band = (face.index - 1) // sides
        face.material_index = 1 if band in (2, 5) else 0
    return obj


def _check_bud(shoot, bud, length, sides=24):
    """Check that the bud base intersects the bark and its tip remains outside."""
    base_points = [vertex.co for vertex in bud.data.vertices[:sides]]
    base = sum(base_points, Vector((0, 0, 0))) / len(base_points)
    tip = bud.data.vertices[-1].co
    for point, expected in ((base, -1), (tip, 1)):
        found, surface, normal, _ = shoot.closest_point_on_mesh(shoot.matrix_world.inverted() @ point)
        offset = shoot.matrix_world.to_quaternion().inverted() @ (point - shoot.matrix_world @ surface)
        if not found or offset.dot(normal) * expected <= 0:
            raise ValueError(f"{bud.name} fails its bark contact check")
    if not isclose((tip - base).length, length, abs_tol=0.00001):
        raise ValueError(f"{bud.name} has an incorrect length")


def _surface_point(shoot, centre, outward, across, fraction, lateral, clearance):
    """Place a mark just above the actual taper mesh at a specific station."""
    inverse = shoot.matrix_world.inverted()
    point = centre + across * lateral
    start = point + outward * 2
    hit, surface, normal, _ = shoot.ray_cast(inverse @ start, inverse.to_3x3() @ -outward)
    if not hit:
        raise ValueError(f"Leaf scar misses bark at {fraction:g} cm")
    return shoot.matrix_world @ surface + (shoot.matrix_world.to_3x3() @ normal) * clearance


def _scar(shoot, origin, axis, outward, station, width, height, colours):
    """Wrap a notched scar and visible bundle dots onto the shoot below a side bud."""
    across = axis.cross(outward)
    outline = [
        (-0.49, 0.31),
        (-0.30, 0.47),
        (0, 0.29),
        (0.30, 0.47),
        (0.49, 0.31),
        (0.46, -0.07),
        (0.29, -0.33),
        (0, -0.50),
        (-0.29, -0.33),
        (-0.46, -0.07),
    ]

    def surface(x, y, clearance):
        """Map one point in scar coordinates onto the bark."""
        position = station + y * height
        return _surface_point(shoot, origin + axis * position, outward, across, position, x * width, clearance)

    # Short faces follow the tapered bark instead of cutting through its rounded surface.
    steps = 4
    vertices = [surface(0, 0, 0.018)]
    faces = []
    for index, (x, y) in enumerate(outline):
        next_x, next_y = outline[(index + 1) % len(outline)]
        start = len(vertices)
        for row in range(1, steps + 1):
            for column in range(row + 1):
                a, b = (row - column) / steps, column / steps
                vertices.append(surface(a * x + b * next_x, a * y + b * next_y, 0.018))
        faces.append((0, start + 1, start))
        lower = start
        for row in range(1, steps):
            upper = lower + row + 1
            for column in range(row):
                faces.append((lower + column, upper + column + 1, upper + column))
                faces.append((lower + column, lower + column + 1, upper + column + 1))
            faces.append((lower + row, upper + row + 1, upper + row))
            lower = upper
    scar = _mesh("Leaf scar", vertices, faces, colours[0])
    inverse = shoot.matrix_world.inverted()
    for face in scar.data.polygons:
        found, nearest, normal, _ = shoot.closest_point_on_mesh(inverse @ face.center)
        if not found or (inverse @ face.center - nearest).dot(normal) <= 0:
            raise ValueError("Leaf scar surface cuts through the bark")
    positions = [(vertex.co - origin).dot(axis) for vertex in scar.data.vertices]
    if min(positions) <= 0 or max(positions) >= station + height / 2:
        raise ValueError("Leaf scar crosses its intended station")

    for column, row in [
        (-0.30, 0.15),
        (-0.22, -0.04),
        (-0.12, -0.20),
        (0, -0.26),
        (0.12, -0.20),
        (0.22, -0.04),
        (0.30, 0.15),
    ]:
        dots = [surface(column + 0.043 * cos(i * pi / 6), row + 0.043 * sin(i * pi / 6), 0.041) for i in range(12)]
        _mesh("Bundle mark", dots, [tuple(range(12))], colours[1])
    return max(positions)


def assemble() -> None:
    """Check six scar and side bud pairs and one terminal bud on a tapered shoot."""
    d = dimensions()
    length = d["shoot_length"]
    nodes = d["nodes"]
    if len(nodes) != 3 or not 0 < nodes[0] < nodes[1] < nodes[2] < length:
        raise ValueError("Use three successive levels between the base and shoot tip")

    axis = Vector((0.94, 0, 0.342)).normalized()
    origin = axis * (-length / 2)
    front = Vector((0, -1, 0))
    up = front.cross(axis)
    rotation = axis.to_track_quat("Z", "Y")
    bark = material("Chestnut bark", (0.22, 0.13, 0.071), (17, 18, 3), 0.042)
    scales = (
        material("Glossy chestnut bud", (0.21, 0.055, 0.027), (14, 14, 10), 0.014, 0.32),
        material("Dark scale seams", (0.073, 0.018, 0.013), (20, 20, 15), 0.011, 0.44),
    )
    scar_colours = (
        material("Warm cork leaf scar", (0.65, 0.40, 0.21), (18, 18, 18), 0.009),
        material("Dark leaf traces", (0.11, 0.051, 0.026), (18, 18, 18), 0),
    )
    bpy.ops.mesh.primitive_cone_add(
        vertices=64,
        radius1=d["base_radius"],
        radius2=d["tip_radius"],
        depth=length,
        rotation=rotation.to_euler(),
    )
    shoot = bpy.context.object
    shoot.name = "Tapered horse chestnut shoot"
    shoot.data.materials.append(bark)
    for face in shoot.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    bpy.context.view_layer.update()
    station_limits = [(shoot.matrix_world @ vertex.co - origin).dot(axis) for vertex in shoot.data.vertices]
    if not isclose(max(station_limits) - min(station_limits), length, abs_tol=0.00001):
        raise ValueError("Shoot mesh has an incorrect length")

    for level, station in enumerate(nodes):
        angle = pi * (0.19 + level / 2)
        for side in (-1, 1):
            outward = side * (front * cos(angle) + up * sin(angle))
            node = origin + axis * station
            radius = d["base_radius"] + (d["tip_radius"] - d["base_radius"]) * station / length
            base = node + outward * (radius - 0.105)
            direction = (0.88 * axis + 0.48 * outward).normalized()
            bud = _bud("Side bud", base, direction, d["side_bud_length"], d["side_bud_radius"], scales)
            _check_bud(shoot, bud, d["side_bud_length"])
            scar_station = station - d["scar_gap"] - d["scar_height"] / 2
            scar_end = _scar(
                shoot, origin, axis, outward, scar_station, d["scar_width"], d["scar_height"], scar_colours
            )
            if station - scar_end < d["scar_gap"] - 0.00001:
                raise ValueError("Leaf scar overlaps the side bud station")

    terminal = _bud(
        "Terminal bud",
        origin + axis * (length - 0.10),
        axis,
        d["terminal_bud_length"],
        d["terminal_bud_radius"],
        scales,
    )
    _check_bud(shoot, terminal, d["terminal_bud_length"])
    print(
        f"Twig fit: {length:g} cm shoot, opposing pairs at {nodes} cm, six scars below the side buds; terminal bud attached."
    )
    box(
        "Cool matte backdrop",
        (0, 3, 0),
        (40, 0.3, 25),
        material("Blue-green field", (0.30, 0.47, 0.47), (3, 3, 3), 0.005),
        0,
    )
    target = Vector((0, 0, 0))
    light((-8, -9, 12), target, 5600, 13)
    light((10, -5, 6), target, 2600, 10)
