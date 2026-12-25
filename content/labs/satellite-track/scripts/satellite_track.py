"""Build the polar-pass model and check the fixed crossing at each turn.

Purpose: Model the paper globe on its skewer, the upturned box and the card orbit with its sliding satellite.
Scope: Use centimetres from dimensions.yaml. Represent the Earth turn as four discrete orientations around the skewer.
    The orbit is a half circle on two straight legs. The real strip bends into a similar free curve.
Usage: Run make model satellite-track from the repository root to verify fit.
Outputs: Save a Blender scene of the first pass and print the clearances, strip lengths and four crossing sites.
Failure: Raise if the globe touches the orbit, a strip or the skewer is too short, the covered tip reaches the table or
    the expected equatorial sites do not rotate through the fixed arrow.
Used by: The geometry stamp and opening images in the satellite-track lab.
"""

from itertools import pairwise
from math import cos, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

GRAIN = (19, 19, 19)


def _mesh(name: str, vertices: list, faces: list, finish: bpy.types.Material, thickness: float = 0) -> bpy.types.Object:
    """Add one sheet part, with the thickness of its card or paper."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(finish)
    if thickness:
        solid = shape.modifiers.new("Sheet thickness", "SOLIDIFY")
        solid.thickness = thickness
        solid.offset = 0
    return shape


def _ribbon(name: str, line: list, width: float, finish: bpy.types.Material, thickness: float) -> bpy.types.Object:
    """Sweep a strip of the given width along a line in the plane of the orbit."""
    vertices = [(x, y, z) for y, z in line for x in (-width / 2, width / 2)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    return _mesh(name, vertices, faces, finish, thickness)


def _sphere(name: str, radius: float, height: float, finish: bpy.types.Material, dent: float = 0) -> bpy.types.Object:
    """Shape the globe or a clay end.

    Dents only go inwards, so the checked radius stays the largest.
    """
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=radius, location=(0, 0, height))
    shape = bpy.context.object
    shape.name = name
    shape.data.materials.append(finish)
    for face in shape.data.polygons:
        face.use_smooth = True
    if dent:
        texture = bpy.data.textures.new("Paper dents", "CLOUDS")
        texture.noise_scale = 1.6
        change = shape.modifiers.new("Paper dents", "DISPLACE")
        change.texture, change.strength, change.mid_level = texture, dent, 1
    return shape


def _stand(d: dict, finish: bpy.types.Material) -> None:
    """Turn the open box upside down on the table."""
    width, depth, height = d["box"]
    wall = d["wall"]
    box("Box top", (0, 0, height - wall / 2), (width, depth, wall), finish, 0.02)
    for side in (-1, 1):
        inner = height - wall
        box("Box long side", (side * (width - wall) / 2, 0, inner / 2), (wall, depth, inner), finish, 0.02)
        box("Box short side", (0, side * (depth - wall) / 2, inner / 2), (width - 2 * wall, wall, inner), finish, 0.02)


def _orbit_line(d: dict, middle: float) -> tuple[list, float]:
    """Return the bent strip as points in its plane and the radius of its half circle."""
    top, foot = d["box"][2], d["orbit"]["foot"]
    leg = middle - top
    radius = (d["orbit"]["length"] - 2 * foot - 2 * leg) / pi
    base = top + d["orbit"]["thickness"] / 2 + 0.01
    line = [(-radius - foot, base), (-radius, base)]
    line += [(-radius * cos(radians(a)), middle + radius * sin(radians(a))) for a in range(0, 181, 4)]
    return [*line, (radius, base), (radius + foot, base)], radius


def _equator(d: dict, middle: float, white: bpy.types.Material, ink: bpy.types.Material) -> dict:
    """Wrap the paper strip round the globe, mark its folds and letters and return the places."""
    r, width, paper = d["ball_diameter"] / 2, d["band_width"], d["paper_thickness"]
    reach, steps = r + paper, 96
    vertices = [
        (reach * cos(2 * pi * i / steps), reach * sin(2 * pi * i / steps), middle + z)
        for z in (-width / 2, width / 2)
        for i in range(steps)
    ]
    faces = [(i, (i + 1) % steps, (i + 1) % steps + steps, i + steps) for i in range(steps)]
    _mesh("Paper equator strip", vertices, faces, white, paper)
    sites = {}
    for quarter, name in enumerate(("Indonesia", "Pacific Ocean", "Ecuador", "Gabon")):
        angle = radians(-90 + 90 * quarter)
        sites[name] = Vector((cos(angle), sin(angle), 0))
        spot = sites[name] * (reach + 3 * paper) + Vector((0, 0, middle))
        bpy.ops.object.text_add(location=spot, rotation=(pi / 2, 0, angle + pi / 2))
        letter = bpy.context.object
        letter.name = name
        letter.data.body = name[0]
        letter.data.align_x, letter.data.align_y = "CENTER", "CENTER"
        letter.data.size = 1.5
        letter.data.offset = 0.02
        letter.data.materials.append(ink)
        fold = angle + pi / 4
        place = ((reach + paper) * cos(fold), (reach + paper) * sin(fold), middle)
        box("Fold", place, (0.05, 0.03, width), ink, 0.004).rotation_euler.z = fold + pi / 2
    return sites


def _crossings(turns: list, sites: dict) -> list[str]:
    """Name the place at the fixed arrow after each turn to the east."""
    found = []
    for turn in turns:
        angle = radians(turn)
        aligned = [
            name for name, pos in sites.items() if isclose(pos.x * sin(angle) + pos.y * cos(angle), -1, abs_tol=0.0001)
        ]
        if len(aligned) != 1:
            raise ValueError(f"Expected one site under the arrow after {turn:g} degrees")
        found.extend(aligned)
    if found != ["Indonesia", "Gabon", "Ecuador", "Pacific Ocean"]:
        raise ValueError("The strip order should follow eastward rotation of Earth")
    return found


def _satellite(d: dict, middle: float, radius: float, finishes: tuple, angle: float) -> None:
    """Set the satellite and its loop on the near side of the orbit, this many degrees above the equator."""
    white, ink = finishes
    span, length = d["satellite"]
    a = radians(angle)
    out = Vector((0, -cos(a), sin(a)))
    frame = Matrix((Vector((1, 0, 0)), Vector((0, sin(a), cos(a))), out)).transposed().to_4x4()
    frame.translation = Vector((0, 0, middle)) + out * (radius + 0.16)
    parts = [box("Paper satellite", (0, 0, 0), (span, length, d["paper_thickness"]), white, 0.004)]
    loop = box("Paper loop", (0, 0, -0.16), (d["orbit"]["width"] + 0.5, d["loop"][0] * 0.9, 0.22), white, 0.08)
    parts.append(loop)
    for side in (-1, 1):
        parts.append(box("Panel line", (side * length, 0, 0.02), (length, 0.05, 0.01), ink, 0.002))
        for x in (length / 2, length * 5 / 6, length * 7 / 6):
            parts.append(box("Panel line", (side * x, 0, 0.02), (0.05, length, 0.01), ink, 0.002))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.5, depth=0.012, location=(0, 0, 0.02))
    camera = bpy.context.object
    camera.name = "Drawn camera"
    camera.data.materials.append(ink)
    for part in [*parts, camera]:
        part.matrix_world = frame @ Matrix.Translation(part.location)


def _check_fit(d: dict, globe: bpy.types.Object, line: list, middle: float, radius: float) -> None:
    """Compare the parts with their stock and with each other."""
    size, r = d["skewer"], d["ball_diameter"] / 2
    across = 2 * max(vertex.co.length for vertex in globe.data.vertices)
    if not isclose(across, 2 * r, abs_tol=0.0001):
        raise ValueError("The globe does not have its planned size")
    near = min(sqrt(y * y + (z - middle) ** 2) for y, z in line)
    gap = near - d["orbit"]["thickness"] / 2 - r - 2 * d["paper_thickness"]
    # The loop hangs under the strip, so it needs its own room above the equator strip.
    if gap < 0.8:
        raise ValueError(f"Only {gap:g} cm between the equator strip and the orbit")
    if radius + d["orbit"]["foot"] > d["box"][1] / 2:
        raise ValueError("The feet of the orbit reach over the edge of the box")
    length = sum(sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) for a, b in pairwise(line))
    if not isclose(length, d["orbit"]["length"], abs_tol=0.1):
        raise ValueError(f"The bent strip measures {length:g} cm")
    tip = middle + r + size["above_ball"] - size["length"]
    if tip - size["clay"] / 2 <= 0:
        raise ValueError("The covered tip of the skewer reaches the table")
    if size["above_ball"] - (radius - r) < size["clay"]:
        raise ValueError("No skewer is left above the orbit for the clay")
    wrap = 2 * pi * (r + d["paper_thickness"])
    if 29.7 - wrap < d["loop"][1]:
        raise ValueError("The equator strip leaves too little paper for the loop")
    if d["napkin"] / 2 < pi * r + d["collar"]:
        raise ValueError("The napkin does not reach below the ball")
    if not isclose(d["satellite"][0], 3 * d["satellite"][1]):
        raise ValueError("The satellite must divide into three squares")
    print(f"Globe {across:g} cm; equator strip {wrap:.2f} cm, leftover {29.7 - wrap:.2f} cm")
    print(f"Orbit radius {radius:.2f} cm, gap to the equator strip {gap:.2f} cm, strip length {length:.2f} cm")
    print(f"Covered tip {tip - size['clay'] / 2:.2f} cm above the table")


def assemble() -> None:
    """Check the globe, its orbit and the four positions under the fixed satellite path."""
    d = dimensions()
    r, height, size = d["ball_diameter"] / 2, d["box"][2], d["skewer"]
    middle = height + d["collar"] + r
    tabletop = material("Light wooden tabletop", (0.72, 0.6, 0.45), (7, 7, 7), 0.014)
    blue = material("Blue paper napkin", (0.13, 0.42, 0.6), (12, 12, 12), 0.03)
    white = material("White paper", (0.88, 0.86, 0.8), GRAIN, 0.008)
    kraft = material("Kraft cardboard", (0.55, 0.36, 0.2), (9, 9, 9), 0.01)
    track = material("Orange cereal card", (0.86, 0.36, 0.09), GRAIN, 0.008)
    yellow = material("Yellow tape", (0.92, 0.52, 0.045), GRAIN, 0.008)
    bamboo = material("Bamboo skewer", (0.80, 0.60, 0.36), (12, 12, 12), 0.004)
    clay = material("Red modelling clay", (0.80, 0.16, 0.10), (8, 8, 8), 0.01)
    ink = material("Pencil line", (0.05, 0.1, 0.2), (17, 17, 17), 0.0)

    box("Table", (0, 0, -0.5), (90, 85, 1), tabletop, 0.12)
    _stand(d, kraft)
    globe = _sphere("Paper globe", r, middle, blue, 0.05)
    top = middle + r + size["above_ball"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=size["diameter"] / 2, depth=size["length"], location=(0, 0, top - size["length"] / 2)
    )
    bpy.context.object.name = "Skewer"
    bpy.context.object.data.materials.append(bamboo)
    _sphere("Clay on the pole", size["clay"] / 2, top, clay)
    _sphere("Clay on the tip", size["clay"] / 2, top - size["length"], clay)
    bpy.ops.mesh.primitive_cone_add(
        vertices=48, radius1=0.5, radius2=1.3, depth=d["collar"] + 0.5, location=(0, 0, height + d["collar"] / 2 + 0.25)
    )
    bpy.context.object.name = "Gathered napkin"
    bpy.context.object.data.materials.append(blue)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.72, depth=0.6, location=(0, 0, height + 0.42))
    bpy.context.object.name = "Tape round the napkin"
    bpy.context.object.data.materials.append(yellow)

    line, radius = _orbit_line(d, middle)
    _ribbon("Card orbit", line, d["orbit"]["width"], track, d["orbit"]["thickness"])
    for side in (-1, 1):
        place = (0, side * (radius + 1.0), height + 0.09)
        box("Foot tape", place, (d["orbit"]["width"] + 1.6, 1.2, 0.03), yellow, 0.005)
    front = -radius - d["orbit"]["thickness"]
    box("Arrow shaft", (0, front, height + 2), (0.22, 0.02, 2.4), ink, 0.003)
    tip = [(-0.55, front, height + 2.6), (0.55, front, height + 2.6), (0, front, height + 3.7)]
    _mesh("Arrow tip", tip, [(0, 1, 2)], ink)

    sites = _equator(d, middle, white, ink)
    crossings = _crossings(d["example_turns"], sites)
    _check_fit(d, globe, line, middle, radius)
    _satellite(d, middle, radius, (white, ink), 52)
    print(f"Fixed arrow: {list(zip(d['example_turns'], crossings, strict=True))}")
    light((-10, -24, 34), (0, 0, 11), 8000, 15)
    light((26, -12, 24), (0, 0, 11), 4200, 12)
