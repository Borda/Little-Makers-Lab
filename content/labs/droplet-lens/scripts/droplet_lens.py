"""Build the tabletop water-drop magnifier and measure the viewing stack.

Purpose: Give the studio a dimensioned view of the clear plastic held above identical marks, ready for the first drop.
Scope: Read centimetres from out/geometry.json. Check the paper, the two matching coins, the plastic and both illustrative
    drop profiles. The meshes specify placement and do not predict magnification.
Usage: Run make model droplet-lens or make render droplet-lens from the repository root.
Outputs: Populate the shared Blender scene and log the measured fit for all three variants before saving the dry scene. The
    opening stays dry, so the picture never shows how a drop changes the letter.
Failure: Raise ValueError when a coin, a mark, a drop or the cap does not fit the measured assembly.
Used by: The per-lab workspace prepared by tools/build.py and loaded by tools/studio.py.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from liquids import liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _turned(name, profile, place, finish):
    """Turn a closed radial section into a round part whose first and last points lie on the axis."""
    steps = 96
    vertices = [
        (r * cos(2 * pi * i / steps), r * sin(2 * pi * i / steps), z) for r, z in profile[1:-1] for i in range(steps)
    ]
    first, last = len(vertices), len(vertices) + 1
    vertices += [(0, 0, profile[0][1]), (0, 0, profile[-1][1])]
    rows = len(profile) - 3
    faces = [
        (row * steps + i, row * steps + (i + 1) % steps, (row + 1) * steps + (i + 1) % steps, (row + 1) * steps + i)
        for row in range(rows)
        for i in range(steps)
    ]
    faces += [(first, (i + 1) % steps, i) for i in range(steps)]
    faces += [(rows * steps + i, rows * steps + (i + 1) % steps, last) for i in range(steps)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = place
    part.data.materials.append(finish)
    return part


def _drop(x, z, radius, height, water):
    """Build a spherical cap with a flat contact face and a rounded water-air boundary."""
    sphere_radius = (radius**2 + height**2) / (2 * height)
    segments = 48
    # Include the exact contact ring and a single peak so the measured cap has its given size.
    vertices = []
    for ring in range(12):
        dz = height * ring / 12
        level_radius = sqrt(sphere_radius**2 - (sphere_radius - height + dz) ** 2)
        vertices.extend(
            (level_radius * cos(2 * pi * i / segments), level_radius * sin(2 * pi * i / segments), dz)
            for i in range(segments)
        )
    peak = len(vertices)
    vertices.append((0, 0, height))
    faces = [tuple(reversed(range(segments)))]
    for ring in range(11):
        start = ring * segments
        faces.extend(
            (start + i, start + (i + 1) % segments, start + (i + 1) % segments + segments, start + i + segments)
            for i in range(segments)
        )
    start = 11 * segments
    faces.extend((start + i, start + (i + 1) % segments, peak) for i in range(segments))
    mesh = bpy.data.meshes.new("Water drop cap")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    drop = bpy.data.objects.new("Water drop", mesh)
    bpy.context.collection.objects.link(drop)
    drop.location = (x, 0, z)
    drop.data.materials.append(water)
    for face in mesh.polygons[1:]:
        face.use_smooth = True
    return drop


def _bounds(obj):
    """Measure finished mesh bounds in bench coordinates."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(corner) for corner in evaluated.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners, strict=True))


def _check_fit(d, paper, coins, plastic, marks):
    """Check that the stack is level and leaves both test marks visible from above."""
    plastic_x, plastic_y, (bottom, top) = _bounds(plastic)
    paper_x, _, (_, paper_top) = _bounds(paper)
    for coin in coins:
        (x0, x1), (y0, y1), (low, high) = _bounds(coin)
        if not (
            isclose(low, paper_top, abs_tol=1e-5)
            and isclose(high, bottom, abs_tol=1e-5)
            and paper_x[0] < x0 < x1 < paper_x[1]
            and plastic_x[0] < x0
            and x1 < plastic_x[1]
            and plastic_y[0] < y0 < y1 < plastic_y[1]
        ):
            raise ValueError("Seat the plastic flat on both coins")
    left, right = _bounds(coins[0])[0][1], _bounds(coins[1])[0][0]
    for mark in marks:
        (x0, x1), (y0, y1), (low, high) = _bounds(mark)
        if not (
            left < x0 < x1 < right
            and plastic_y[0] < y0 < y1 < plastic_y[1]
            and isclose(low, paper_top, abs_tol=1e-5)
            and high < bottom
        ):
            raise ValueError("Keep both marks inside the viewing area between the coins")
    if not isclose(bottom - paper_top, d["coin"][1], abs_tol=1e-5):
        raise ValueError("The matched coins set the air gap")
    measured_spacing = marks[1].location.x - marks[0].location.x
    if not isclose(measured_spacing, d["letter_spacing"], abs_tol=1e-5):
        raise ValueError("Keep the two marks one set distance apart")
    print(
        f"Dry control: air gap {bottom - paper_top:.2f} cm, marks {measured_spacing:.2f} cm apart, "
        f"coins {right - left:.2f} cm apart"
    )
    return top


def _table_gap(bounds, point):
    """Measure the distance from a point on the table to a rectangle."""
    away = [max(low - value, 0, value - high) for (low, high), value in zip(bounds[:2], point, strict=True)]
    return sqrt(away[0] ** 2 + away[1] ** 2)


def _water_cap(d, paper, plastic, water):
    """Stand an upturned bottle cap full of water on the table beside the paper."""
    size = d["cap"]
    radius, height, wall = size["diameter"] / 2, size["height"], size["wall"]
    inner, level = radius - wall, size["water"]
    x, y = d["cap_position"]
    if _table_gap(_bounds(paper), (x, y)) <= radius:
        raise ValueError("Keep the cap off the paper")
    wall_line = [
        (0, 0),
        (radius - 0.08, 0),
        (radius, 0.08),
        (radius, height),
        (inner, height),
        (inner, wall),
        (0, wall),
    ]
    _turned("Bottle cap", wall_line, (x, y, 0), plastic)
    # A small gap keeps the water clear of the wall.
    _turned(
        "Water", [(0, wall + 0.01), (inner - 0.01, wall + 0.01), (inner - 0.01, level), (0, level)], (x, y, 0), water
    )


def assemble() -> None:
    """Check the dry and wet assemblies and keep the dry one for the opening illustration."""
    d = dimensions()
    desk = material("Blue grey tabletop", (0.16, 0.36, 0.42), (2, 14, 14), 0.02, 0.65)
    white = material("Warm white paper", (0.93, 0.89, 0.82), (16, 16, 16), 0.003)
    copper = material("Copper coin", (0.72, 0.36, 0.14), (22, 22, 22), 0.006, 0.3)
    ink = material("Black ink", (0.02, 0.02, 0.025), (12, 12, 12), 0)
    lid = material("Coral plastic", (0.78, 0.16, 0.1), (20, 20, 20), 0.003)
    water = material("Clear water", (0.98, 1, 1), (6, 6, 6), 0, 0.045)
    liquid(water, (0.42, 0.76, 0.98), ripple=0, transmission=0.6)
    clear = material("Clear packaging plastic", (0.9, 0.97, 1), (7, 7, 7), 0, 0.14)
    # A faint tint keeps the sheet visible over white paper.
    liquid(clear, (0.66, 0.87, 0.97), ripple=0, index=1.47, transmission=1)

    paper_z = d["paper"][2]
    diameter, thickness = d["coin"]
    box("Tabletop", (0, 0, -0.5), (80, 80, 1), desk, 0)
    paper = box("Sheet with matching letters", (0, 0, paper_z / 2), d["paper"], white, 0)
    r = diameter / 2
    # A raised rim and a sunken field make the two supports read as coins.
    face = [(0, 0), (r - 0.03, 0), (r, 0.03), (r, thickness - 0.03), (r - 0.03, thickness), (r - 0.13, thickness)]
    face += [(r - 0.16, thickness - 0.03), (0, thickness - 0.03)]
    coins = [_turned("Coin", face, (side * d["coin_spacing"] / 2, 0, paper_z), copper) for side in (-1, 1)]
    plastic = box("Flat clear plastic", (0, 0, paper_z + thickness + d["plastic"][2] / 2), d["plastic"], clear, 0.012)

    left_mark = -d["letter_spacing"] / 2
    marks = []
    for x in (left_mark, -left_mark):
        # The same small ring stands in for each handwritten lowercase o.
        bpy.ops.mesh.primitive_torus_add(
            location=(x, 0, paper_z + 0.003), major_radius=d["letter_diameter"] / 2 - 0.03, minor_radius=0.03
        )
        mark = bpy.context.object
        mark.scale.z = 0.1
        mark.data.materials.append(ink)
        marks.append(mark)
    bpy.context.view_layer.update()
    plastic_top = _check_fit(d, paper, coins, plastic, marks)
    single, joined = d["drops"][1:]
    if d["drops"][0] != [0, 0] or not (0 < single[0] < joined[0] and 0 < single[1] < joined[1]):
        raise ValueError("Use a dry control and two successively larger droplet profiles")
    for variant, (radius, height) in ((1, single), (2, joined)):
        cap = _drop(left_mark, plastic_top, radius, height, water)
        bpy.context.view_layer.update()
        (x0, x1), (y0, y1), (low, high) = _bounds(cap)
        (left_x0, left_x1), (left_y0, left_y1), _ = _bounds(marks[0])
        if not (
            _bounds(coins[0])[0][1] < x0 < left_x0 < left_x1 < x1 < _bounds(marks[1])[0][0]
            and y0 < left_y0 < left_y1 < y1
            and radius < d["plastic"][1] / 2
            and isclose(low, plastic_top, abs_tol=1e-5)
            and isclose(x1 - x0, 2 * radius, abs_tol=1e-5)
            and isclose(high - low, height, abs_tol=1e-5)
        ):
            raise ValueError("Keep the drop entirely on the plastic above just the left mark")
        print(f"{variant} drop(s): {x1 - x0:.2f} cm diameter × {high - low:.2f} cm high, seated on plastic")
        bpy.data.objects.remove(cap, do_unlink=True)
    _water_cap(d, paper, lid, water)

    light((-5, -4, 12), (0, 0, 0), 620, 9)
    light((6, 10, 10), (0, 0, 0), 460, 7)
