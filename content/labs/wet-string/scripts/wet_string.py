"""Build the two-cup station for pouring along a cotton string.

Purpose: Show the sloping guide and the gap between the cups at the instant of pouring.
Scope: Read centimetres from out/geometry.json and place a cotton string between a held cup and a stationary cup.
    Show the same route for dry and wet starts, with an illustrative film of water on the wet string.
Usage: Run make model wet-string or make render wet-string from the repository root.
Outputs: Populate the shared studio and report the modelled fall, span, rim clearance and string spare length.
Failure: Raise ValueError if the chord cannot reach, catches on the lower rim or lets the baseline fall into the cup.
Used by: Standalone geometry validation and the opening images of the wet-string lab. The model omits hands and
    does not calculate the amount of water reaching the cup.
"""

from math import cos, isclose, radians, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 64


def _surface(name, rings, finish):
    """Sweep the vessel or its water surface through circular sections."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in rings for i in range(SIDES)]
    faces = [tuple(reversed(range(SIDES))), tuple(range(len(vertices) - SIDES, len(vertices)))]
    for start in range(0, len(vertices) - SIDES, SIDES):
        for i in range(SIDES):
            a, b = start + i, start + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4 and abs(face.normal.z) < 0.85
    return cup


def _tube(name, points, radius, colour):
    """Draw a continuous round strand through the supplied world-space points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(colour)
    return obj


def _check_fit(d, source, receiver, dry, wet):
    """Measure the cup mesh rims and the matching dry and wet string routes."""
    bpy.context.view_layer.update()
    lip = source.matrix_world @ source.data.vertices[4 * SIDES].co
    inner_rim = receiver.data.vertices[5 * SIDES : 6 * SIDES]
    radius = min(v.co.xy.length for v in inner_rim)
    rim = max(v.co.z for v in inner_rim)
    tray_clearance = min((source.matrix_world @ v.co).z for v in source.data.vertices)
    if tray_clearance <= 0 or d["fill_depth"] >= rim:
        raise ValueError("The cup must clear the tray and hold the starting depth")

    if not (isclose(-lip.x, d["reach"], abs_tol=0.00001) and isclose(lip.z - rim, d["drop"], abs_tol=0.00001)):
        raise ValueError("The pouring lip is outside the measured start position")
    miss = -lip.x - radius
    if miss <= 0:
        raise ValueError("A free vertical stream would hit the receiving cup")
    print(f"No string: vertical reference misses the receiving opening by {miss:.2f} cm")

    for string in (dry, wet):
        tail, start, end = [point.co.xyz.copy() for point in string.data.splines[0].points]
        radius_string = string.data.bevel_depth
        local_tail = source.matrix_world.inverted() @ tail
        if not (d["cup_floor"] + radius_string < local_tail.z < rim and local_tail.xy.length < radius):
            raise ValueError(f"{string.name} spare length must fit inside the pouring cup")
        if not (receiver.data.vertices[-1].co.z < end.z < rim and end.xy.length < radius):
            raise ValueError(f"{string.name} terminates outside the receiving cup")
        crossing = start.lerp(end, (start.z - rim) / (start.z - end.z))
        clearance = radius - crossing.xy.length - radius_string
        length = (tail - start).length + (start - end).length
        if clearance <= 0 or not isclose(length, d["string_length"], abs_tol=0.00001):
            raise ValueError(f"{string.name} catches on the receiving rim or departs from the cut length")
        if not isclose((start - lip).length, radius_string, abs_tol=0.00001):
            raise ValueError(f"{string.name} must meet the upper cup lip")
        print(
            f"{string.name}: {d['reach']:g} cm reach, {d['drop']:g} cm lip difference, "
            f"{(start - end).length:.2f} cm sloping span, {clearance:.2f} cm clear at lower rim, "
            f"{rim - end.z:.2f} cm below lower rim, {(tail - start).length:.2f} cm grip tail"
        )


def assemble() -> None:
    """Place the cups on a spill tray and keep the wet trial in the visible scene."""
    d = dimensions()
    cup_material = material("Clear reusable plastic", (0.62, 0.89, 0.95), (1, 1, 1), 0, 0.12)
    clear_wall(cup_material)
    cup_radius, height, wall, floor = (d[key] for key in ("cup_radius", "cup_height", "cup_wall", "cup_floor"))
    cup_profile = [
        (cup_radius + wall - 0.12, 0),
        (cup_radius + wall - 0.03, 0.07),
        (cup_radius + wall, 0.20),
        (cup_radius + wall + 0.06, height - 0.16),
        (cup_radius + wall, height),
        (cup_radius, height),
        (cup_radius - 0.035, height - 0.09),
        (cup_radius, height - 0.24),
        (cup_radius, floor + 0.08),
        (cup_radius - 0.08, floor),
    ]
    source = _surface("Upper pouring cup", cup_profile, cup_material)
    receiver = _surface("Lower catching cup", cup_profile, cup_material)

    source.rotation_euler.y = radians(d["tilt"])
    desired_lip = Vector((-d["reach"], 0, d["cup_height"] + d["drop"]))
    source.location = desired_lip - source.rotation_euler.to_matrix() @ source.data.vertices[4 * SIDES].co
    radius = d["string_diameter"] / 2
    start = desired_lip + Vector((0, 0, radius))
    end = Vector((0, 0, d["cup_height"] - d["tip_inset"]))
    # The loose end is held at the lip. Its illustrative tail points back through the open cup.
    tail = start + Vector((-1, 0, 0.2)).normalized() * (d["string_length"] - (end - start).length)
    cotton = material("Golden cotton thread", (0.95, 0.61, 0.22), (3, 38, 38), 0.01)
    dry = _tube("Dry start", (tail, start, end), radius, cotton)
    wet = _tube("Wet start", (tail, start, end), radius, cotton)
    _check_fit(d, source, receiver, dry, wet)
    bpy.data.objects.remove(dry, do_unlink=True)

    water = material("Blue water path", (0.014, 0.31, 0.67), (1, 1, 1), 0, 0.19)
    liquid(water, ripple=0.02)
    # Keep a visible curved waterline at the wall and a shallow collected pool.
    pool_radius = cup_radius - 0.006
    _surface(
        "Water collected in the lower cup",
        [(pool_radius - 0.08, floor + 0.005), (pool_radius, floor + 0.58), (pool_radius - 0.12, floor + 0.53)],
        water,
    )
    path_offset = Vector((0, -0.07, -0.12))
    _tube("Illustrative water path", (start + path_offset, end + path_offset), 0.14, water)
    for name, point, size in (
        ("Drop at the string end", end + Vector((0, 0, -0.40)), 0.24),
        ("Drop below the string", end + Vector((0, 0, -1.30)), 0.14),
    ):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=size, location=point)
        drop = bpy.context.object
        drop.name = name
        drop.scale.z = 1.42
        drop.data.materials.append(water)
        for face in drop.data.polygons:
            face.use_smooth = True

    tray = material("Apricot molded plastic spill tray", (0.87, 0.29, 0.12), (9, 9, 9), 0, 0.27)
    table = material("Pale blue worktop", (0.64, 0.72, 0.78), (10, 10, 10), 0.008, 0.76)
    width, depth = d["tray"]
    molded_basin(width - 1.6, depth - 1.6, 0.68, 0.40, 1.31, 2.1, tray).location = (-9, 0, -0.68)
    box("Table", (0, 0, -1.64), (310, 260, 2), table, 0.22)
    for point, power, size in [((-25, -19, 38), 13500, 25), ((11, 12, 36), 15000, 20)]:
        light(point, (-8, 0, 10), power, size)
