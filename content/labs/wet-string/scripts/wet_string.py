"""Build the two cups joined by a cotton string, just before the child pours.

Purpose: Show the taut route between two pegs and the gap between the cups without giving away where the water goes.
Scope: Read centimetres from out/geometry.json. The string is pegged inside the rear rim of the upper cup, crosses
    its mouth and lip, and is pegged inside the far rim of the lower cup. Its marked length sets the height.
Usage: Run make model wet-string or make render wet-string from the repository root.
Outputs: Populate the shared studio and report the height, span and rim clearance for each tape position.
Failure: Raise ValueError if the string cannot span the gap, touches the near rim, if the water spills before the
    pour or if the unguided stream would fall into the lower cup.
Used by: Standalone geometry validation and the opening images of the wet-string lab. The model omits hands and
    does not calculate the amount of water reaching the cup.
"""

from math import cos, isclose, radians, sin, sqrt, tan, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Matrix, Vector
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


def _route(d, reach):
    """Return the height of the pouring lip above the lower rim when the string is taut, and the sloping span."""
    # Between the dots the string first crosses the mouth, from the inner rear rim to the outer lip.
    span = d["string_between"] - (2 * d["cup_radius"] + d["cup_wall"])
    across = reach + d["cup_radius"]
    if span <= across:
        raise ValueError(f"The string cannot reach across {reach} cm")
    return sqrt(span**2 - across**2), span


def _check_routes(d):
    """Measure the taut string for the main tape position and for both choices in the challenge."""
    outer = d["cup_radius"] + d["cup_wall"]
    for reach in (d["reach"], *d["other_reach"]):
        rise, span = _route(d, reach)
        # The string drops evenly from the lip to the far inner rim. Compare it with the near rim it passes over.
        clearance = rise * (outer + d["cup_radius"]) / (reach + d["cup_radius"]) - d["string_diameter"] / 2
        miss = reach - outer
        if clearance <= 0.5 or miss <= 0:
            raise ValueError(f"At {reach} cm the string touches the near rim or the free stream hits the cup")
        print(
            f"{reach:g} cm gap: lip {rise:.2f} cm above the lower rim, {span:.2f} cm sloping span, "
            f"{clearance:.2f} cm clear over the near rim, free stream misses the cup by {miss:.2f} cm"
        )
    if d["string_tail"] >= d["cup_height"] - d["cup_floor"]:
        raise ValueError("The string end must hang free inside the cup")
    print(f"String to cut: {d['string_between'] + 2 * d['string_tail']:g} cm")


def _radius(d, z):
    """Return the inner radius of the tapered cup at a height."""
    return d["cup_base_radius"] + (d["cup_radius"] - d["cup_base_radius"]) * z / d["cup_height"]


def _tilted_water(d, angle, finish, name):
    """Fill a cup in its own frame so the surface is level after the cup is turned by the angle."""
    slope, floor, fill = tan(angle), d["cup_floor"] + 0.01, d["fill_depth"]
    rows = 24
    vertices = []
    for row in range(rows + 1):
        for i in range(SIDES):
            c, s = cos(tau * i / SIDES), sin(tau * i / SIDES)
            # Solve for the wall point where the level surface meets the taper, then space the rows below it.
            top = fill
            for _ in range(12):
                top = fill + _radius(d, top) * c * slope
            if top >= d["cup_height"] - 0.3:
                raise ValueError("The water would spill before the pour")
            z = floor + (max(top, floor) - floor) * row / rows
            r = _radius(d, z) - 0.02
            vertices.append((r * c, r * s, z))
    faces = [tuple(reversed(range(SIDES))), tuple(range(rows * SIDES, (rows + 1) * SIDES))]
    for row in range(rows):
        for i in range(SIDES):
            a, b = row * SIDES + i, row * SIDES + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    water = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(water)
    mesh.materials.append(finish)
    return water


def _peg(name, frame, wood, steel):
    """Clip a spring clothes peg over a rim.

    The frame puts the rim at the origin with the legs pointing up.
    """
    for side in (-1, 1):
        lean = Matrix.Rotation(radians(7 * side), 4, "Y")
        leg = box(f"{name} leg", (0, 0, 0), (0.62, 1.0, 7.2), wood, 0.12)
        leg.matrix_world = frame @ Matrix.Translation((side * 0.42, 0, 0.5)) @ lean @ Matrix.Translation((0, 0, 1.7))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.48, depth=1.3, vertices=48)
    spring = bpy.context.object
    spring.name = f"{name} steel spring"
    spring.data.materials.append(steel)
    spring.matrix_world = frame @ Matrix.Translation((0, 0, 1.4)) @ Matrix.Rotation(radians(90), 4, "X")


def assemble() -> None:
    """Hold the filled cup above its tape mark with the string taut to the lower cup."""
    d = dimensions()
    _check_routes(d)
    rise, span = _route(d, d["reach"])
    cup_material = material("Clear reusable plastic", (0.62, 0.89, 0.95), (1, 1, 1), 0, 0.12)
    clear_wall(cup_material)
    radius, height, wall, floor = (d[key] for key in ("cup_radius", "cup_height", "cup_wall", "cup_floor"))
    base = d["cup_base_radius"]
    profile = [
        (base + wall - 0.12, 0),
        (base + wall - 0.03, 0.07),
        (base + wall, 0.20),
        (radius + wall + 0.02, height - 0.16),
        (radius + wall, height),
        (radius, height),
        (radius - 0.035, height - 0.09),
        (base + 0.02, floor + 0.08),
        (base - 0.08, floor),
    ]
    source = _surface("Upper pouring cup", profile, cup_material)
    _surface("Lower catching cup", profile, cup_material)

    lip = Vector((-d["reach"], 0, height + rise))
    for angle in (d["pour_tilt"], d["tilt"]):
        turn = Matrix.Rotation(radians(angle), 4, "Y")
        source.matrix_world = Matrix.Translation(lip) @ turn @ Matrix.Translation((-radius - wall, 0, -height))
        bpy.context.view_layer.update()
        lowest = min((source.matrix_world @ v.co).z for v in source.data.vertices)
        if lowest <= height:
            raise ValueError("The upper cup must stay above the lower one")
        print(f"Upper cup at {angle:g} degrees: lowest point {lowest:.2f} cm above the tray")
    hold = source.matrix_world.copy()

    strand = d["string_diameter"] / 2
    rear = hold @ Vector((-radius + strand, 0, height))
    far = Vector((radius - strand, 0, height))
    marked = (rear - lip).length + (lip - far).length
    if not isclose(marked, d["string_between"], abs_tol=0.3):
        raise ValueError("The taut route departs from the marked length")
    if not isclose((lip - Vector((radius, 0, height))).length, span, abs_tol=0.001):
        raise ValueError("The slope departs from the free length of the string")
    lean = radius - _radius(d, height - d["string_tail"])
    cotton = material("Golden cotton thread", (0.95, 0.61, 0.22), (3, 38, 38), 0.01)
    over = lip + Vector((0.02, 0, strand + 0.02))
    route = (
        hold @ Vector((-radius + strand + lean, 0, height - d["string_tail"])),
        rear,
        over,
        far,
        Vector((radius - strand - lean, 0, height - d["string_tail"])),
    )
    _tube("Cotton thread", route, strand, cotton)

    wood = material("Beech wood", (0.80, 0.55, 0.30), (2, 2, 14), 0.01)
    steel = material("Steel spring", (0.62, 0.66, 0.70), (1, 1, 1), 0, 0.3)
    _peg("Lower peg", Matrix.Translation((radius, 0, height)), wood, steel)
    _peg("Upper peg", hold @ Matrix.Translation((-radius, 0, height)), wood, steel)

    water = material("Blue water", (0.014, 0.31, 0.67), (1, 1, 1), 0, 0.19)
    liquid(water, (0.10, 0.45, 0.90), ripple=0.02)
    _tilted_water(d, radians(d["tilt"]), water, "Water in the upper cup").matrix_world = hold

    tray = material("Apricot molded plastic spill tray", (0.87, 0.29, 0.12), (9, 9, 9), 0, 0.27)
    tape = material("Yellow paper tape", (0.98, 0.72, 0.16), (4, 4, 4), 0.004, 0.8)
    table = material("Deep teal worktop", (0.05, 0.24, 0.27), (10, 10, 10), 0.008, 0.76)
    width, depth = d["tray"]
    molded_basin(width - 1.6, depth - 1.6, 0.68, 0.40, 1.31, 2.1, tray).location = (-8, 0, -0.68)
    for x in (0, -d["reach"]):
        box("Tape mark", (x, 0, 0.02), (2, 2, 0.04), tape, 0)
    box("Table", (0, 0, -1.64), (310, 260, 2), table, 0.22)
    for point, power, size in [((-25, -19, 38), 13500, 25), ((11, 12, 36), 15000, 20)]:
        light(point, (-8, 0, 10), power, size)
