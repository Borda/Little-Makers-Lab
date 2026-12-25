"""Build the cereal box theatre and check the outline of the bear against the paper in its window.

Purpose: Check the cut box, paper overlap, fixed distances, toy placement and room around the bear's projected outline.
Scope: Read centimetres from out/geometry.json. A single ideal source locates the edges of the projection.
    The table intercepts light at the feet. This geometry does not establish shadow contrast or recognition.
Usage: Run make model shadow-theatre or make render shadow-theatre at the repository root.
Outputs: Add the box, paper, curtains, ruler, toy, torch and lights to the scene and print measurements for each pose.
Failure: Raise ValueError before saving if a prop collides, misses the table or leaves the window.
Used by: tools/studio.py in a temporary copy of the lab.
"""

from math import atan2, cos, degrees, isclose, pi, radians, sin

import bpy
from studio import box, dimensions, light, material


def _plate(name, outline, x, thick, surface):
    """Extrude a flat outline in the y and z directions from x towards the audience."""
    count = len(outline)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        [(x + dx, y, z) for dx in (0, thick) for y, z in outline],
        [],
        [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
        + [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)],
    )
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(surface)
    return part


def _glowing_paper():
    """Let the torch shine through thin paper, so the audience sees the shadow from the front."""
    paper = material("White paper", (0.95, 0.94, 0.91), (16, 16, 16), 0.004)
    tree = paper.node_tree
    shader = tree.nodes["Principled BSDF"]
    output = next(node for node in tree.nodes if node.type == "OUTPUT_MATERIAL")
    glow = tree.nodes.new("ShaderNodeBsdfTranslucent")
    glow.inputs["Color"].default_value = (1, 0.95, 0.82, 1)
    mix = tree.nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.72
    tree.links.new(shader.outputs[0], mix.inputs[1])
    tree.links.new(glow.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], output.inputs["Surface"])
    return paper


def _window(d, length, height):
    """Return the half width, sill and top of a window framed by the width of the ruler."""
    return length / 2 - d["ruler_width"], d["ruler_width"], height - d["ruler_width"]


def _theatre(d):
    """Stand the box on its long side, raise the gable, drop the back wall and glue paper behind the window."""
    length, height, depth, card = (d[key] for key in ("box_length", "box_height", "box_depth", "box_card"))
    half, (side, sill, top) = length / 2, _window(d, length, height)
    outside = material("Yellow printed cardboard", (0.8, 0.36, 0.03), (9, 9, 9), 0.002)
    inside = material("Plain grey cardboard", (0.66, 0.55, 0.4), (9, 9, 9), 0.003)
    velvet = material("Red crayon paper", (0.62, 0.03, 0.03), (14, 14, 14), 0.004)
    for name, y, z, wide, high in (
        ("Sill", 0, sill / 2, length, sill),
        ("Lintel", 0, (top + height) / 2, length, height - top),
        ("Left jamb", (half + side) / 2, (sill + top) / 2, half - side, top - sill),
        ("Right jamb", -(half + side) / 2, (sill + top) / 2, half - side, top - sill),
    ):
        box(name, (card / 2, y, z), (card, wide, high), outside, 0)
    for y in (-half, half):
        box("End", (-depth / 2, y, height / 2), (depth, card, height), outside, 0)
    box("Roof", (-depth / 2, 0, height - card / 2), (depth, length, card), outside, 0)
    box("Floor", (-depth / 2, 0, card / 2), (depth, length, card), inside, 0)
    box("Folded back", (-depth - height / 2, 0, card / 2), (height, length, card), inside, 0)
    # The cut panel swings up about the top line. Its plain inner face now looks at the audience.
    tall, shoulder = top + (top - sill), top + (top - sill) - d["gable_shoulder"]
    gable = [(-side, top), (side, top), (side, shoulder), (0, tall), (-side, shoulder)]
    _plate("Gable", gable, card, card, inside)
    star = [
        ((2.6 if i % 2 == 0 else 1.1) * sin(i * pi / 5), 23.4 + (2.6 if i % 2 == 0 else 1.1) * cos(i * pi / 5))
        for i in range(10)
    ]
    _plate("Drawn star", star, 2 * card, 0.01, velvet)
    wide, high = d["sheet_width"] - d["ruler_width"], d["sheet_height"] - d["ruler_width"]
    middle = (sill + top) / 2
    sheet = [(y * wide / 2, middle + z * high / 2) for y, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    _plate("Screen", sheet, -0.01, 0.01, _glowing_paper())
    for y in (-(half + side) / 2, (half + side) / 2):
        box("Curtain", (card + 0.01, y, middle), (0.02, d["ruler_width"], d["sheet_width"] / 2), velvet, 0)
        for fold in (-0.75, 0, 0.75):
            crease = material("Dark red crayon paper", (0.3, 0.01, 0.01), (14, 14, 14), 0.004)
            box("Curtain fold", (card + 0.025, y + fold, middle), (0.01, 0.12, d["sheet_width"] / 2), crease, 0)
    return _steadiness(d, gable)


def _steadiness(d, gable):
    """Return the forward tip angles of the box and of the earlier folded sheet, without the toy on the floor."""
    length, height, depth = d["box_length"], d["box_height"], d["box_depth"]
    side, sill, top = _window(d, length, height)
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(gable, gable[1:] + gable[:1], strict=True)) / 2
    hole = 2 * side * (top - sill)
    # Area, distance behind the front edge and height of each piece. The hinge carries half of the folded back.
    pieces = [
        (length * height, 0, height / 2),
        (-hole, 0, (sill + top) / 2),
        (area, 0, top + (top - sill) / 2),
        (2 * depth * height, depth / 2, height / 2),
        (length * depth, depth / 2, height),
        (length * depth, depth / 2, 0),
        (length * height / 2, depth, 0),
    ]
    back = sum(a * x for a, x, _ in pieces)
    lift = sum(a * z for a, _, z in pieces)
    fold = d["fold"]
    return degrees(atan2(back, lift)), degrees(atan2(fold * fold / d["sheet_width"], d["sheet_height"] / 2))


def _torch(d):
    """Place a broad beam at the front of a horizontal, flat-bottomed torch."""
    x, radius, length = -d["lens_distance"], d["torch_radius"], d["torch_length"]
    blue = material("Ocean enamel", (0.012, 0.34, 0.43), (16, 16, 16), 0.009, 0.29)
    dark = material("Rubber grips", (0.012, 0.032, 0.056), (19, 19, 19), 0.02)
    gold = material("Amber switch", (1, 0.46, 0.02), (12, 12, 12), 0.01)
    glass = material("Warm lens", (1, 0.87, 0.5), (1, 1, 1), 0)
    box("Torch", (x - length / 2, 0, radius), (length - 0.2, 2 * radius, 2 * radius), blue, 0.85)
    for dx in (1, length - 1):
        box("Grip", (x - dx, 0, radius), (1.75, 2 * radius + 0.16, 2 * radius), dark, 0.5)
    box("Switch", (x - 3.3, 0, 2 * radius), (1.7, 1, 0.45), gold, 0.21)
    for i in range(6):
        box("Rib", (x - 5.2 - i * 0.8, 0, radius), (0.35, 2 * radius + 0.13, 2 * radius), blue, 0.16)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=radius * 0.79, depth=0.2, location=(x - 0.1, 0, radius), rotation=(0, pi / 2, 0)
    )
    lens = bpy.context.object
    lens.name = "Lens"
    lens.data.materials.append(glass)
    bpy.ops.object.light_add(type="SPOT", location=(x + 0.01, 0, radius), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object
    lamp.data.energy = 60000
    lamp.data.color = (1, 0.83, 0.57)
    lamp.data.shadow_soft_size = 0.32
    lamp.data.spot_size = radians(87)
    lamp.data.spot_blend = 0.58
    return lens, lamp


def _ruler(d):
    """Lay the ruler from the paper to the lens.

    It carries the bear and marks both distances.
    """
    length, width, height = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    low = d["box_card"]
    wood = material("Wood ruler", (0.86, 0.62, 0.3), (2, 14, 14), 0.002)
    ink = material("Ruler ink", (0.06, 0.05, 0.04), (10, 10, 10), 0)
    box("Ruler", (-length / 2, 0, low + height / 2), (length, width, height), wood, 0.05)
    for mark in range(1, int(length)):
        reach = 1.1 if mark % 5 == 0 else 0.6
        box("Mark", (-mark, width / 2 - reach / 2, low + height), (0.08, reach, 0.02), ink, 0)


def _teddy(d):
    """Seat a soft bear with two distinct round ears above a common turning point."""
    fur = material("Cinnamon fleece", (0.64, 0.214, 0.036), (45, 45, 45), 0.17, 0.9)
    cream = material("Oatmeal plush", (1, 0.69, 0.36), (34, 34, 34), 0.095)
    thread = material("Dark embroidery", (0.02, 0.008, 0.004), (11, 11, 11), 0.01)
    ribbon = material("Teal ribbon", (0.004, 0.32, 0.29), (14, 14, 14), 0.008)
    bpy.ops.object.empty_add(location=(-d["toy_distance"], 0, d["box_card"] + d["ruler_thickness"]))
    toy = bpy.context.object
    toy.name = "Turn here"
    toy.scale = (d["toy_height"] / 10,) * 3

    def plush(name, centre, radii, fabric):
        """Shape a soft part in the local frame of the seated bear."""
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28, location=centre)
        part = bpy.context.object
        part.parent = toy
        part.name = name
        part.scale = radii
        part.data.materials.append(fabric)
        bpy.ops.object.shade_smooth()

    plush("Body", (0, 0, 2.5), (1.98, 2.22, 2.5), fur)
    plush("Belly", (1.57, 0, 2.53), (0.53, 1.49, 1.66), cream)
    plush("Collar", (0, 0, 4.45), (1.63, 1.92, 0.49), ribbon)
    plush("Head", (0, 0, 6.84), (2.31, 2.86, 2.47), fur)
    plush("Muzzle", (2.13, 0, 6.38), (0.93, 1.37, 1.08), cream)
    plush("Nose", (2.99, 0, 6.65), (0.31, 0.59, 0.39), thread)
    for side in (-1, 1):
        plush("Ear", (0, side * 2.22, 8.84), (0.69, 1.12, 1.16), fur)
        plush("Lining", (0.48, side * 2.22, 8.84), (0.34, 0.73, 0.78), cream)
        plush("Eye", (2.09, side * 1.11, 7.38), (0.2, 0.23, 0.26), thread)
        plush("Arm", (0.39, side * 2.39, 3.1), (0.94, 0.97, 1.57), fur)
        plush("Foot", (1.81, side * 1.31, 1), (1.88, 1.23, 1), fur)
        plush("Paw", (3.53, side * 1.31, 1), (0.22, 0.75, 0.71), cream)
    return toy


def _vertices(obj):
    """Return world coordinates after applying the parent rotation and mesh scale."""
    return [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]


def _check_paper(d):
    """Return the smallest overlap of the paper behind the frame for every permitted box."""
    wide, high = d["sheet_width"] - d["ruler_width"], d["sheet_height"] - d["ruler_width"]
    overlaps = []
    for length, height in [(d["box_length"], d["box_height"]), *d["box_range"]]:
        side, sill, top = _window(d, length, height)
        if wide > length - 2 * d["box_card"] or high > height - 2 * d["box_card"]:
            raise ValueError(f"The trimmed paper does not fit inside a {length} by {height} cm front")
        overlaps.append(min(wide / 2 - side, (high - (top - sill)) / 2))
    if min(overlaps) < 0.8:
        raise ValueError("Leave at least 8 mm of paper to glue on every side of the window")
    return min(overlaps)


def _check_pose(d, toy, source, front, angle):
    """Seat the bear at one angle and keep its outline inside the smallest window."""
    toy.rotation_euler.z = -radians(angle)
    bpy.context.view_layer.update()
    points = [p for part in toy.children for p in _vertices(part)]
    if not (front < min(p.x for p in points) and max(p.x for p in points) < 0):
        raise ValueError("Bear must clear the torch and paper")
    seat = d["box_card"] + d["ruler_thickness"]
    if not (
        isclose(min(p.z for p in points), seat, abs_tol=1e-5)
        and isclose(max(p.z for p in points), seat + d["toy_height"], abs_tol=1e-5)
    ):
        raise ValueError("Seat the 10 cm toy on the ruler")
    # Project from the lens to the paper. The table cuts off rays below its surface.
    outline = [source + (p - source) * (-source.x / (p.x - source.x)) for p in points]
    reach, upper = max(abs(p.y) for p in outline), max(p.z for p in outline)
    side, _, top = _window(d, d["box_length"], d["box_height"])
    small_side, _, small_top = _window(d, *d["box_range"][0])
    if reach >= min(small_side, d["sheet_width"] / 2 - max(d["fold_range"])) or upper >= small_top:
        raise ValueError(f"Bear outline leaves the window at {angle} degrees")
    print(
        f"Pose {angle} degrees: upper edge {upper:.2f} cm, to the frame {top - upper:.2f} above, {side - reach:.2f} beside"
    )
    print(f"Smallest box: {small_top - upper:.2f} cm above, {small_side - reach:.2f} cm beside")


def assemble() -> None:
    """Check every pose and leave the bear facing the paper, so the opening does not show the profile."""
    d = dimensions()
    steady, before = _theatre(d)
    lens, lamp = _torch(d)
    _ruler(d)
    toy = _teddy(d)
    bpy.context.view_layer.update()
    front = max(p.x for p in _vertices(lens))
    if not (isclose(-front, 30, abs_tol=1e-5) and isclose(-toy.location.x, 8, abs_tol=1e-5)):
        raise ValueError("Measure 30 cm to the lens and 8 cm to the toy centre")
    side, sill, top = _window(d, d["box_length"], d["box_height"])
    print(f"Window: {2 * side:.2f} by {top - sill:.2f} cm, sill {sill:.2f} cm, lens at {-front:.2f} cm")
    print(f"Paper overlap behind the frame: at least {_check_paper(d):.2f} cm")
    # Light for a corner of the window has to enter through the open back, below the roof and between the ends.
    enter = (-front - d["box_depth"]) / -front
    height = lamp.location.z + (top - lamp.location.z) * enter
    if side * enter >= d["box_length"] / 2 or height >= d["box_height"]:
        raise ValueError("The box shades its own window")
    print(f"Tips forward beyond {steady:.1f} degrees, the folded sheet beyond {before:.1f} degrees")
    if steady <= before:
        raise ValueError("The box must stand more firmly than the folded sheet")
    for angle in (180, 90, 45, 0):
        _check_pose(d, toy, lamp.location, front, angle)
    table = material("Blue tabletop", (0.055, 0.17, 0.28), (0.2, 8, 12), 0.017)
    box("Table", (0, 0, -1), (700, 700, 2), table, 0.15)
    light((60, -30, 45), (0, 0, 14), 9000, 24)
    light((-20, -45, 40), (-16, 0, 4), 2600, 27)
