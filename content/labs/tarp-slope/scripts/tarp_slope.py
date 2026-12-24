"""Build the small roof on plug-together bricks in its tray and check each slope.

Purpose: Give the illustrator a realistic tabletop view of the roof a child sets up alone.
Scope: Read centimetres from the lab geometry file. A rigid card wrapped in wipe-clean cloth rests on the brick studs. The assembly checks the slope, the contacts and the clearance inside the tray for every number of extra bricks.
Usage: Run make model tarp-slope or make render tarp-slope from the repository root.
Outputs: Add the roof, bricks and tray to the Blender scene. Report the edge heights and clearances for all settings.
Failure: A roof that misses its bricks, cuts into them or leaves the tray stops publication of the scene.
Used by: The local model and realistic artwork preparation for the tarp slope lab.
"""

from math import atan, isclose

import bpy
from garden import picnic_table
from mathutils import Vector
from studio import box, dimensions, material


def _stud_offsets(d: dict) -> tuple:
    """Give the distances of both stud rows from the middle of a brick."""
    return -d["brick_side"] / 4, d["brick_side"] / 4


def _tower(d: dict, x: float, y: float, count: int, base, extra) -> list:
    """Stack bricks with their studs and paint every brick above the first in the second colour."""
    parts = []
    height = d["brick_height"]
    for level in range(count):
        paint = extra if level else base
        size = (d["brick_side"], d["brick_side"], height - 0.02)
        parts.append(box("Plug-together brick", (x, y, (level + 0.5) * height), size, paint, 0.04))
        for dx in _stud_offsets(d):
            for dy in _stud_offsets(d):
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=40,
                    radius=d["stud_diameter"] / 2,
                    depth=d["stud_height"],
                    location=(x + dx, y + dy, (level + 1) * height + d["stud_height"] / 2),
                )
                stud = bpy.context.object
                stud.name = "Brick stud"
                stud.data.materials.append(paint)
                parts.append(stud)
    return parts


def _roof(d: dict, extra: int, cloth, edge, card):
    """Wrap the cloth around the card and rest it on the low and the high studs."""
    half_width = d["width"] / 2
    middle = d["brick_reach"] - d["brick_side"] / 2
    reach = _stud_offsets(d)[1] + d["stud_diameter"] / 2
    # The rising underside touches the outer rim of the low studs and the inner rim of the high studs.
    low = Vector((-middle - reach, 0, d["brick_height"] + d["stud_height"]))
    high = Vector((middle - reach, 0, (1 + extra) * d["brick_height"] + d["stud_height"]))
    pitch = atan((high.z - low.z) / (high.x - low.x))
    axis = (high - low).normalized()
    normal = Vector((-axis.z, 0, axis.x))
    thickness = d["card_thickness"] + d["cover_thickness"]
    start = low - axis * (d["length"] / 2 + low.x)
    panel = box(
        "Card backing",
        start + axis * (d["length"] / 2) + normal * (d["card_thickness"] / 2),
        (d["length"] - 0.04, d["width"] - 0.04, d["card_thickness"]),
        card,
        0.055,
    )
    panel.rotation_euler.y = -pitch
    rim = ((0, -half_width), (d["length"], -half_width), (d["length"], half_width), (0, half_width))
    vertices = [start + axis * offset + normal * thickness + Vector((0, y, 0)) for offset, y in rim]
    vertices += [vertex - normal * thickness for vertex in vertices]
    mesh = bpy.data.meshes.new("Cloth skin")
    mesh.from_pydata(vertices, [], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    mesh.update()
    tarp = bpy.data.objects.new("Taut coated fabric", mesh)
    bpy.context.collection.objects.link(tarp)
    mesh.materials.append(cloth)
    mesh.materials.append(edge)
    for polygon in mesh.polygons[1:]:
        polygon.material_index = 1
    return tarp, panel


def _check_slope(d: dict, tarp, studs: list, extra: int) -> None:
    """Check the roof size, its contact with the studs and its place inside the tray."""
    bpy.context.view_layer.update()
    points = [tarp.matrix_world @ vertex.co for vertex in tarp.data.vertices]
    low, high, far = points[4:7]
    if not (
        isclose((high - low).length, d["length"], abs_tol=0.0001)
        and isclose((far - high).length, d["width"], abs_tol=0.0001)
    ):
        raise ValueError("The roof does not match its listed size")
    slope = (high.z - low.z) / (high.x - low.x)
    ends: dict[bool, list[float]] = {False: [], True: []}
    for stud in studs:
        top = stud.location.z + d["stud_height"] / 2
        for side in (-1, 1):
            x = stud.location.x + side * d["stud_diameter"] / 2
            ends[stud.location.x > 0].append(low.z + slope * (x - low.x) - top)
    # Lower studs sit inside the bricks of a tower. Only the top ones can come near the roof.
    gaps = [min(values) for values in ends.values()]
    if not all(isclose(gap, 0, abs_tol=0.001) for gap in gaps):
        raise ValueError(f"The roof does not rest on both ends: {gaps} cm gaps")
    clearance = min(
        min(d["tray_length"] / 2 - 0.25 - abs(point.x), d["tray_width"] / 2 - 0.25 - abs(point.y)) for point in points
    )
    if clearance <= 0 or low.z <= 0:
        raise ValueError("The tray must catch drips without touching the roof")
    print(
        f"Slope with {extra} extra: edges {low.z:.2f}/{high.z:.2f} cm above the tray, {clearance:.2f} cm inside the rim"
    )


def assemble() -> None:
    """Check every setting and show the steepest one."""
    d = dimensions()
    cloth = material("Turquoise coated weave", (0.03, 0.42, 0.38), (17, 17, 18), 0.016, 0.39)
    edge = material("Dark bound hem", (0.014, 0.16, 0.16), (16, 16, 22), 0.017)
    card = material("Card core", (0.48, 0.26, 0.11), (13, 19, 20), 0.021)
    enamel = material("Ivory tray", (0.87, 0.78, 0.61), (6, 6, 12), 0.008, 0.32)
    red = material("Red brick plastic", (0.72, 0.07, 0.04), (6, 6, 12), 0.004, 0.25)
    yellow = material("Yellow brick plastic", (0.92, 0.55, 0.04), (6, 6, 12), 0.004, 0.25)
    ink = material("Black marker ink", (0.01, 0.015, 0.02), (6, 6, 12), 0.004, 0.5)
    tray_len, tray_width = d["tray_length"], d["tray_width"]
    box("Tray floor", (0, 0, -0.15), (tray_len, tray_width, 0.3), enamel, 0.14)
    for side in (-1, 1):
        box("Tray long rim", (0, side * (tray_width / 2 - 0.12), 0.33), (tray_len, 0.24, 0.92), enamel, 0.11)
        box("Tray end rim", (side * (tray_len / 2 - 0.12), 0, 0.33), (0.24, tray_width, 0.92), enamel, 0.11)
    x = d["brick_reach"] - d["brick_side"] / 2
    y = (d["width"] - d["brick_side"]) / 2
    for extra in d["extra_bricks"]:
        parts = []
        for side in (-1, 1):
            parts += _tower(d, -x, side * y, 1, red, yellow)
            parts += _tower(d, x, side * y, 1 + extra, red, yellow)
        tarp, panel = _roof(d, extra, cloth, edge, card)
        _check_slope(d, tarp, [part for part in parts if part.name.startswith("Brick stud")], extra)
        if extra != d["extra_bricks"][-1]:
            for part in (*parts, tarp, panel):
                bpy.data.objects.remove(part, do_unlink=True)
    # The centre dot is the common place for the drops in the activity and the vector artwork.
    corners = [tarp.data.vertices[index].co for index in range(4)]
    middle = sum(corners, Vector()) / 4
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.4, depth=0.03, location=middle)
    dot = bpy.context.object
    dot.name = "Drop mark"
    dot.rotation_euler.y = panel.rotation_euler.y
    dot.data.materials.append(ink)
    picnic_table(-0.3, 13)
