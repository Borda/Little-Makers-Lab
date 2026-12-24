"""Model a clear water tank with a removable baffle and two track marks.

Purpose: Check the width of the bypass channels and the placement of the observation mark for a family experiment.
Scope: Use the dimensions in centimetres supplied by the studio to build a level tub at the start of its run.
    The clay rolls are drawn as rounded bars. The water surface is flat. No waves, friction or hand movements are simulated.
Usage: Run make model tank-baffle or make render tank-baffle at the project root.
Outputs: Add the table, marked tub, water, centred lid and its clay to the Blender scene. Print measurements for each setup.
Failure: Raise ValueError if the tank, marks, water or baffle fail the fit checks before the scene is saved.
Used by: The local Blender studio in tools/studio.py for standalone and collected editions.
"""

import bpy
from basin import molded_basin, shallow_fill
from geometry import check_length, mesh_bounds
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _surface(d, offset, finish):
    """Leave an opening in the still water exactly where the upright lid passes through."""
    length, width, _ = d["tub"]
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    vertices = [(x * length / 2, y * width / 2, d["water"]) for x, y in corners]
    faces = [(0, 1, 2, 3)]
    if offset is not None:
        span, _, thickness = d["lid"]
        vertices.extend((offset + x * thickness / 2, y * span / 2, d["water"]) for x, y in corners)
        faces = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    mesh = bpy.data.meshes.new("Water surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    water = bpy.data.objects.new("Still water", mesh)
    bpy.context.collection.objects.link(water)
    mesh.materials.append(finish)
    return water


def assemble() -> None:
    """Check all three lid positions, including removal, and show the middle divider."""
    d = dimensions()
    length, width, height = d["tub"]
    wall = d["wall"]
    span, rise, thick = d["lid"]
    roll, clay = d["clay"]
    if not 0 < clay < d["water"] == d["mark"] < height < rise <= span < width:
        raise ValueError(
            "Fill to the mark, cover the clay and use a lid taller than the tub and narrower than its opening"
        )
    if roll != span:
        raise ValueError("Roll the clay as long as the foot of the lid")
    if min(wall, thick, d["shift"], d["travel"]) <= 0 or d["shift"] + thick / 2 >= length / 2:
        raise ValueError("Check wall thickness, travel and room beside the shifted lid")

    plastic = material("Clear blue plastic", (0.2, 0.58, 0.73), (1, 1, 1), 0.003, 0.21)
    clear_wall(plastic)
    corner = 0.45
    tub = molded_basin(length, width, wall, wall, height, corner, plastic)
    tub.location.z = -wall
    bpy.context.view_layer.update()
    # Probe the plain sections of the molded shell away from the rollover and corners.
    _, floor, _, _ = tub.ray_cast((0, 0, wall + 0.5), (0, 0, -1))
    _, front_inside, _, _ = tub.ray_cast((0, 0, wall + 0.5), (0, -1, 0))
    _, right_inside, _, _ = tub.ray_cast((0, 0, wall + 0.5), (1, 0, 0))
    bottom = floor.z - wall
    top = mesh_bounds(tub)[2][1]

    tape = material("Yellow tape", (1, 0.84, 0.025), (5, 5, 5), 0.009)
    front = -width / 2 - wall
    mark = box("Wave mark", (length / 2 - 1.6, front - 0.01, d["mark"] + 0.4), (3, 0.02, 0.8), tape, 0)
    start, stop = [
        box("Track", (length / 2 + wall + dx, front - 1.65, -wall + 0.01), (0.85, 2.8, 0.02), tape, 0)
        for dx in (0, d["travel"])
    ]
    check_length("Track", mesh_bounds(stop)[0][0] - mesh_bounds(start)[0][0], d["travel"])
    check_length("Start", sum(mesh_bounds(start)[0]) / 2, right_inside.x + wall)
    check_length("Tape contact", mesh_bounds(mark)[1][1], front_inside.y - wall)
    check_length("Tape edge", mesh_bounds(mark)[2][0] - bottom, d["mark"])
    check_length("Rim", top - bottom, height)

    blue = material("Water", (0.014, 0.32, 0.68), (0.8, 0.8, 1), 0.05, 0.18)
    liquid(blue)
    orange = material("Mandarin lid", (1, 0.19, 0.033), (8, 8, 8), 0.005, 0.34)
    for offset in (None, d["shift"], 0):
        pool = _surface(d, offset, blue)
        (x0, x1), (y0, y1), (_, level) = mesh_bounds(pool)
        check_length("Left wall", x0, -right_inside.x)
        check_length("Right wall", x1, right_inside.x)
        check_length("Near wall", y0, front_inside.y)
        check_length("Far wall", y1, -front_inside.y)
        check_length("Depth", level - bottom, d["water"])
        area = sum(face.area for face in pool.data.polygons)
        check_length("Exposed area (cm²)", area, length * width - (0 if offset is None else span * thick))
        if offset is None:
            print(f"Open tank: {x1 - x0:g} × {y1 - y0:g} cm, depth {level - bottom:g} cm, surface {area:g} cm²")
        else:
            lid = box("Standing lid", (offset, 0, rise / 2), (thick, span, rise), orange, 0.075)
            (a, b), (c, e), (foot, top) = mesh_bounds(lid)
            check_length("Lid on floor", foot, bottom)
            check_length("Grip above rim", top - mesh_bounds(tub)[2][1], rise - height)
            check_length("Lid location", (a + b - x0 - x1) / 2, offset)
            check_length("Thickness", b - a, thick)
            check_length("Near gap", c - y0, (width - span) / 2)
            check_length("Far gap", y1 - e, (width - span) / 2)
            print(f"Lid at {offset:g} cm: gaps {c - y0:g}/{y1 - e:g} cm, exposed water {area:g} cm²")
            if offset:
                bpy.data.objects.remove(lid, do_unlink=True)
        bpy.data.objects.remove(pool, do_unlink=True)

    # The opaque lid hides its submerged part within the rounded optical water volume.
    shallow_fill(length, width, bottom, d["water"], corner, blue)
    putty = material("Ochre clay", (0.65, 0.29, 0.095), (5, 5, 5), 0.052)
    for side in (-1, 1):
        foot = box("Clay roll", (side * (thick + clay) / 2, 0, clay / 2), (clay, roll, clay), putty, clay * 0.42)
        (a, b), (c, e), (low, high) = mesh_bounds(foot)
        check_length("Clay on floor", low, bottom)
        check_length("Clay height", high - low, clay)
        check_length("Clay against lid", min(abs(a), abs(b)), thick / 2)
        check_length("Clay length", e - c, roll)
    table = material("Walnut", (0.23, 0.114, 0.065), (0.18, 5, 6), 0.021)
    box("Table", (0, 0, -wall - 1), (125, 125, 2), table, 0.1)
    light((-20, -14, 30), (0, 0, 2), 9800, 22)
    light((22, 14, 26), (0, 0, 2), 6400, 15)
