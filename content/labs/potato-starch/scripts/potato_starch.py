"""Build the potato starch setup and measure the vessel and sieve clearances.

Purpose: Give the illustrator a consistent view of the nested sieve and the clear settling cup.
Scope: Read centimetres and rinse millilitres from out/geometry.json. The cylindrical cup and tapered bowl are
    representative kitchen vessels. Layer thickness and liquid appearance depict a possible outcome for the drawing.
Usage: Run make model potato-starch or make render potato-starch from the repository root.
Outputs: Populate the shared Blender studio and print the modelled fit dimensions for the lab README.
Failure: Raise ValueError when the sieve cannot rest on the bowl or the reference volume cannot fit within the cup.
Used by: Standalone model checks and the illustrated openings for the potato starch activity.
"""

from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material

SIDES = 96


def _vessel(name, xy, profile, finish, *, capped=False):
    """Sweep a radial profile to build a cup, bowl, fill or annular rim."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (start + i, start + (i + 1) % SIDES, start + (i + 1) % SIDES + SIDES, start + i + SIDES)
        for start in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if capped:
        faces.extend((tuple(reversed(range(SIDES))), tuple(range(len(vertices) - SIDES, len(vertices)))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (*xy, 0)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    return obj


def _ring(obj, number):
    """Measure radius and elevation from the generated vertices of one ring."""
    vertices = obj.data.vertices[number * SIDES : (number + 1) * SIDES]
    return max(vertex.co.xy.length for vertex in vertices), sum(vertex.co.z for vertex in vertices) / SIDES


def _check_fit(cup, layer, water, bowl, rim, basket, d):
    """Measure contact, headroom and the fit of each part from its generated geometry."""
    inner, lip = _ring(cup, 2)
    _, floor = _ring(cup, 3)
    radius, base = _ring(layer, 0)
    upper_radius, layer_top = _ring(layer, 1)
    water_base_radius, water_base = _ring(water, 0)
    water_radius, surface = _ring(water, 1)
    if not (isclose(base, floor, abs_tol=0.00001) and isclose(layer_top, water_base, abs_tol=0.00001)):
        raise ValueError("The sediment and water must stack on the cup floor")
    if max(radius, upper_radius, water_base_radius, water_radius) >= inner or not floor < layer_top < surface < lip:
        raise ValueError("Keep the contents inside the cup and below its rim")
    area = SIDES * radius**2 * sin(tau / SIDES) / 2
    if not isclose(area * (surface - base), d["rinse_ml"], abs_tol=0.001):
        raise ValueError("The cup fill must represent the reference rinse volume")
    bowl_outside, _ = _ring(bowl, 1)
    bowl_edge, bowl_top = _ring(bowl, 2)
    sieve, sieve_top = _ring(rim, 0)
    lip_outside, _ = _ring(rim, 1)
    overlap = min(lip_outside, bowl_outside) - max(sieve, bowl_edge)
    if not isclose(sieve_top, bowl_top, abs_tol=0.00001) or overlap <= 0:
        raise ValueError("The sieve rim must bridge the bowl opening")
    bore, bowl_floor = _ring(bowl, 3)
    wire_radius = basket.data.bevel_depth
    # The bowl wall tapers linearly. Check each swept wire centre against the
    # local radius and include the wire thickness in both clearances.
    points = [point.co for strand in basket.data.splines for point in strand.points]
    clearance = min(point.z for point in points) - wire_radius - bowl_floor
    side_clearance = min(
        bore + (bowl_edge - bore) * (point.z - bowl_floor) / (bowl_top - bowl_floor) - point.xy.length - wire_radius
        for point in points
    )
    if min(clearance, side_clearance) <= 0:
        raise ValueError("The sieve basket must clear the bowl floor and wall")
    cup_outside, _ = _ring(cup, 0)
    if (bowl.location.xy - cup.location.xy).length <= bowl_outside + cup_outside:
        raise ValueError("The cup must stand apart from the bowl")
    print(
        f"Potato starch fit verified: {d['rinse_ml']} mL reference, {lip - surface:.2f} cm headroom, "
        f"{overlap:.2f} cm rim overlap, {clearance:.2f} cm basket floor clearance, "
        f"{side_clearance:.2f} cm basket side clearance"
    )


def _sieve(xy, d, steel, handle):
    """Lay a fine wire basket in a steel rim with a wooden grip."""
    top = d["bowl_height"]
    radius, outer, depth = d["sieve_radius"], d["sieve_lip_radius"], d["sieve_depth"]
    rim = _vessel(
        "Flanged sieve rim",
        xy,
        [(radius, top), (outer, top), (outer, top + 0.19), (radius, top + 0.19), (radius, top)],
        steel,
    )
    mesh = bpy.data.curves.new("Sieve wire basket", type="CURVE")
    mesh.dimensions = "3D"
    mesh.bevel_depth = 0.022
    mesh.bevel_resolution = 2
    # Separate rings and spokes leave open space between the wires in the render.
    for i in range(1, 33):
        spread = radius * i / 32
        height = top - depth * (1 - (i / 32) ** 2)
        strand = mesh.splines.new("POLY")
        strand.points.add(SIDES - 1)
        for j, point in enumerate(strand.points):
            angle = tau * j / SIDES
            point.co = (spread * cos(angle), spread * sin(angle), height, 1)
        strand.use_cyclic_u = True
    for j in range(SIDES):
        angle = tau * j / SIDES
        strand = mesh.splines.new("POLY")
        strand.points.add(16)
        for i, point in enumerate(strand.points):
            spread = radius * i / 16
            point.co = (spread * cos(angle), spread * sin(angle), top - depth * (1 - (i / 16) ** 2), 1)
    basket = bpy.data.objects.new("Fine sieve wire mesh", mesh)
    bpy.context.collection.objects.link(basket)
    basket.location = (*xy, 0)
    mesh.materials.append(steel)
    box("Sieve grip", (xy[0] - outer - 2, xy[1], top + 0.14), (4.65, 1.65, 0.42), handle, 0.18)
    return rim, basket


def _ingredient(xy, finish):
    """Shape a slightly irregular potato on the work surface."""
    bpy.ops.mesh.primitive_uv_sphere_add()
    potato = bpy.context.object
    potato.name = "Potato"
    for vertex in potato.data.vertices:
        x, y, z = vertex.co
        vertex.co = (3.8 * x * (1 + 0.10 * y + 0.06 * z), 2.45 * y * (1 + 0.13 * x), 2.3 * z * (1 + 0.1 * x))
    lowest = min(vertex.co.z for vertex in potato.data.vertices)
    potato.location = (*xy, -lowest)
    potato.rotation_euler.z = -0.23
    potato.data.materials.append(finish)
    for face in potato.data.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Stage the separation tools and a cut-free view of the settled sample."""
    d = dimensions()
    cup_xy, bowl_xy = (9, -1.7), (-6.2, 1.6)
    plastic = material("Clear polypropylene", (0.95, 0.99, 1), (1, 1, 1), 0, 0.11)
    liquid = material("Potato rinse water", (0.86, 0.78, 0.62), (1, 1, 1), 0, 0.12)
    for finish, index, transmission in ((plastic, 1.47, 1.0), (liquid, 1.33, 0.87)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index
    starch = material("Pale settled starch", (0.95, 0.91, 0.77), (17, 17, 17), 0.006, 0.56)
    enamel = material("Blue bowl", (0.025, 0.31, 0.40), (3, 3, 3), 0.002, 0.26)
    steel = material("Stainless steel", (0.52, 0.58, 0.63), (5, 5, 16), 0.002, 0.24)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    wood = material("Maple grip", (0.74, 0.41, 0.15), (0.6, 8, 11), 0.01, 0.43)
    skin = material("Russet potato skin", (0.51, 0.27, 0.09), (4, 4, 4), 0.055, 0.73)

    radius, height, floor = d["cup_radius"], d["cup_height"], d["cup_base"]
    outside = radius + d["cup_wall"]
    cup = _vessel(
        "Clear settling cup",
        cup_xy,
        [(outside, 0), (outside, height), (radius, height), (radius, floor)],
        plastic,
        capped=True,
    )
    # A tiny rendering clearance avoids coincident walls. Layer depth is illustrative.
    fill_radius = radius - 0.012
    fill_area = SIDES * fill_radius**2 * sin(tau / SIDES) / 2
    layer_top = floor + d["layer_depth"]
    surface = floor + d["rinse_ml"] / fill_area
    layer = _vessel("Sediment", cup_xy, [(fill_radius, floor), (fill_radius, layer_top)], starch, capped=True)
    water = _vessel(
        "Water above sediment", cup_xy, [(fill_radius, layer_top), (fill_radius, surface)], liquid, capped=True
    )

    top = d["bowl_height"]
    outer, foot = d["bowl_radius"], d["bowl_base_radius"]
    bowl = _vessel(
        "Rinsing bowl",
        bowl_xy,
        [(foot, 0), (outer + 0.23, top), (outer, top), (foot - 0.18, 0.32)],
        enamel,
        capped=True,
    )
    rim, basket = _sieve(bowl_xy, d, steel, wood)
    _check_fit(cup, layer, water, bowl, rim, basket, d)
    _ingredient((1.5, 5.5), skin)

    counter = material("Muted sea-green worktop", (0.31, 0.48, 0.47), (3, 3, 3), 0.016, 0.71)
    box("Table", (0, 0, -0.7), (150, 150, 1.4), counter, 0.14)
    for position, power, size in [((-6, -16, 29), 6200, 18), ((13, 14, 23), 5400, 14)]:
        light(position, (0, 0, 3.5), power, size)
