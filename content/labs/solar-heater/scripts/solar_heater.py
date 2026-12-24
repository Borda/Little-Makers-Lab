"""Build the two bottles and the tabletop shade for a solar heating comparison.

Purpose: Give the illustrator matching water bottles, identical absorbing paper sleeves and a single cardboard shade.
Scope: Read centimetre dimensions and a sun elevation. Measure water volume, space for a digital probe and the
    projected shadow of the screen over the intended bottle. Model one position of the Sun and no optics.
Usage: Run make model solar-heater or make render solar-heater from the repository root.
Outputs: Populate the Blender studio and report volume, sensor clearances and coverage in the two bottle positions.
Failure: Raise ValueError if the bottles differ in volume, a probe does not fit or the shade reaches the wrong bottle.
Used by: Standalone solar water heater card and chapter cover.
"""

from math import cos, isclose, radians, sin, tan, tau

import bpy
from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 96


def _bottle(x, rings, finish):
    """Sweep the outer and inner bottle surfaces around the same cap opening."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in rings for i in range(SIDES)]
    faces = [tuple(reversed(range(SIDES))), tuple(range((len(rings) - 1) * SIDES, len(rings) * SIDES))]
    for start in range(0, (len(rings) - 1) * SIDES, SIDES):
        for i in range(SIDES):
            a, b = start + i, start + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    mesh = bpy.data.meshes.new("Bottle wall")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    body = bpy.data.objects.new("Bottle", mesh)
    bpy.context.collection.objects.link(body)
    body.location.x = x
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return body


def assemble() -> None:
    """Check equal fills and shade placement, then stage two capped samples."""
    d = dimensions()
    plastic = material("Bottle plastic", (0.68, 0.87, 0.92), (1, 1, 1), 0.001, 0.17)
    water = material("Water", (0.65, 0.81, 0.88), (1, 1, 1), 0, 0.12)
    for finish, index in ((plastic, 1.46), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 0.86
        shader.inputs["IOR"].default_value = index
    paper = material("Black paper sleeves", (0.06, 0.065, 0.073), (35, 38, 35), 0.003, 0.74)
    coral = material("Coral bottle caps", (0.72, 0.20, 0.12), (13, 13, 13), 0.004, 0.44)
    cardboard = material("Cardboard shade", (0.57, 0.37, 0.21), (20, 28, 22), 0.005, 0.8)
    teal = material("Teal book binding", (0.13, 0.42, 0.47), (15, 16, 16), 0.004, 0.62)
    ivory = material("Book pages", (0.79, 0.75, 0.62), (15, 55, 20), 0.003, 0.68)
    yellow = material("Tape seams", (0.87, 0.66, 0.24), (10, 10, 10), 0.002, 0.48)

    radius, wall, floor = d["bottle_radius"], d["bottle_wall"], d["floor"]
    neck, height = d["neck_inner_radius"], d["bottle_height"]
    shoulder = d["shoulder_start"]
    rings = [
        (radius - 0.15, 0),
        (radius, 0.30),
        (radius, shoulder),
        (neck + wall, height - 1.1),
        (neck + wall, height),
        (neck, height),
        (neck, height - 1.1),
        (radius - wall, shoulder),
        (radius - wall, floor),
    ]
    sample_radius = radius - wall - 0.007
    sample_area = SIDES * sample_radius**2 * sin(tau / SIDES) / 2
    depth = d["sample_ml"] / sample_area
    shaded_x = d["centres"][0]
    width, screen_height, distance = d["shade_width"], d["shade_height"], d["shade_distance"]
    slope = tan(radians(d["sun_elevation"]))
    for x in d["centres"]:
        body = _bottle(x, rings, plastic)
        fill = smooth_cylinder("Water portion", (x, 0, floor + depth / 2), sample_radius, depth, water, sides=SIDES)
        bpy.context.view_layer.update()
        fill_vertices = [fill.matrix_world @ vertex.co for vertex in fill.data.vertices]
        water_depth = max(v.z for v in fill_vertices) - min(v.z for v in fill_vertices)
        volume = sample_area * water_depth
        if not isclose(volume, d["sample_ml"], abs_tol=0.001) or not depth + floor <= d["sleeve_height"] < shoulder:
            raise ValueError(f"Bottle at {x:g} cm has {volume:g} mL or an incorrectly placed sleeve")
        bottle_vertices = [body.matrix_world @ vertex.co for vertex in body.data.vertices]
        screen_clearance = min(screen_height - v.z - (v.y + distance) * slope for v in bottle_vertices)
        horizontal_gap = min(abs(v.x - shaded_x) for v in bottle_vertices) - width / 2
        if x == shaded_x:
            if screen_clearance <= 0 or max(abs(v.x - shaded_x) for v in bottle_vertices) >= width / 2:
                raise ValueError("The screen does not shade the whole target bottle")
            print(f"Shade covers bottle body with {screen_clearance:.2f} cm minimum screen-height margin")
        elif horizontal_gap <= 0:
            raise ValueError("The screen shades the sunny bottle")
        else:
            print(f"Sunny bottle misses shade by {horizontal_gap:.2f} cm")

        # Use a thin shell so the central tube remains visibly empty above the fill.
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=SIDES,
            radius=radius + 0.014,
            depth=d["sleeve_height"],
            end_fill_type="NOTHING",
            location=(x, 0, d["sleeve_height"] / 2),
        )
        sleeve = bpy.context.object
        sleeve.name = "Black paper wrap"
        sleeve.data.materials.append(paper)
        sleeve.modifiers.new("Paper thickness", "SOLIDIFY").thickness = 0.011
        box("Tape tab", (x, radius + 0.028, 3.9), (0.75, 0.018, 2.05), yellow, 0.009)
        smooth_cylinder(
            "Bottle cap", (x, 0, height + d["cap_height"] / 2), neck + 0.22, d["cap_height"], coral, sides=SIDES
        )

    overlap = d["sleeve_length"] - tau * radius
    if overlap <= 0:
        raise ValueError("The paper strip does not reach around the bottle")
    print(f"Paper strip overlaps by {overlap:.2f} cm")
    # The tape mark rests level with the rim, so it sets how deep the tip hangs.
    tip = height - d["probe_mark"]
    immersion = floor + depth - tip
    probe_neck_gap = neck - d["probe_radius"]
    if min(probe_neck_gap, tip - floor, immersion, d["probe_length"] - d["probe_mark"]) <= 0:
        raise ValueError("The probe must reach the middle of the water through the mouth without touching the base")
    print(
        f"Both bottles measure {volume:.2f} mL, {depth:.2f} cm depth; "
        f"probe immersion {immersion:.2f} cm, tip {tip - floor:.2f} cm above the inner base, mouth clearance {probe_neck_gap:.2f} cm"
    )

    box("Cardboard shade", (shaded_x, -distance, screen_height / 2), (width, 0.13, screen_height), cardboard, 0.025)
    # The book reaches past the card towards the sunny bottle, so the picture shows what holds the card up.
    book_x = shaded_x + 6.8
    box("Book pages", (book_x, -distance - 4.3, 0.64), (12.5, 8.1, 1.05), ivory, 0.04)
    for z in (0.055, 1.23):
        box("Book cover", (book_x, -distance - 4.12, z), (13.05, 8.14, 0.11), teal, 0.03)
    top = material("Pale clay worktop", (0.64, 0.54, 0.48), (12, 12, 13), 0.005, 0.65)
    box("Table", (0, 0, -0.77), (100, 100, 1.5), top, 0.06)
    bpy.ops.object.light_add(type="SUN")
    sun = bpy.context.object
    sun.name = "Sunlight through the window"
    sun.data.energy = 2.6
    sun.data.angle = radians(5)
    sun.rotation_euler = Vector((0, 1, -slope)).to_track_quat("-Z", "Y").to_euler()
    light((10, 25, 30), Vector((0, 0, 6)), 11000, 25)
