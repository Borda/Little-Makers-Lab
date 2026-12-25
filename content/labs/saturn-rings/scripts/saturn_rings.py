"""Assemble Saturn on its skewer in an open box and measure the projected ring.

Purpose: Model the foil ball, card ring, taped skewer and slotted box shown on the Saturn observation card.
Scope: Dimensions supplied through the shared studio use centimetres. The ring turns with the skewer. The trial
    projections assume parallel sight lines at the height of the skewer. Friction in the slits, the roundness of a
    hand-made ball and the hold of the tape are not simulated.
Usage: Run make model saturn-rings from the repository root to verify fit and save the studio scene.
Outputs: Add the ring, coloured bands, planet, skewer, clay ends and box to the shared Blender scene and report
    the clearances and visible envelope at three angles.
Failure: Raise an error before publishing a scene when the ring touches the box or table, fails to fit the ball
    or does not match the card, tape, foil and skewer dimensions.
Used by: The saturn-rings card's model and rendered opening.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _annulus(
    name: str, inner: float, outer: float, z: float, frame: Matrix, finish: bpy.types.Material
) -> bpy.types.Object:
    """Create one flat measured annulus with cardinal points on its boundaries."""
    segments = 96
    directions = [(cos(2 * pi * index / segments), sin(2 * pi * index / segments)) for index in range(segments)]
    vertices = [(radius * x, radius * y, z) for radius in (inner, outer) for x, y in directions]
    faces = [(i, i + segments, (i + 1) % segments + segments, (i + 1) % segments) for i in range(segments)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.matrix_world = frame
    shape.data.materials.append(finish)
    return shape


def _rod(name: str, x: float, y: float, z: float, d: dict, finish: bpy.types.Material) -> None:
    """Lay the skewer across the box."""
    size = d["skewer"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=size["diameter"] / 2, depth=size["length"], location=(x, y, z), rotation=(0, pi / 2, 0)
    )
    rod = bpy.context.object
    rod.name = name
    rod.data.materials.append(finish)


def _ball(name: str, radius: float, centre: tuple, finish: bpy.types.Material, crease: float = 0) -> bpy.types.Object:
    """Shape the planet or one clay end, with shallow dents where a hand pressed it."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=96, ring_count=48, location=centre)
    shape = bpy.context.object
    shape.name = name
    shape.data.materials.append(finish)
    for face in shape.data.polygons:
        face.use_smooth = True
    if crease:
        dents = bpy.data.textures.new("Pressed dents", "CLOUDS")
        dents.noise_scale = 1.1
        change = shape.modifiers.new("Pressed dents", "DISPLACE")
        change.texture = dents
        change.strength = crease
        # The dents only go inwards, so the checked radius stays the largest one.
        change.mid_level = 1
    return shape


def _stage(d: dict, finish: bpy.types.Material) -> None:
    """Stand the box on the table and cut a level slit into the near edge of each side wall."""
    width, depth, height = d["box"]
    wall, slit = d["wall"], d["slit"]
    near = -slit["length"]
    middle = near + depth / 2
    box("Box base", (0, middle, wall / 2), (width, depth, wall), finish, 0.02)
    box("Box top", (0, middle, height - wall / 2), (width, depth, wall), finish, 0.02)
    box("Box far wall", (0, near + depth - wall / 2, height / 2), (width, wall, height - 2 * wall), finish, 0.02)
    gap = d["skewer"]["diameter"]
    for side in (-1, 1):
        x = side * (width - wall) / 2
        low, high = slit["height"] - gap / 2, slit["height"] + gap / 2
        inner = depth - wall
        for name, bottom, top in (("lower", wall, low), ("upper", high, height - wall)):
            centre = (x, near + inner / 2, (bottom + top) / 2)
            box(f"Box side, {name} part", centre, (wall, inner, top - bottom), finish, 0.01)
        rest = inner - slit["length"] - gap / 2
        box(
            "Box side behind the slit",
            (x, near + inner - rest / 2, slit["height"]),
            (wall, rest, gap + 0.02),
            finish,
            0,
        )


def _sweep(d: dict, points: list, lift: float) -> tuple[float, float, float, float]:
    """Turn the ring from upright to level and return its least room below, above, behind and beside it."""
    width, depth, height = d["box"]
    below = above = behind = float("inf")
    for degrees in range(0, 91, 5):
        turn = Matrix.Rotation(radians(degrees), 4, "X") @ Matrix.Translation(Vector((0, 0, lift)))
        placed = [turn @ point for point in points]
        below = min(below, d["slit"]["height"] + min(point.z for point in placed) - d["wall"])
        above = min(above, height - d["wall"] - d["slit"]["height"] - max(point.z for point in placed))
        behind = min(behind, depth - d["slit"]["length"] - d["wall"] - max(point.y for point in placed))
    beside = width / 2 - d["wall"] - max(point.x for point in points)
    return below, above, behind, beside


def _check_fit(d: dict, clearance: float, diameter: float) -> None:
    """Compare the cut parts with the stock and the room in the box."""
    card_x, card_y, _ = d["card"]
    ball_radius, outer = d["ball_diameter"] / 2, d["ring_outer"] / 2
    if not (0 < clearance < 0.2 and diameter < min(card_x, card_y) and d["tape_length"] < outer - d["ring_inner"] / 2):
        raise ValueError(f"Ring must fit the stock and pass over the ball; radial clearance {clearance:g} cm")
    around, along = d["foil"]
    if around < 2 * pi * ball_radius or along < pi * ball_radius:
        raise ValueError("The foil does not cover the ball from skewer to skewer")
    outside = d["skewer"]["length"] / 2 - d["skewer"]["clay"] / 2 - d["box"][0] / 2
    if outside < 1:
        raise ValueError(f"Only {outside:g} cm of skewer is left to hold beside the box")
    print(f"Skewer to hold beside each wall: {outside:.2f} cm")


def assemble() -> None:
    """Measure the ring fit around the ball and check its appearance as it tilts."""
    d = dimensions()
    ball_radius = d["ball_diameter"] / 2
    inner, outer = d["ring_inner"] / 2, d["ring_outer"] / 2
    thickness = d["card"][2]
    z = d["slit"]["height"]
    grain = (25, 25, 21)
    back = material("Dark teal worktop", (0.055, 0.20, 0.22), (7, 7, 7), 0.017)
    foil = material("Kitchen foil", (0.80, 0.82, 0.84), (3, 3, 3), 0.03)
    card = material("Warm lavender card", (0.70, 0.59, 0.79), grain, 0.015)
    shade = material("Purple pencil", (0.29, 0.19, 0.45), grain, 0.01)
    pale = material("Cream pencil", (0.89, 0.82, 0.69), grain, 0.01)
    kraft = material("Kraft cardboard", (0.62, 0.42, 0.24), (9, 9, 9), 0.01)
    bamboo = material("Bamboo skewer", (0.80, 0.60, 0.36), (12, 12, 12), 0.004)
    clay = material("Red modelling clay", (0.80, 0.16, 0.10), (8, 8, 8), 0.01)
    box("Table", (0, 0, -0.5), (110, 100, 1), back, 0.1)
    _stage(d, kraft)
    _rod("Skewer", 0, 0, z, d, bamboo)
    for side in (-1, 1):
        _ball("Clay end", d["skewer"]["clay"] / 2, (side * d["skewer"]["length"] / 2, 0, z), clay)
    ball = _ball("Foil planet", ball_radius, (0, 0, z), foil, 0.12)

    # The ring lies on the skewer, so its plane passes just beside the axis.
    lift = (d["skewer"]["diameter"] + thickness) / 2
    turn = Matrix.Translation(Vector((0, 0, z))) @ Matrix.Rotation(radians(d["rest_angle"]), 4, "X")
    frame = turn @ Matrix.Translation(Vector((0, 0, lift)))
    ring = _annulus("Cut card ring", inner, outer, 0, frame, card)
    solid = ring.modifiers.new("Card thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    for low, high, ink in [(3.3, 3.58, pale), (4.22, 4.65, shade), (5.18, 5.79, pale), (6.2, 6.58, shade)]:
        _annulus("Pencil stripe", low, high, thickness / 2 + 0.002, frame, ink)

    radial_lengths = [vertex.co.length for vertex in ring.data.vertices]
    opening, diameter = 2 * min(radial_lengths), 2 * max(radial_lengths)
    clearance = (opening - 2 * max(vertex.co.length for vertex in ball.data.vertices)) / 2
    if not isclose(opening, d["ring_inner"], abs_tol=0.00001) or not isclose(
        diameter, d["ring_outer"], abs_tol=0.00001
    ):
        raise ValueError(f"Unexpected measured ring size: {opening:g} / {diameter:g} cm")
    _check_fit(d, clearance, diameter)
    finished = ring.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [vertex.co.copy() for vertex in finished.data.vertices]
    room = below, above, behind, beside = _sweep(d, points, lift)
    if min(room) <= 0:
        raise ValueError(f"The turning ring touches the box: {below:g}, {above:g}, {behind:g}, {beside:g} cm")
    for degrees in d["view_angles"]:
        projection = Matrix.Rotation(radians(90 - degrees), 4, "X")
        ordinates = [(projection @ point).y for point in points]
        span = max(ordinates) - min(ordinates)
        ideal = diameter * sin(radians(degrees)) + thickness * cos(radians(degrees))
        if not isclose(span, ideal, abs_tol=0.00001):
            raise ValueError(f"Projected ring at {degrees:g} degrees measures {span:g} cm, expected {ideal:g} cm")
        print(f"Ring opening {opening:.2f} cm, clearance {clearance:.2f} cm, height from {degrees:g}°: {span:.2f} cm")
    print(
        f"Room for the turning ring: {below:.2f} cm below, {above:.2f} cm above, {behind:.2f} cm behind, {beside:.2f} cm beside"
    )
    light((-12, -24, 26), (0, 0, z), 7000, 15)
    light((14, -16, 18), (0, 0, z), 3200, 12)
