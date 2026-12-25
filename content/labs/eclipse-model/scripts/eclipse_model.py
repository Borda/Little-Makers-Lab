"""Build the tabletop solar eclipse stage in a shoebox lid.

Purpose: Give the illustrator a realistic view of the apparatus and check the printed setup dimensions and clearances.
Scope: Use centimetres from out/geometry.json. The light source illustrates one broad-beam torch. The centre ray is an
    ideal geometric guide to where the shadow lands on the fixed ball, independent of edge softness or contrast.
Usage: Run make model eclipse-model or make render eclipse-model from the repository root.
Outputs: Populate the Blender studio with the lid, ball, torch and sliding Moon and report contact and the light paths.
Failure: Raise ValueError before saving if a part misses its support, a gap differs from the card or light is blocked.
Used by: tools/studio.py in an isolated copy of the experiment directory.
"""

from math import isclose, pi, radians, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, depth, radius, finish, *, horizontal=False):
    """Add a round part with its axis vertical or along the light beam."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64,
        radius=radius,
        depth=depth,
        location=location,
        rotation=(0, pi / 2, 0) if horizontal else (0, 0, 0),
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _ball(name, location, radius, finish):
    """Build a smooth sphere with vertices at the four equatorial limits."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=radius, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bpy.ops.object.shade_smooth()
    return obj


def _sheet(name, points, faces, thickness, finish):
    """Build bent card from its outer surface and give it an inward thickness."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    solid = obj.modifiers.new("Card", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    return obj


def _limits(obj, axis):
    """Measure a mesh along a world axis with its transforms applied."""
    coords = [(obj.matrix_world @ vertex.co)[axis] for vertex in obj.data.vertices]
    return min(coords), max(coords)


def _check(label, actual, expected):
    """Allow for Blender mesh coordinates stored at single precision."""
    if not isclose(actual, expected, abs_tol=0.0001):
        raise ValueError(f"{label}: measured {actual:.4f} cm, expected {expected:.4f} cm")


def _torch(d, front, height, card):
    """Lay a torch on the upturned shoebox with its head over the edge and add its wide beam."""
    yellow = material("Yellow housing", (0.95, 0.50, 0.06), (14, 14, 14), 0.007, 0.32)
    rubber = material("Teal head", (0.05, 0.42, 0.37), (18, 18, 18), 0.012, 0.68)
    red = material("Red switch", (0.75, 0.05, 0.04), (18, 18, 18), 0.004, 0.4)
    glass = material("Pale lens", (1, 0.87, 0.56), (4, 4, 4), 0, 0.24)
    r = d["torch_radius"]
    head = d["torch_head_radius"]
    length = d["torch_length"]
    deep, wide, _ = d["lid"]
    stand = box(
        "Upturned shoebox",
        (front - 3.3 - deep / 2, 0, d["box_height"] / 2),
        (deep, wide, d["box_height"]),
        card,
        0.12,
    )
    body = box("Torch body", (front - 3.2 - (length - 3.2) / 2, 0, height), (length - 3.2, 2 * r, 2 * r), yellow, 0.7)
    tape = material("Masking tape", (0.93, 0.80, 0.42), (12, 12, 12), 0.01)
    box("Tape over the torch", (front - 7.4, 0, height + r + 0.02), (1.8, 2 * r + 0.1, 0.05), tape, 0)
    for side in (-1, 1):
        box("Tape side", (front - 7.4, side * (r + 0.04), height), (1.8, 0.05, 2 * r), tape, 0)
        box("Tape end", (front - 7.4, side * (r + 1.5), d["box_height"] + 0.02), (1.8, 3, 0.04), tape, 0)
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=r, radius2=head, depth=2.4, location=(front - 2, 0, height), rotation=(0, pi / 2, 0)
    )
    bpy.context.object.name = "Flared head"
    bpy.context.object.data.materials.append(rubber)
    box("Switch", (front - 5.0, 0, height + r + 0.05), (1.6, 0.85, 0.28), red, 0.12)
    _cylinder("Front rim", (front - 0.45, 0, height), 0.70, head, rubber, horizontal=True)
    lens = _cylinder("Lens", (front - 0.10, 0, height), 0.20, head * 0.83, glass, horizontal=True)

    bpy.ops.object.light_add(type="SPOT", location=(front + 0.04, 0, height), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object.data
    lamp.energy = 48000
    lamp.color = (1, 0.86, 0.65)
    lamp.spot_size = radians(64)
    lamp.spot_blend = 0.50
    lamp.shadow_soft_size = 0.32
    return lens, body, stand


def _lid(d, wall_x, finish):
    """Lay the shoebox lid open side up with its long rim nearest the torch at wall_x."""
    deep, wide, rim = d["lid"]
    t = d["board"]
    middle = wall_x + deep / 2
    return [
        box("Lid floor", (middle, 0, t / 2), (deep + 2 * t, wide + 2 * t, t), finish, 0),
        box("Lid rim at the torch", (wall_x - t / 2, 0, t + rim / 2), (t, wide + 2 * t, rim), finish, 0),
        box("Lid rim at Earth", (wall_x + deep + t / 2, 0, t + rim / 2), (t, wide + 2 * t, rim), finish, 0),
        box("Lid end", (middle, -(wide + t) / 2, t + rim / 2), (deep, t, rim), finish, 0),
        box("Lid end", (middle, (wide + t) / 2, t + rim / 2), (deep, t, rim), finish, 0),
    ]


def _moon(d, x, floor, height):
    """Join the folded foot, its clay weight, the skewer and the clay Moon so that they slide as one."""
    side = d["foot_side"]
    ridge = side * sqrt(3) / 2
    half = d["foot_strip"][1] / 2
    corners = [(-side / 2, 0), (0, ridge), (side / 2, 0)]
    points = [(x + a, y, floor + 0.03 + b) for y in (-half, half) for a, b in corners]
    kraft = material("Kraft cardboard", (0.62, 0.44, 0.26), (9, 9, 9), 0.012)
    foot = _sheet("Folded Moon foot", points, [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 0.06, kraft)
    clay = material("Brown modelling clay", (0.55, 0.25, 0.10), (9, 9, 9), 0.025)
    weight = box("Clay weight", (x, 0, floor + 0.81), (3.2, 5, 1.5), clay, 0.35)
    wood = material("Wooden skewer", (0.78, 0.60, 0.36), (1, 1, 12), 0.01)
    length = d["skewer_length"]
    skewer = _cylinder("Skewer", (x, 0, floor + length / 2), length, d["skewer_radius"], wood)
    moon = _ball(
        "Clay Moon",
        (x, 0, height),
        d["moon_diameter"] / 2,
        material("Grey modelling clay", (0.50, 0.48, 0.45), (8, 8, 8), 0.04),
    )
    ink = material("Pencil marks", (0.08, 0.09, 0.09), (13, 13, 13), 0.002)
    lines = []
    for way in (-1, 1):
        a = Vector((x + way * (side / 2 + 0.05), 0, floor + 0.06))
        b = Vector((x + way * 0.05, 0, floor + 0.06 + ridge))
        line = box("Middle line of the foot", tuple((a + b) / 2), (0.02, 0.10, (b - a).length), ink, 0)
        line.rotation_euler = (0, -way * radians(30), 0)
        lines.append(line)
    return foot, weight, skewer, moon, lines


def _slide(parts, offset):
    """Move the whole Moon along the rim.

    Every part starts at line B.
    """
    foot, *others = parts
    foot.location.y = offset
    for obj in others:
        obj.location.y = offset
    bpy.context.view_layer.update()


def _first(parts, source, target):
    """Return the name and the place of the first part that a ray from source towards target meets."""
    graph = bpy.context.evaluated_depsgraph_get()
    met = []
    for obj in parts:
        inverse = obj.matrix_world.inverted()
        start = inverse @ source
        hit, place, _, _ = obj.ray_cast(start, inverse @ target - start, depsgraph=graph)
        if hit:
            place = obj.matrix_world @ place
            met.append(((place - source).length, obj.name, place))
    return min(met)[1:] if met else (None, None)


def _landing(moon_x, offset, lens_x, radius):
    """Return where the centre ray past the Moon meets the ball across the beam, or None for a miss."""
    dx, dy = moon_x - lens_x, offset
    a = dx * dx + dy * dy
    b = lens_x * dx
    rest = b * b - a * (lens_x * lens_x - radius * radius)
    return None if rest < 0 else dy * (-b - sqrt(rest)) / a


def _check_fit(d, stage, earth, hoop, moving, sheet, lens, torch, stand):
    """Measure supports, contacts and clearances of the parts at line B."""
    foot, weight, skewer, moon, _ = moving
    bpy.context.view_layer.update()
    floor, rim, far_rim = stage[0], stage[1], stage[2]
    ground = _limits(floor, 2)[1]
    near, far = _limits(earth, 0)
    lens_front = _limits(lens, 0)[1]
    _check("Earth diameter", far - near, d["earth_diameter"])
    _check("Lens gap", near - lens_front, d["lens_gap"])
    _check("Hoop on the lid", _limits(hoop, 2)[0], ground)
    _check("Hoop at the far rim", _limits(hoop, 0)[1], _limits(far_rim, 0)[0])
    top = _limits(hoop, 2)[1]
    _check("Earth on the hoop", sqrt((top - earth.location.z) ** 2 + (d["hoop_diameter"] / 2) ** 2), 9)
    _check("Paper along the torch rim", _limits(sheet, 0)[0], _limits(rim, 0)[1])
    _check("Foot against the torch rim", _limits(foot, 0)[0], _limits(rim, 0)[1])
    _check("Skewer on the paper", _limits(skewer, 2)[0], _limits(sheet, 2)[1])
    _check("Torch on the box", _limits(torch, 2)[0], _limits(stand, 2)[1])
    _check("Moon level with the lens", moon.location.z, lens.location.z)
    if _limits(sheet, 0)[1] >= _limits(hoop, 0)[0]:
        raise ValueError("The hoop must stand beside the paper")
    if _limits(sheet, 1)[1] >= d["lid"][1] / 2:
        raise ValueError("The folded paper must fit into the lid")
    height = _limits(far_rim, 2)[1] - earth.location.z
    if sqrt(max(0, 81 - height**2)) + 0.3 >= d["hoop_diameter"] / 2:
        raise ValueError("The ball must clear the rim behind it")
    ridge = _limits(foot, 2)[1]
    low, high = _limits(skewer, 2)
    if not low < _limits(weight, 2)[1] < ridge < _limits(moon, 2)[0] < moon.location.z < high < _limits(moon, 2)[1]:
        raise ValueError("The skewer must pass base, clay and ridge and end inside the Moon")
    strip = 3 * d["foot_side"] + 2
    _check("Foot strip", strip, d["foot_strip"][0])
    if not 2 <= d["hoop_strip"][0] - pi * d["hoop_diameter"] <= 4:
        raise ValueError("The hoop strip needs an overlap of 2 to 4 cm")
    print(f"Earth centre {earth.location.z:.2f} cm, lens and Moon {lens.location.z:.2f} cm above the table")
    print(
        f"Moon centre {near - moon.location.x:.2f} cm from the nearest edge of Earth, bearings {ridge - low:.2f} cm apart"
    )


def _check_light(d, blockers, earth, moving, lens):
    """Follow the light at every setting and over the whole range of shoeboxes."""
    foot, _, skewer, moon, _ = moving
    source = Vector((_limits(lens, 0)[1] + 0.05, 0, lens.location.z))
    parts = [*blockers, earth, foot, skewer, moon]
    radius = d["earth_diameter"] / 2
    seat = source.z - earth.location.z
    band = sqrt(radius**2 - seat**2)

    def reach(y):
        """Return a point of the lit side of Earth at the height of the lens."""
        return Vector((-sqrt(band**2 - y * y), y, source.z))

    landed = []
    for mark, offset in zip("ABC", d["moon_positions"], strict=True):
        _slide((foot, *moving[1:4], *moving[4]), offset)
        if _first(parts, source, moon.location)[0] != moon.name:
            raise ValueError(f"Something stands between the torch and the Moon at {mark}")
        name, place = _first([p for p in parts if p not in (moon, skewer)], source, moon.location)
        if name != earth.name:
            raise ValueError(f"The shadow of the Moon at {mark} must land on Earth, not on {name}")
        landed.append(place.y)
        covered = [reach(y).y for y in range(-6, 7) if _first(parts, source, reach(y))[0] != earth.name]
        print(f"Mark {mark} at {offset:+g} cm: shadow centre {place.y:+.2f} cm, shaded places {covered}")
    if not landed[0] > 4 > landed[1] > -4 > landed[2]:
        raise ValueError("The three positions must shade three distinct areas")

    # The foot stands outside the rim on line B for the bonus question.
    deep = moon.location.x - d["foot_side"] - d["board"]
    _slide((foot, *moving[1:4], *moving[4]), 0)
    old = d["moon_diameter"] * d["lens_gap"] / (moon.location.x - source.x)
    new = d["moon_diameter"] * d["lens_gap"] / (deep - source.x)
    if deep - d["foot_side"] / 2 <= source.x or new < 1.2 * old:
        raise ValueError("Outside the rim the Moon must clear the torch and cast a clearly wider shadow")
    print(f"Shadow at the front of Earth: {old:.1f} cm wide inside the rim, {new:.1f} cm wide outside it")

    _slide((foot, *moving[1:4], *moving[4]), d["opening_position"])
    for y in range(-6, 7):
        for height in (-1.5, 0, 1.5):
            aim = reach(y) + Vector((0, 0, height))
            aim = earth.location + (aim - earth.location).normalized() * radius
            name = _first(parts, source, aim)[0]
            if name != earth.name:
                raise ValueError(f"In the opening {name} shades Earth at {y} cm")
    if _limits(foot, 1)[0] <= -d["lid"][1] / 2:
        raise ValueError("The waiting Moon must stand inside the lid")

    for lid in d["lid_depths"]:
        x = d["hoop_diameter"] / 2 - lid + d["foot_side"] / 2
        spots = [_landing(x, offset, source.x, radius) for offset in d["moon_positions"]]
        if None in spots or -radius - x - d["moon_diameter"] / 2 < 1:
            raise ValueError(f"A lid {lid} cm deep does not leave a shadow or a gap")
        print(f"Lid {lid} cm deep: shadow centres {', '.join(f'{spot:+.2f}' for spot in spots)} cm")
    for tall in d["box_heights"]:
        level = tall + d["torch_radius"]
        if abs(level - earth.location.z) > 3 or d["skewer_length"] + d["board"] < level - 1.2:
            raise ValueError(f"A box {tall} cm high puts the light off Earth or the Moon off its skewer")


def assemble() -> None:
    """Place the torch box, Earth and the sliding Moon in the indoor tabletop scene."""
    d = dimensions()
    r = d["earth_diameter"] / 2
    ring = d["hoop_diameter"] / 2
    ground = d["board"]
    card = material("Teal cardboard", (0.05, 0.36, 0.40), (9, 9, 9), 0.012)
    wall_x = ring - d["lid"][0]
    stage = _lid(d, wall_x, card)

    depth, width = d["paper"]
    white = material("Ivory paper", (0.88, 0.85, 0.77), (12, 12, 12), 0.01)
    sheet = box("Paper strip", (wall_x + depth / 2, 0, ground + 0.01), (depth, width, 0.02), white, 0)
    ink = material("Pencil marks", (0.08, 0.09, 0.09), (13, 13, 13), 0.002)
    for offset in d["moon_positions"]:
        box("Position line", (wall_x + depth / 2, offset, ground + 0.021), (depth - 0.2, 0.12, 0.002), ink, 0)

    count = 96
    kraft = material("Kraft cardboard", (0.62, 0.44, 0.26), (9, 9, 9), 0.012)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=count,
        radius=ring,
        depth=d["hoop_height"],
        end_fill_type="NOTHING",
        location=(0, 0, ground + d["hoop_height"] / 2),
    )
    hoop = bpy.context.object
    hoop.name = "Card hoop"
    hoop.data.materials.append(kraft)
    solid = hoop.modifiers.new("Card", "SOLIDIFY")
    solid.thickness = 0.06
    solid.offset = -1
    height = ground + d["hoop_height"] + sqrt(r**2 - ring**2)
    earth = _ball(
        "Pale blue Earth ball",
        (0, 0, height),
        r,
        material("Blue foam", (0.24, 0.59, 0.79), (15, 15, 15), 0.028),
    )
    level = d["box_height"] + d["torch_radius"]
    lens, torch, stand = _torch(d, -r - d["lens_gap"], level, card)
    moving = _moon(d, wall_x + d["foot_side"] / 2, ground + 0.02, level)
    _check_fit(d, stage, earth, hoop, moving, sheet, lens, torch, stand)
    _check_light(d, [*stage, hoop], earth, moving, lens)

    wood = material("Wooden tabletop", (0.44, 0.27, 0.15), (0.7, 5, 8), 0.025, 0.8)
    box("Table", (0, 0, -1), (250, 220, 2), wood, 0.10)
    light((-26, -32, 38), (-20, 0, 5), 3300, 24)
    light((2, 24, 24), (-10, 0, 7), 1700, 18)
