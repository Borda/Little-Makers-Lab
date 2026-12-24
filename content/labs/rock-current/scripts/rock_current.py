"""Build the tray, exposed stone and markers for observing flow directions.

Purpose: Check the distance around a protruding stone and the three starting zones where leaves trace surface motion.
Scope: Make an indoor tray, a rounded stone, a static water surface, dry leaf pieces and a cup using centimetres.
    This scene represents the initial equipment. Its surface and marker locations do not simulate moving water.
Usage: Run make model rock-current or make render rock-current from the repository root.
Outputs: Add the parts and lights to the shared studio and report the clearances and water levels.
Failure: Raise ValueError if the stone or markers do not fit or the pour cannot be contained.
Used by: The shared Blender studio for model checks and the illustrated opening view.
"""

from math import cos, sin, tau

import bpy
from basin import molded_basin, shallow_fill
from liquids import liquid
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world extents of the object's actual mesh."""
    bpy.context.view_layer.update()
    coords = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(point[i] for point in coords), max(point[i] for point in coords)) for i in range(3))


def _stone(size, base, finish):
    """Shape a rounded stone with a flat contact patch on the tray."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3)
    rock = bpy.context.object
    rock.name = "Rounded stone"
    for v in rock.data.vertices:
        x, y, z = v.co
        grain = 1 + 0.13 * sin(7 * x + 3 * y + 3 * z)
        v.co = (x * size[0] / 2 * grain, y * size[1] / 2 * grain, base + max(0, (z + 0.7) * size[2] / 1.7))
    rock.data.materials.append(finish)
    for face in rock.data.polygons:
        face.use_smooth = True
    return rock


def _leaf(name, location, angle, finish, vein, length):
    """Shape one curled leaf piece with a contrasting main vein."""
    # The tips occupy both ends, with the two edges lifted away from the water.
    mesh = bpy.data.meshes.new(name)
    s = length / 1.48
    outline = [(-0.74, 0, 0), (0.03, -0.46, 0.14), (0.74, 0, 0.04), (0.14, 0.43, 0.12)]
    mesh.from_pydata([(s * x, s * y, z) for x, y, z in outline], [], [(0, 1, 2, 3)])
    mesh.update()
    leaf = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(leaf)
    leaf.location = location
    leaf.rotation_euler.z = angle
    leaf.data.materials.append(finish)
    leaf.modifiers.new("Leaf thickness", "SOLIDIFY").thickness = 0.026
    line = box("Leaf vein", (0, 0, 0.073), (1.21 * s, 0.027 * s, 0.017), vein, 0.006)
    line.parent = leaf
    return leaf


def _pour_cup(x, radius, height, finish):
    """Draw the open cup as nested circular sides with a solid floor."""
    segments = 56
    profile = [
        (radius - 0.7, 0),
        (radius - 0.14, height - 0.25),
        (radius, height - 0.13),
        (radius - 0.05, height),
        (radius - 0.22, height),
        (radius - 0.31, height - 0.15),
        (radius - 0.87, 0.24),
    ]
    vertices = [
        (x + r * cos(i * tau / segments), r * sin(i * tau / segments), z) for r, z in profile for i in range(segments)
    ]
    last = (len(profile) - 1) * segments
    faces = [tuple(reversed(range(segments))), tuple(range(last, last + segments))]
    for start in range(0, last, segments):
        for i in range(segments):
            a, b = start + i, start + (i + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    mesh = bpy.data.meshes.new("Pouring cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new("Pouring cup", mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def assemble() -> None:
    """Check all three observation zones and the headroom after a small pour."""
    d = dimensions()
    length, width = d["tray_inside"]
    rim, height, depth = d["rim_width"], d["rim_height"], d["water_depth"]
    base = 0.35
    plastic = material("Teal molded plastic", (0.028, 0.36, 0.38), (3, 3, 3), 0.001, 0.23)
    water = material("Shallow water", (0.26, 0.68, 0.77), (1, 1, 1), 0, 0.19)
    liquid(water, ripple=0.02)
    granite = material("Weathered silvery granite", (0.40, 0.41, 0.36), (13, 13, 13), 0.09, 0.65)
    leaf_finish = material("Dry amber leaf", (0.86, 0.40, 0.075), (9, 9, 9), 0.02, 0.61)
    vein = material("Leaf vein", (0.27, 0.12, 0.035), (2, 2, 2), 0.001)
    cup_finish = material("Blue plastic cup", (0.10, 0.36, 0.78), (5, 5, 5), 0.001, 0.24)
    corner = 2.5
    tray = molded_basin(length, width, base, rim, height, corner, plastic)

    rock = _stone(d["rock"], base, granite)
    across, aside, up = _bounds(rock)
    rock_width = aside[1] - aside[0]
    level = base + depth
    moving_area = length * width - (across[1] - across[0]) * rock_width
    filled_level = level + d["pour_volume_ml"] / moving_area
    side_gap = min(width / 2 - aside[1], aside[0] + width / 2)
    if side_gap <= 2 or abs(up[0] - base) > 0.01 or min(up[1], base + height) <= filled_level:
        raise ValueError("Seat the stone on the tray, leaving water around both sides and below the rim and rock top")
    shallow_fill(length, width, base, depth, corner, water)

    markers = [
        _leaf(name, (*position, level + 0.013), angle, leaf_finish, vein, d["leaf_length"])
        for name, position, angle in zip(
            ("Leaf A", "Leaf B", "Leaf C"), d["marker_positions"], (0.18, -0.2, 0.3), strict=True
        )
    ]
    first, beside, behind = [_bounds(leaf) for leaf in markers]
    positions = (across[0] - first[0][1], aside[0] - beside[1][1], behind[0][0] - across[1])
    if min(positions) <= 0 or any(
        max(abs(x) for x in span[0]) >= length / 2 or max(abs(y) for y in span[1]) >= width / 2
        for span in (first, beside, behind)
    ):
        raise ValueError("Leave a distinct visible starting location in each of the three observation zones")
    print(f"Rock width {rock_width:.2f} cm; open side channels at least {side_gap:.2f} cm wide.")
    print(f"Marker clearance A, B and C: {', '.join(f'{gap:.2f} cm' for gap in positions)}.")
    print(
        f"Initial depth {depth:g} cm; {base + height - filled_level:.2f} cm rim headroom after {d['pour_volume_ml']} ml."
    )

    cup_radius, cup_height = d["pour_cup"]
    cup = _pour_cup(-21.0, cup_radius, cup_height, cup_finish)
    cup_gap = _bounds(tray)[0][0] - _bounds(cup)[0][1]
    if cup_gap <= 0:
        raise ValueError("Keep the cup clear of the tray before pouring")
    print(f"Cup stands {cup_gap:.2f} cm clear of the tray.")
    table = material("Warm maple counter", (0.57, 0.39, 0.23), (3, 7, 6), 0.005)
    box("Table", (0, 0, -0.5), (260, 260, 1), table, 0)
    light((-24, -23, 36), (0, 0, 2), 11_000, 30)
    light((17, 15, 33), (0, 0, 2), 8_100, 24)
