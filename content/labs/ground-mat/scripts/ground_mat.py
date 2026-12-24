"""Build the three lidded ice bowls and check their contact with the tray and mats.

Purpose: Give the illustrator the room-temperature tray, removable layers and identical closed bowls.
Scope: Read centimetres from the geometry file. Show matching cube geometry and layer thickness without simulating melting. The tray stands in for a common ground surface.
Usage: Run make model ground-mat or make render ground-mat from the repository root.
Outputs: Add the bowl and lid meshes, lettered stickers, cubes, supports and shared tray to the scene and report their fit.
Failure: Uneven or overlapping mount geometry, or inadequate lid and ice clearance, invalidates the model.
Used by: The local Blender artwork preparation for the ground mat experiment.
"""

from math import atan2, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _round_part(name: str, origin: tuple, profile: list[tuple], plastic):
    """Spin a closed bowl or lid profile and cap both discs."""
    sides = 80
    angles = [2 * pi * step / sides for step in range(sides)]
    vertices = [(radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces = [tuple(reversed(range(sides)))]
    for level in range(len(profile) - 1):
        row = level * sides
        faces.extend(
            (row + i, row + (i + 1) % sides, row + sides + (i + 1) % sides, row + sides + i) for i in range(sides)
        )
    faces.append(tuple(range(len(vertices) - sides, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.location = origin
    mesh.materials.append(plastic)
    for polygon in mesh.polygons[1:-1]:
        polygon.use_smooth = True
    rim = shape.modifiers.new("Moulded edges", "BEVEL")
    rim.width = 0.025
    rim.segments = 3
    return shape


def _sticker(d: dict, tag: str, origin: tuple, paper, ink) -> None:
    """Put a round lettered sticker flat on the sloping front of one bowl."""
    slope = d["lid_radius"] - 0.16 - d["bowl_radius"]
    height = d["bowl_height"] * 0.48
    tilt = atan2(slope, d["bowl_height"])
    reach = d["bowl_radius"] + slope * height / d["bowl_height"]
    x, y, z = origin
    turn = (pi / 2 + tilt, 0, 0)
    for offset, kind in ((0.02, "Sticker"), (0.045, "Letter")):
        place = (x, y - reach - offset * cos(tilt), z + height - offset * sin(tilt))
        if kind == "Sticker":
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=64, radius=d["sticker_radius"], depth=0.04, location=place, rotation=turn
            )
        else:
            bpy.ops.object.text_add(location=place, rotation=turn)
        part = bpy.context.object
        part.name = f"{kind} {tag}"
        if kind == "Letter":
            part.data.body, part.data.size = tag, 1.9
            part.data.align_x, part.data.align_y = "CENTER", "CENTER"
        part.data.materials.append(paper if kind == "Sticker" else ink)


def _check_fit(d: dict, bowl, lid, cubes: list, pad, tray) -> None:
    """Check the evaluated flat contacts and keep both cubes within the bowl."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Read world limits including rounded edges."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    (x0, x1), (y0, y1), (base, top) = bounds(bowl)
    (x_min, x_max), (y_min, y_max), (_, floor) = bounds(tray)
    support = floor
    if pad is not None:
        (pad_l, pad_r), (pad_n, pad_f), (bottom, support) = bounds(pad)
        if not (
            x_min < pad_l <= x0 < x1 <= pad_r < x_max
            and y_min < pad_n <= y0 < y1 <= pad_f < y_max
            and isclose(bottom, floor, abs_tol=0.00001)
            and isclose(support - bottom, d["pad_height"], abs_tol=0.00001)
        ):
            raise ValueError("The rectangular mat must support the bowl and fit the tray")
    (_, _), (_, _), (lid_base, _) = bounds(lid)
    if not (isclose(base, support, abs_tol=0.00001) and isclose(top, lid_base, abs_tol=0.00001)):
        raise ValueError("The bowl and lid must sit flush")
    r, wall = d["bowl_radius"], d["wall"]
    previous_end = -float("inf")
    for cube in cubes:
        (left, right), (near, far), (ice_bottom, ice_top) = bounds(cube)
        corner = max(
            Vector((x - bowl.location.x, y - bowl.location.y)).length for x in (left, right) for y in (near, far)
        )
        if not (
            left > previous_end
            and corner < r - wall
            and isclose(ice_bottom, base + wall, abs_tol=0.00001)
            and ice_top < lid_base
        ):
            raise ValueError("Both cubes must clear the lid and each other and sit on the bowl floor")
        previous_end = right
    print(
        f"Bowl fit verified: {support - floor:g} cm layer, {2 * r:g} cm base, "
        f"{lid_base - ice_top:.2f} cm clearance above ice"
    )


def assemble() -> None:
    """Place equal bowls on bare metal, cardboard and foam."""
    d = dimensions()
    aluminum = material("Brushed blue steel", (0.33, 0.40, 0.47), (2, 34, 24), 0.017, 0.36)
    aluminum.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.62
    card = material("Corrugated carton", (0.55, 0.31, 0.14), (3, 5, 24), 0.046)
    foam = material("Coral camping foam", (0.80, 0.20, 0.12), (15, 15, 18), 0.077)
    bowl_color = material("Translucent turquoise plastic", (0.031, 0.50, 0.63), (10, 10, 11), 0.004, 0.38)
    lid_color = material("Clear bowl lid", (0.65, 0.91, 0.87), (15, 15, 15), 0.002, 0.14)
    lid_color.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.87
    ice = material("Ice cubes", (0.69, 0.90, 0.96), (1.4, 1.4, 1.4), 0.023, 0.23)
    ice.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.34
    paper = material("White paper sticker", (0.93, 0.93, 0.90), (1, 1, 1), 0.002)
    ink = material("Black marker ink", (0.01, 0.02, 0.04), (1, 1, 1), 0.002)
    length, width = d["tray_length"], d["tray_width"]
    tray = box("Common metal tray", (0, 0, -0.15), (length, width, 0.3), aluminum, 0.13)
    for side in (-1, 1):
        box("Tray long rim", (0, side * (width / 2 - 0.18), 0.32), (length, 0.36, 0.94), aluminum, 0.16)
        box("Tray end rim", (side * (length / 2 - 0.18), 0, 0.32), (0.36, width, 0.94), aluminum, 0.16)
    radius, height, wall = d["bowl_radius"], d["bowl_height"], d["wall"]
    lid_radius, ice_size = d["lid_radius"], d["ice_size"]
    for index, (tag, pad_color) in enumerate(zip(("A", "B", "C"), (None, card, foam))):
        x = (index - 1) * d["spacing"]
        thickness = d["pad_height"] if pad_color else 0
        pad = None
        if pad_color:
            size = d["pad_width"]
            pad = box(f"Mat {tag}", (x, 0, thickness / 2), (size, size, thickness), pad_color, 0.12)
        top_radius = lid_radius - 0.16
        profile = [(radius, 0), (top_radius, height), (top_radius - wall, height), (radius - wall, wall)]
        bowl = _round_part(f"Bowl {tag}", (x, 0, thickness), profile, bowl_color)
        lid = _round_part(
            f"Lid {tag}",
            (x, 0, thickness + height),
            [(lid_radius, 0), (lid_radius, 0.15), (lid_radius - 0.21, 0.26), (lid_radius - 0.42, 0.13)],
            lid_color,
        )
        cubes = [
            box(
                f"Cube {tag}",
                (x + side * (ice_size / 2 + 0.1), 0, thickness + wall + ice_size / 2),
                (ice_size, ice_size, ice_size),
                ice,
                0.19,
            )
            for side in (-1, 1)
        ]
        _sticker(d, tag, (x, 0, thickness), paper, ink)
        _check_fit(d, bowl, lid, cubes, pad, tray)
    surface = material("Matte sand table", (0.58, 0.42, 0.29), (0.45, 7, 12), 0.009)
    box("Table", (0, 0, -1.3), (170, 140, 2), surface, 0.20)
    light((-20, -16, 32), (0, 0, 2), 12500, 25)
    light((17, 16, 23), (0, 0, 2), 6500, 22)
