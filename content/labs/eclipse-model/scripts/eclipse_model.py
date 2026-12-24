"""Build the three-position tabletop solar eclipse model.

Purpose: Give the illustrator a realistic view of the apparatus and check the printed setup dimensions and clearances.
Scope: Use centimetres from out/geometry.json. The light source illustrates one broad-beam torch. The centre ray is an
    ideal geometric guide to where the shadow lands on the fixed ball, independent of edge softness or contrast.
Usage: Run make model eclipse-model or make render eclipse-model from the repository root.
Outputs: Populate the Blender studio with the ball, torch and movable clay Moon and report contact and alignment.
Failure: Raise ValueError before saving if a support misses its part, gaps differ from the card or a trial misses Earth.
Used by: tools/studio.py in an isolated copy of the experiment directory.
"""

from math import degrees, isclose, pi, radians, sqrt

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


def _limits(obj, axis):
    """Measure a mesh along a world axis with its transforms applied."""
    coords = [(obj.matrix_world @ vertex.co)[axis] for vertex in obj.data.vertices]
    return min(coords), max(coords)


def _torch(d, front, height):
    """Seat a recognisable horizontal torch on two flat books and add its wide beam."""
    yellow = material("Yellow housing", (0.95, 0.50, 0.06), (14, 14, 14), 0.007, 0.32)
    rubber = material("Teal head", (0.05, 0.42, 0.37), (18, 18, 18), 0.012, 0.68)
    red = material("Red switch", (0.75, 0.05, 0.04), (18, 18, 18), 0.004, 0.4)
    glass = material("Pale lens", (1, 0.87, 0.56), (4, 4, 4), 0, 0.24)
    cloth = material("Teal bookcloth", (0.022, 0.28, 0.29), (14, 18, 16), 0.02)
    paper = material("Page edges", (0.77, 0.71, 0.57), (0.5, 0.5, 22), 0.02)
    r = d["torch_radius"]
    head = d["torch_head_radius"]
    length = d["torch_length"]
    support = height - r
    x = front - 4.5 - 4.35
    for h in (support / 4, 3 * support / 4):
        box("Pages", (x, 0, h), (8.3, 11.6, support / 2 - 0.4), paper, 0.10)
        box("Spine", (x, 5.86, h), (8.5, 0.28, support / 2 - 0.15), cloth, 0.07)
        for z in (h - support / 4 + 0.1, h + support / 4 - 0.1):
            top = box("Cover", (x, 0, z), (8.7, 12, 0.2), cloth, 0.07)
    body = box("Torch body", (front - 3.2 - (length - 3.2) / 2, 0, height), (length - 3.2, 2 * r, 2 * r), yellow, 0.7)
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=r, radius2=head, depth=2.4, location=(front - 2, 0, height), rotation=(0, pi / 2, 0)
    )
    bpy.context.object.name = "Flared head"
    bpy.context.object.data.materials.append(rubber)
    box("Switch", (front - 5.4, 0, height + r + 0.05), (1.6, 0.85, 0.28), red, 0.12)
    _cylinder("Front rim", (front - 0.45, 0, height), 0.70, head, rubber, horizontal=True)
    lens = _cylinder("Lens", (front - 0.10, 0, height), 0.20, head * 0.83, glass, horizontal=True)

    bpy.ops.object.light_add(type="SPOT", location=(front + 0.04, 0, height), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object.data
    lamp.energy = 48000
    lamp.color = (1, 0.86, 0.65)
    lamp.spot_size = radians(64)
    lamp.spot_blend = 0.50
    lamp.shadow_soft_size = 0.32
    return lens, body, top


def _check_fit(d, earth, ring, moon, stem, stand, sheet, lens, torch, book):
    """Measure supports and trace a centre ray to the near side of the Earth mesh."""

    def check(label, actual, expected):
        """Allow for Blender mesh coordinates stored at single precision."""
        if not isclose(actual, expected, abs_tol=0.0001):
            raise ValueError(f"{label}: measured {actual:.4f} cm, expected {expected:.4f} cm")

    bpy.context.view_layer.update()
    near, far = _limits(earth, 0)
    moon_near, moon_far = _limits(moon, 0)
    lens_front = _limits(lens, 0)[1]
    check("Earth diameter", far - near, d["earth_diameter"])
    check("Moon diameter", moon_far - moon_near, d["moon_diameter"])
    check("Lens gap", near - lens_front, d["lens_gap"])
    check("Paper reaches the clay ring", _limits(sheet, 0)[1], _limits(ring, 0)[0])
    check("Moon over the middle of the paper", (moon_near + moon_far) / 2, sum(_limits(sheet, 0)) / 2)
    check("Straw length", _limits(stem, 2)[1] - _limits(stem, 2)[0], d["straw_length"])
    check("Book contact", _limits(torch, 2)[0], _limits(book, 2)[1])
    check("Earth ring on table", _limits(ring, 2)[0], 0)
    check("Moon base on paper", _limits(stand, 2)[0], _limits(sheet, 2)[1])
    nearest_ring_point = min((ring.matrix_world @ v.co - earth.location).length for v in ring.data.vertices)
    if abs(nearest_ring_point - d["earth_diameter"] / 2) > 0.002:
        raise ValueError("Earth must touch the clay ring")
    stem_bottom, stem_top = _limits(stem, 2)
    if not (_limits(stand, 2)[0] <= stem_bottom < _limits(stand, 2)[1] < _limits(moon, 2)[0] < stem_top):
        raise ValueError("Straw must insert into the clay base and the Moon")

    source = Vector((lens_front, 0, lens.location.z))
    check("Lens height", source.z, earth.location.z)
    check("Moon height", moon.location.z, earth.location.z)
    print(f"Earth {far - near:.2f} cm, Moon {moon_far - moon_near:.2f} cm, lens gap {near - lens_front:.2f} cm")
    print(f"Moon centre {near - moon.location.x:.2f} cm from nearest edge, all centres {source.z:.2f} cm high")
    inverse = earth.matrix_world.inverted()
    intercepts = []
    for mark, offset in zip("ABC", d["moon_positions"], strict=True):
        stand.location.y = stem.location.y = moon.location.y = offset
        bpy.context.view_layer.update()
        for axis in (0, 1):
            stand_min, stand_max = _limits(stand, axis)
            paper_min, paper_max = _limits(sheet, axis)
            if not paper_min < stand_min < stand_max < paper_max:
                raise ValueError(f"The Moon stand does not fit on the paper at {mark}")
        if not lens_front < moon_near < moon_far < near:
            raise ValueError(f"The Moon must clear the torch and Earth at {mark}")
        ray = moon.location - source
        if degrees(ray.angle(Vector((1, 0, 0)))) >= 16:
            raise ValueError(f"The Moon should stay in the bright middle of the beam at {mark}")
        hit, location, _, _ = earth.ray_cast(inverse @ source, ray)
        if not hit:
            raise ValueError(f"The Moon centre ray misses Earth at {mark}")
        point = earth.matrix_world @ location
        intercepts.append(point.y)
        print(f"Mark {mark} at {offset:+g} cm: centre ray reaches Earth at {point.y:+.2f} cm across the beam")
    if not intercepts[0] < -4 < intercepts[1] < 4 < intercepts[2]:
        raise ValueError("The three positions must illuminate three distinct landing areas")
    if (
        moon_near - d["closer_to_torch"] <= lens_front
        or moon.location.x - d["closer_to_torch"] - d["base_radius"] <= _limits(sheet, 0)[0]
    ):
        raise ValueError("The Moon moved nearer the torch must stay on the paper and clear the lens")
    inner = Vector((moon.location.x, d["opening_position"] + d["moon_diameter"] / 2, moon.location.z))
    if earth.ray_cast(inverse @ source, inner - source)[0]:
        raise ValueError("In the opening the Moon must wait beside the light that reaches Earth")
    stand.location.y = stem.location.y = moon.location.y = d["opening_position"]
    bpy.context.view_layer.update()
    if not _limits(sheet, 1)[0] < _limits(stand, 1)[0]:
        raise ValueError("The waiting Moon must stand on the paper")


def assemble() -> None:
    """Place the torch, Earth and the sliding Moon in the indoor tabletop scene."""
    d = dimensions()
    r = d["earth_diameter"] / 2
    ring_major, ring_minor = d["earth_ring_major"], d["earth_ring_minor"]
    height = ring_minor + sqrt((r + ring_minor) ** 2 - ring_major**2)
    earth = _ball(
        "Pale blue Earth ball",
        (0, 0, height),
        r,
        material("Blue foam", (0.24, 0.59, 0.79), (15, 15, 15), 0.028),
    )
    clay = material("Brown modelling clay", (0.55, 0.25, 0.10), (9, 9, 9), 0.025)
    bpy.ops.mesh.primitive_torus_add(
        major_segments=96,
        minor_segments=96,
        location=(0, 0, ring_minor),
        major_radius=ring_major,
        minor_radius=ring_minor,
    )
    ring = bpy.context.object
    ring.name = "Clay ring"
    ring.data.materials.append(clay)
    bpy.ops.object.shade_smooth()

    moon_radius = d["moon_diameter"] / 2
    paper_depth, paper_width = d["paper"]
    moon_x = -ring_major - ring_minor - paper_depth / 2
    sheet = box(
        "Paper track",
        (moon_x, 0, 0.01),
        (paper_depth, paper_width, 0.02),
        material("Ivory paper", (0.88, 0.85, 0.77), (12, 12, 12), 0.01),
        0,
    )
    ink = material("Pencil marks", (0.08, 0.09, 0.09), (13, 13, 13), 0.002)
    box("Long fold", (moon_x, 0, 0.021), (0.035, paper_width, 0.002), ink, 0)
    for offset in d["moon_positions"]:
        box("Position line", (moon_x, offset, 0.021), (paper_depth - 0.4, 0.09, 0.002), ink, 0)
    base_height = d["base_height"]
    stand = _cylinder("Sliding clay base", (moon_x, 0, 0.02 + base_height / 2), base_height, d["base_radius"], clay)
    bevel = stand.modifiers.new("Rounded clay", "BEVEL")
    bevel.width = 0.22
    bevel.segments = 4
    bottom, top = 0.02, 0.02 + d["straw_length"]
    straw = material("Paper straw", (0.30, 0.66, 0.60), (14, 14, 14), 0.013)
    stem = _cylinder("Paper straw", (moon_x, 0, (bottom + top) / 2), top - bottom, d["straw_radius"], straw)
    moon_clay = material("Grey modelling clay", (0.50, 0.48, 0.45), (8, 8, 8), 0.04)
    moon = _ball("Clay Moon", (moon_x, 0, height), moon_radius, moon_clay)
    lens, torch, book = _torch(d, -r - d["lens_gap"], height)
    _check_fit(d, earth, ring, moon, stem, stand, sheet, lens, torch, book)

    wood = material("Wooden tabletop", (0.44, 0.27, 0.15), (0.7, 5, 8), 0.025, 0.8)
    box("Table", (0, 0, -1), (250, 220, 2), wood, 0.10)
    light((-26, -32, 38), (-20, 0, 5), 3300, 24)
    light((2, 24, 24), (-10, 0, 7), 1700, 18)
