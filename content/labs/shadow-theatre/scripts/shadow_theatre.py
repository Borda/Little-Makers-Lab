"""Build the tabletop theatre and check the outline of the bear against the paper screen.

Purpose: Check the fixed distances, folds, toy placement and room above and beside the bear's projected outline.
Scope: Read centimetres from out/geometry.json. A single ideal source locates the edges of the projection.
    The table intercepts light at the feet. This geometry does not establish shadow contrast or recognition.
Usage: Run make model shadow-theatre or make render shadow-theatre at the repository root.
Outputs: Add the folded sheet, ruler, toy, torch and lights to the scene and print measurements for each pose.
Failure: Raise ValueError before saving if a prop collides, misses the table or exceeds the viewing area.
Used by: tools/studio.py in a temporary copy of the lab.
"""

from math import isclose, pi, radians

import bpy
from studio import box, dimensions, light, material


def _screen(d):
    """Fold a landscape sheet into a standing screen with two returns on the audience side."""
    wing, height = d["fold"], d["sheet_height"]
    half = d["sheet_width"] / 2 - wing
    if not 0 < wing < d["sheet_width"] / 2:
        raise ValueError("Both folds must leave room for the screen")
    profile = [(wing, -half), (0, -half), (0, half), (wing, half)]
    mesh = bpy.data.meshes.new("Folded A4")
    mesh.from_pydata(
        [(x, y, z) for x, y in profile for z in (0, height)],
        [],
        [(i, i + 1, i + 3, i + 2) for i in (0, 2, 4)],
    )
    mesh.update()
    paper = bpy.data.objects.new("Screen", mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(material("White paper", (0.95, 0.94, 0.91), (16, 16, 16), 0.005))
    return paper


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
    wood = material("Wood ruler", (0.86, 0.62, 0.3), (2, 14, 14), 0.002)
    ink = material("Ruler ink", (0.06, 0.05, 0.04), (10, 10, 10), 0)
    box("Ruler", (-length / 2, 0, height / 2), (length, width, height), wood, 0.05)
    for mark in range(1, int(length)):
        reach = 1.1 if mark % 5 == 0 else 0.6
        box("Mark", (-mark, width / 2 - reach / 2, height), (0.08, reach, 0.02), ink, 0)


def _teddy(d):
    """Seat a soft bear with two distinct round ears above a common turning point."""
    fur = material("Cinnamon fleece", (0.64, 0.214, 0.036), (45, 45, 45), 0.17, 0.9)
    cream = material("Oatmeal plush", (1, 0.69, 0.36), (34, 34, 34), 0.095)
    thread = material("Dark embroidery", (0.02, 0.008, 0.004), (11, 11, 11), 0.01)
    ribbon = material("Teal ribbon", (0.004, 0.32, 0.29), (14, 14, 14), 0.008)
    bpy.ops.object.empty_add(location=(-d["toy_distance"], 0, d["ruler_thickness"]))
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


def assemble() -> None:
    """Check every pose and leave the bear facing the paper, so the opening does not show the profile."""
    d = dimensions()
    paper = _screen(d)
    lens, lamp = _torch(d)
    _ruler(d)
    toy = _teddy(d)
    bpy.context.view_layer.update()
    end, _, left, _, right, _, far, _ = _vertices(paper)
    width = (right - left).length
    total = width + (left - end).length + (far - right).length
    front = max(p.x for p in _vertices(lens))
    if not (isclose(total, 29.7, abs_tol=1e-5) and isclose(paper.dimensions.z, 21, abs_tol=1e-5)):
        raise ValueError("Screen must fold from a landscape A4 sheet")
    if not (isclose(left.x - front, 30, abs_tol=1e-5) and isclose(left.x - toy.location.x, 8, abs_tol=1e-5)):
        raise ValueError("Measure 30 cm to the lens and 8 cm to the toy centre")
    print(f"Screen: {width:.2f} cm across, {total:.2f} cm unfolded, lens at {-front:.2f} cm")
    narrowest = d["sheet_width"] / 2 - max(d["fold_range"])
    for angle in (180, 90, 45, 0):
        toy.rotation_euler.z = -radians(angle)
        bpy.context.view_layer.update()
        points = [p for part in toy.children for p in _vertices(part)]
        if not (front < min(p.x for p in points) and max(p.x for p in points) < left.x):
            raise ValueError("Bear must clear the torch and paper")
        if not (
            isclose(min(p.z for p in points), d["ruler_thickness"], abs_tol=1e-5)
            and isclose(max(p.z for p in points), d["ruler_thickness"] + d["toy_height"], abs_tol=1e-5)
        ):
            raise ValueError("Seat the 10 cm toy on the ruler")
        # Project from the lens to the paper. The table cuts off rays below its surface.
        source = lamp.location
        outline = [source + (p - source) * ((left.x - source.x) / (p.x - source.x)) for p in points]
        reach = max(abs(p.y) for p in outline)
        margin = width / 2 - reach
        top = max(p.z for p in outline)
        if reach >= narrowest or top >= paper.dimensions.z:
            raise ValueError(f"Bear outline exceeds the screen at {angle} degrees")
        print(f"Side clearance with the widest folds {narrowest - reach:.2f} cm")
        print(f"Pose {angle} degrees: upper edge {top:.2f} cm, side clearance {margin:.2f} cm")
    table = material("Blue tabletop", (0.055, 0.17, 0.28), (0.2, 8, 12), 0.017)
    box("Table", (0, 0, -1), (700, 700, 2), table, 0.15)
    light((-29, -26, 30), (-13, 0, 4), 2500, 27)
    light((2, 25, 30), (-10, 0, 6), 3000, 22)
