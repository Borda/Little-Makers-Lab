"""Build the hanging card figure, its card hanger and two slanting cord guides.

Purpose: Check the guides and their patches against the back of the cutout and fit two cords tied
    to a punched card hanger.
Scope: Dimensions are nominal centimetres. The opening scene shows the static assembly from
    the back, where the straws and their mirrored slants remain visible.
Usage: Run make model climbing-figure from the repository root.
Outputs: Add the card, straws, patches, cords, handles and hanger to Blender and report clearances and angles.
Failure: Raise ValueError if the guides or patches overhang or touch, a cord or a hole cannot fit,
    or there is too little free length.
Used by: tools/studio.py for standalone geometry checks and illustrated lab builds.
"""

from itertools import pairwise
from math import cos, pi, radians, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

# Right half of the card figure as fractions of its width and height, from the crown to the crotch.
PROFILE = [
    (0.000, 0.500),
    (0.110, 0.480),
    (0.180, 0.405),
    (0.190, 0.320),
    (0.150, 0.240),
    (0.170, 0.190),
    (0.300, 0.200),
    (0.430, 0.195),
    (0.495, 0.130),
    (0.480, 0.050),
    (0.400, 0.015),
    (0.345, -0.040),
    (0.335, -0.150),
    (0.355, -0.300),
    (0.370, -0.430),
    (0.310, -0.495),
    (0.170, -0.495),
    (0.105, -0.430),
    (0.070, -0.310),
    (0.000, -0.265),
]


def silhouette(steps: int = 6) -> list[tuple[float, float]]:
    """Round the profile through its points and mirror it into one closed outline."""
    loop = PROFILE + [(-x, z) for x, z in PROFILE[-2:0:-1]]
    n = len(loop)
    points = []
    for i in range(n):
        a, b, c, d = (loop[(i + k) % n] for k in (-1, 0, 1, 2))
        for j in range(steps):
            t = j / steps
            x, y = (
                0.5
                * (
                    2 * b[k]
                    + (c[k] - a[k]) * t
                    + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t**2
                    + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t**3
                )
                for k in (0, 1)
            )
            points.append((x, y))
    return points


def figure(width: float, height: float, depth: float, elevation: float, finish: bpy.types.Material) -> None:
    """Extrude a single recognisable cutout with a wide back for the two guides."""
    outline = silhouette()
    n = len(outline)
    vertices = [(width * x, y, elevation + height * z) for y in (-depth / 2, depth / 2) for x, z in outline]
    sides = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    mesh = bpy.data.meshes.new("Card silhouette")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *sides])
    obj = bpy.data.objects.new("Card figure", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def straw(tip: Vector, foot: Vector, inner: float, outer: float, finish: bpy.types.Material) -> None:
    """Create the open round guide along its tilted axis."""
    sides = 24
    u = Vector((0, 1, 0))
    v = (tip - foot).normalized().cross(u)
    rings = [(tip, outer), (foot, outer), (foot, inner), (tip, inner)]
    vertices = [
        tuple(origin + radius * (cos(tau * i / sides) * u + sin(tau * i / sides) * v))
        for origin, radius in rings
        for i in range(sides)
    ]
    faces = [
        (r * sides + i, r * sides + (i + 1) % sides, ((r + 1) % 4) * sides + (i + 1) % sides, ((r + 1) % 4) * sides + i)
        for r in range(4)
        for i in range(sides)
    ]
    mesh = bpy.data.meshes.new("Open drinking straw")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Open drinking straw", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def cord(path: list[Vector], radius: float, finish: bpy.types.Material) -> None:
    """Join the fixed top, both bore openings and the loose tail."""
    curve = bpy.data.curves.new("Cotton cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for vertex, point in zip(spline.points, path):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new("Cotton cord", curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def patch(centre: Vector, angle: float, size: list[float], straw_width: float, finish: bpy.types.Material) -> None:
    """Bend a card strip over one straw and lay both glued ends on the back."""
    length, width = size
    rise = straw_width + 0.06
    profile = [(-length / 2, 0), (-0.75, 0), (-0.3, rise), (0.3, rise), (0.75, 0), (length / 2, 0)]
    vertices = [(u, -lift, v) for v in (-width / 2, width / 2) for u, lift in profile]
    n = len(profile)
    mesh = bpy.data.meshes.new("Card patch")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 1 + n, i + n) for i in range(n - 1)])
    obj = bpy.data.objects.new("Card patch", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location, obj.rotation_euler.y = centre, angle
    obj.data.materials.append(finish)
    obj.modifiers.new("Card", "SOLIDIFY").thickness = 0.05


def hanger(d: dict, y: float, finish: bpy.types.Material) -> tuple[float, float]:
    """Fold the strip over the pencil, punch its holes and return the heights of the holes and the lower edge."""
    length, width = d["hanger"]
    around = d["pencil"][1] / 2 + 0.05
    flag = (width - pi * around) / 2
    edge = d["support_height"] - flag
    card = 0.14
    sheet = box("Hanger", (0, y, d["support_height"] - flag / 2), (length, card, flag), finish, 0.02)
    hole = edge + d["hole_edge"]
    for position in d["hanger_holes"]:
        bpy.ops.mesh.primitive_cylinder_add(
            radius=d["hole_diameter"] / 2, depth=1, location=(position - length / 2, y, hole), rotation=(pi / 2, 0, 0)
        )
        punch = bpy.context.object
        cutter = sheet.modifiers.new("Punched hole", "BOOLEAN")
        cutter.object, cutter.operation = punch, "DIFFERENCE"
        bpy.context.view_layer.objects.active = sheet
        if len(sheet.modifiers) > 1:
            bpy.ops.object.modifier_move_up(modifier=cutter.name)
        bpy.ops.object.modifier_apply(modifier=cutter.name)
        bpy.data.objects.remove(punch, do_unlink=True)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=around, depth=length, location=(0, y, d["support_height"]), rotation=(0, pi / 2, 0)
    )
    bpy.context.object.name = "Fold over the pencil"
    bpy.context.object.data.materials.append(finish)
    inner = d["hanger_holes"][2] - d["hanger_holes"][1]
    centred = all(abs(a + b - length) < 0.001 for a, b in zip(d["hanger_holes"], reversed(d["hanger_holes"])))
    if inner != d["anchor_spacing"] or not centred:
        raise ValueError("The inner holes must sit in the middle at the cord spacing")
    if d["hole_diameter"] <= 2 * d["cord_diameter"] or hole >= d["support_height"] - around:
        raise ValueError("The cord cannot pass through a hole below the pencil")
    print(f"Hanger: {flag:.2f} cm of doubled card below the pencil axis, inner holes {inner} cm apart")
    return hole, edge


def assemble() -> None:
    """Set the mirrored tubes and route separate cords through both bores."""
    d = dimensions()
    width, height, thickness = d["figure"]
    elevation = d["figure_centre_height"]
    inner, outer = d["straw_inner_diameter"] / 2, d["straw_outer_diameter"] / 2
    radius = d["cord_diameter"] / 2
    half = d["straw_length"] / 2
    angle = radians(d["straw_angle"])
    spread = d["straw_spacing"] / 2
    rise = elevation + d["straw_centre_rise"]
    h = d["support_height"]
    pencil_length, pencil_width = d["pencil"]
    y = -thickness / 2 - outer
    body = material("Orange painted card", (0.80, 0.33, 0.10), (22, 23, 24), 0.008)
    blue = material("Blue plastic straw", (0.05, 0.36, 0.68), (9, 10, 11), 0.003)
    yarn = material("Violet cotton", (0.075, 0.035, 0.32), (30, 30, 27), 0.004)
    green = material("Green card", (0.10, 0.45, 0.22), (22, 22, 22), 0.006)
    pencil = material("Beech pencil", (0.68, 0.31, 0.066), (17, 15, 15), 0.006)
    stage = material("Cool studio surface", (0.74, 0.84, 0.82), (13, 14, 15), 0.005)
    worktop = material("Pale maple table", (0.72, 0.50, 0.29), (0.6, 6, 6), 0.004)

    # The upper ends sit close together and the outer feet stay within the wide shoulder profile.
    top_x, foot_x = spread - half * sin(angle), spread + half * sin(angle)
    tip_z, foot_z = rise + half * cos(angle), rise - half * cos(angle)
    if 2 * top_x <= 2 * outer or foot_x + outer >= 0.33 * width or radius >= inner or h <= elevation + height / 2:
        raise ValueError("Check guide separation, pencil height and cord fit")
    figure(width, height, thickness, elevation, body)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=pencil_width / 2, depth=pencil_length, location=(0, y, h), rotation=(0, radians(90), 0)
    )
    bpy.context.object.name = "Wooden pencil"
    bpy.context.object.data.materials.append(pencil)
    hole, edge = hanger(d, y, green)
    knot = edge - 0.3
    patch_reach = d["patch"][0] / 2 * cos(angle)
    if patch_reach >= spread or spread + patch_reach >= 0.4 * width:
        raise ValueError("The patches overlap or overhang the back")
    cord_path_length = 0.0
    for side in (-1, 1):
        tip, foot = Vector((side * top_x, y, tip_z)), Vector((side * foot_x, y, foot_z))
        anchor = Vector((side * d["anchor_spacing"] / 2, y, knot))
        table = Vector((side * 9, y, radius))
        path = [anchor, tip, foot, table]
        cord_path_length = sum((b - a).length for a, b in pairwise(path))
        tail = d["cord_length"] - d["knot_allowance"] - cord_path_length
        if tail <= 2 or abs(anchor.x) >= pencil_length / 2:
            raise ValueError("Two secure pencil knots and enough lower tail are required")
        path.append(table + Vector((side * tail, 0, 0)))
        straw(tip, foot, inner, outer, blue)
        cord(path, radius, yarn)
        patch(Vector((side * spread, -thickness / 2 - 0.06, rise)), side * angle, d["patch"], 2 * outer, green)
        cord([Vector((anchor.x, y - 0.2, z)) for z in (hole, knot)], radius, yarn)
        cord([Vector((anchor.x, y + 0.2, z)) for z in (hole, knot)], radius, yarn)
        cord([Vector((anchor.x, y + shift, hole)) for shift in (-0.2, 0.2)], radius, yarn)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.36, location=(anchor.x, y, knot))
        bpy.context.object.name = "Double knot"
        bpy.context.object.data.materials.append(yarn)
        length, breadth = d["handle"]
        end = path[-1].x + side * (length / 2 - 0.6)
        box("Card handle", (end, y, 0.05), (length, breadth, 0.08), green, 0.02)

    print(f"Straws {(tip - foot).length:.2f} cm at {d['straw_angle']:g}°; openings {2 * top_x:.2f} cm apart at top")
    print(
        f"Head starts {h - elevation - height / 2:.1f} cm below the pencil, feet {elevation - height / 2:.1f} cm above the table"
    )
    print(f"Cord clearance {(inner - radius):.3f} cm radially, free tail {tail:.2f} cm per cord after the knots")
    box("Table", (0, 0, -0.5), (130, 95, 1), worktop, 0)
    box("Backdrop", (0, 12, 38), (130, 1, 78), stage, 0)
    light((-16, -34, 48), (0, 0, 20), 11000, 18)
    light((22, -14, 34), (0, 0, 20), 9000, 12)
