"""Build the starch suspension setup and measure room in the mixing bowl.

Purpose: Give the publication an editable model of a tabletop starch suspension prepared in a wide bowl.
Scope: Read centimetres and ingredient volumes from out/geometry.json. Use an illustrative fill surface and one
    spoon laid aside on the tray. Both slow dips and the tap use the same vessel and prepared mixture.
Usage: Run make model starch-suspension or make render starch-suspension from the repository root.
Outputs: Save a studio scene with the bowl, mixture, spoon and tray, and report capacity and clearances.
Failure: Raise ValueError if the bowl cannot hold the loose measured ingredients or the equipment extends beyond the tray.
Used by: Standalone model checks and the illustrated openings for the starch suspension lab.
"""

from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material

SIDES = 96


def _round_part(name, centre, profile, finish, stretch=(1.0, 1.0)):
    """Create a closed bowl, fill surface or spoon cup from circular rings."""
    vertices = [
        (r * cos(tau * i / SIDES) * stretch[0], r * sin(tau * i / SIDES) * stretch[1], z)
        for r, z in profile
        for i in range(SIDES)
    ]
    faces = [tuple(reversed(range(SIDES)))]
    for start in range(0, len(vertices) - SIDES, SIDES):
        faces.extend(
            (start + i, start + (i + 1) % SIDES, start + (i + 1) % SIDES + SIDES, start + i + SIDES)
            for i in range(SIDES)
        )
    faces.append(tuple(range(len(vertices) - SIDES, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = (*centre, 0)
    part.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    return part


def _ring(part, index):
    """Measure radius and elevation from the generated vertices of a ring."""
    vertices = part.data.vertices[index * SIDES : (index + 1) * SIDES]
    return max(vertex.co.xy.length for vertex in vertices), sum(vertex.co.z for vertex in vertices) / SIDES


def _check_fit(d, tray, bowl, fill, spoon):
    """Measure fill, vessel capacity, and containment of the working surfaces."""
    lower, floor = _ring(bowl, 4)
    upper, lip = _ring(bowl, 3)
    fill_lower, base = _ring(fill, 0)
    fill_upper, top = _ring(fill, 1)
    headroom = lip - top
    if not isclose(floor, base, abs_tol=0.00001) or not floor < top < lip:
        raise ValueError("The mixture must reach the bowl floor and leave working room")
    if fill_lower >= lower or fill_upper >= lower + (upper - lower) * (top - floor) / (lip - floor):
        raise ValueError("The mixture must fit inside the bowl wall")
    capacity = SIDES * sin(tau / SIDES) / 6 * (lip - floor) * (lower**2 + lower * upper + upper**2)
    if capacity < max(250, d["starch_ml"] + d["water_ml"]):
        raise ValueError("Use a bowl with room for both ingredients and stirring")
    bpy.context.view_layer.update()
    half_width, half_depth = (extent / 2 for extent in tray.dimensions.xy)
    for part in (bowl, *spoon):
        if any(
            abs(x) > half_width or abs(y) > half_depth
            for x, y, _ in (part.matrix_world @ v.co for v in part.data.vertices)
        ):
            raise ValueError(f"{part.name} crosses the edge of the tray")
    print(f"Suspension fit verified: {capacity:.1f} mL capacity, {top - base:.2f} cm fill, {headroom:.2f} cm headroom")


def assemble() -> None:
    """Stage a shallow mix in a blue bowl with its spoon on the tray."""
    d = dimensions()
    enamel = material("Ocean blue bowl", (0.008, 0.22, 0.39), (10, 10, 12), 0.006, 0.21)
    starch = material("Creamy white suspension", (0.93, 0.9, 0.81), (14, 14, 14), 0.004, 0.35)
    steel = material("Polished steel spoon", (0.62, 0.65, 0.68), (3, 3, 3), 0, 0.2)
    clay = material("Ochre tray", (0.63, 0.32, 0.13), (11, 6, 11), 0.006, 0.48)
    slate = material("Blue-grey counter", (0.29, 0.40, 0.41), (4, 4, 4), 0.008, 0.74)

    centre = (-3.1, 0.7)
    lower, upper = d["bowl_floor_radius"], d["bowl_rim_radius"]
    floor, lip, wall = d["bowl_floor"], d["bowl_height"], d["bowl_wall"]
    bowl = _round_part(
        "Mixing bowl",
        centre,
        [(lower + wall, 0), (upper + wall, lip - 0.12), (upper + wall * 0.5, lip), (upper, lip), (lower, floor)],
        enamel,
    )
    top = floor + d["fill_depth"]
    radius_at_top = lower + (upper - lower) * d["fill_depth"] / (lip - floor)
    fill = _round_part("Suspension", centre, [(lower - 0.02, floor), (radius_at_top - 0.02, top)], starch)

    length = d["spoon_length"]
    cup = _round_part(
        "Spoon cup",
        (6.6, -length / 2 + 2.4),
        [(0.65, 0), (1.32, 0.28), (1.20, 0.29), (0.58, 0.09)],
        steel,
        (1, 1.72),
    )
    handle = box("Spoon handle", (6.6, 1.44, 0.21), (0.78, length - 3.93, 0.42), steel, 0.19)
    tray = box("Tray", (0, 0, -0.3), (*d["tray_size"], 0.6), clay, 0.22)
    box("Table", (0, 0, -1.1), (200, 200, 1), slate, 0.13)
    for position, power, size in [((-8, -15, 28), 5400, 19), ((14, 8, 24), 3900, 12)]:
        light(position, (0, 0, 2.3), power, size)
    _check_fit(d, tray, bowl, fill, (cup, handle))
