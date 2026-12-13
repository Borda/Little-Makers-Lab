"""Model a seated teddy and the three ways to set up the toy wagon.

Purpose: Check that the bear sits against the rear wall, with room to move its feet, and that the same short
    strip reaches both side walls in each belted trial.
Scope: Read centimetres from the isolated lab's out/geometry.json. The soft parts use their undeformed shapes.
    The wagon is shown approaching the cushion. No movement, contact forces or passenger protection are simulated.
Usage: Run make model teddy-seat-belt or make render teddy-seat-belt from the project root.
Outputs: Populate the shared Blender scene with the touching belt position and print measured gaps for each fit.
Failure: Raise ValueError on a misplaced part before the studio saves the scene.
Used by: tools/studio.py during model preparation and illustrated publication.
"""

from math import copysign, isclose, pi

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _wagon(d):
    """Build the open bed, returning its floor, rear stop and inside side faces for measurement."""
    wood = material("Ocean blue paint", (0.012, 0.26, 0.42), (1, 13, 16), 0.015)
    tyre = material("Rubber", (0.028, 0.046, 0.075), (9, 9, 9), 0.018)
    hub = material("Maple", (0.94, 0.55, 0.19), (1, 8, 8), 0.02)
    length, width, height = d["bed_length"], d["bed_width"], d["side_height"]
    t, z, radius = d["wall"], d["deck_height"], d["wheel_radius"]
    floor = box("Bed", (0, 0, z - t / 2), (length + 2 * t, width + 2 * t, t), wood, 0.08)
    sides = []
    ends = []
    for sign in (-1, 1):
        y = sign * (width + t) / 2
        sides.append(box("Side", (0, y, z + height / 2), (length, t, height), wood, 0.08))
        x = sign * (length + t) / 2
        ends.append(box("End", (x, 0, z + height / 2), (t, width + 2 * t, height), wood, 0.08))
        for x in (-length / 3, length / 3):
            for name, r, depth, finish in (("Wheel", radius, 1.15, tyre), ("Hub", radius * 0.55, 1.3, hub)):
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=64,
                    radius=r,
                    depth=depth,
                    location=(x, sign * (width / 2 + t + 0.7), radius),
                    rotation=(pi / 2, 0, 0),
                )
                part = bpy.context.object
                part.name = name
                part.data.materials.append(finish)
                edge = part.modifiers.new("Rounded rim", "BEVEL")
                edge.width, edge.segments = 0.1, 4
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.32, depth=width + 2 * t + 2.8, location=(sign * length / 3, 0, radius), rotation=(pi / 2, 0, 0)
        )
        bpy.context.object.data.materials.append(tyre)
        box("Axle support", (sign * length / 3, 0, radius), (1.4, width - 1, 2 * (z - t - radius)), wood, 0.08)
    return floor, ends, sides


def _bear(d):
    """Pose a soft toy with the centre of its tummy at belt height."""
    fur = material("Cinnamon plush", (0.59, 0.235, 0.067), (36, 36, 36), 0.12, 0.95)
    cream = material("Cream velour", (1, 0.72, 0.39), (24, 24, 24), 0.06)
    thread = material("Chocolate stitching", (0.026, 0.011, 0.007), (15, 15, 15), 0.02)
    x = (d["body_depth"] - d["bed_length"]) / 2
    z = d["deck_height"]

    def plush(name, offset, radii, fabric):
        """Shape a plush part in the seated bear's local frame."""
        dx, y, dz = offset
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, location=(x + dx, y, z + dz))
        obj = bpy.context.object
        obj.name = name
        obj.scale = radii
        obj.data.materials.append(fabric)
        bpy.ops.object.shade_smooth()
        return obj

    body = plush(
        "Tummy", (0, 0, d["body_height"] / 2), (d["body_depth"] / 2, d["body_width"] / 2, d["body_height"] / 2), fur
    )
    plush("Head", (0.05, 0, 9.3), (3.45, 4.1, 3.65), fur)
    plush("Snout", (3.05, 0, 8.7), (1.1, 1.85, 1.38), cream)
    plush("Nose", (4.02, 0, 9.04), (0.35, 0.72, 0.46), thread)
    feet = []
    for s in (-1, 1):
        plush("Ear", (0, 3.25 * s, 11.9), (0.95, 1.42, 1.52), fur)
        plush("Ear lining", (0.7, 3.25 * s, 11.9), (0.35, 0.96, 1.03), cream)
        plush("Eye", (3.1, 1.57 * s, 10.02), (0.26, 0.32, 0.34), thread)
        plush("Arm", (0.4, 3.45 * s, 4.47), (1.3, 1.2, 2.05), fur)
        feet.append(plush("Foot", (2.65, 1.6 * s, 1.2), (2.66, 1.5, 1.2), fur))
        plush("Sole", (5.16, 1.6 * s, 1.22), (0.22, 1.01, 0.85), cream)
    return body, feet


def _bounds(obj):
    """Measure finished mesh limits along the three world axes."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ Vector(v) for v in part.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check(label, actual, expected):
    """Allow only Blender's coordinate rounding when checking contact."""
    if not isclose(actual, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")


def _belts(d, body, sides):
    """Fold the free ends forwards and check the strap positions against the assembled model."""
    cloth = material("Coral cotton", (0.92, 0.047, 0.023), (18, 18, 18), 0.05)
    tape = material("Masking tape", (1, 0.73, 0.17), (13, 13, 13), 0.006)
    width, thickness = d["bed_width"], 0.04
    tail = (d["belt_length"] - width) / 2
    height = d["belt_width"]
    z = d["deck_height"] + d["body_height"] / 2
    loose, challenge, touching = d["gaps"]
    if not (loose > challenge > touching == 0 and tail >= 2):
        raise ValueError("Provide decreasing gaps ending in contact and room for tape at both ends")
    for gap in d["gaps"]:
        x = d["body_depth"] - d["bed_length"] / 2 + gap
        band = box("Belt", (x + thickness / 2, 0, z), (thickness, width, height), cloth, 0)
        front, span, level = _bounds(band)
        _check("Belt clearance", front[0] - _bounds(body)[0][1], gap)
        pieces = [band]
        length = span[1] - span[0]
        for i, side in enumerate(sides):
            wall_x, wall_y, wall_z = _bounds(side)
            sign = 2 * i - 1
            _check("Belt end", span[i], wall_y[1 - i])
            y = sign * (width - thickness) / 2
            end = box("Folded end", (front[1] + tail / 2, y, z), (tail, thickness, height), cloth, 0)
            tab = box("Tape", (front[1] + tail / 2, y - sign * thickness, z), (1.6, thickness, height + 0.8), tape, 0)
            pieces.extend([end, tab])
            run, edge, _ = _bounds(end)
            strip, adhesive, limits = _bounds(tab)
            _check("Fold contact", run[0], front[1])
            _check("End against wall", edge[i], span[i])
            _check("Tape contact", adhesive[i], edge[1 - i])
            if not (
                wall_x[0] < run[0] < strip[0] < strip[1] < run[1] < wall_x[1]
                and wall_z[0] < limits[0] < level[0] < level[1] < limits[1] < wall_z[1]
            ):
                raise ValueError("Tape must fit on the wall and extend above and below the cloth")
            length += run[1] - run[0]
        _check("Cloth length", length, d["belt_length"])
        print(f"Belt fit: gap {gap:g} cm, cloth {length:g} cm, folded ends {tail:g} cm each")
        if gap:
            for piece in pieces:
                bpy.data.objects.remove(piece, do_unlink=True)


def assemble() -> None:
    """Check the unbelted starting pose, then fit the belt and furnish the floor scene."""
    d = dimensions()
    floor, ends, sides = _wagon(d)
    body, feet = _bear(d)
    belly, across, upright = _bounds(body)
    base = _bounds(floor)[2][1]
    _check("Seat contact", upright[0], base)
    _check("Back clearance", belly[0], _bounds(ends[0])[0][1])
    if not (_bounds(sides[0])[1][1] < across[0] < across[1] < _bounds(sides[1])[1][0]):
        raise ValueError("Bear must fit between the walls")
    for foot in feet:
        reach, _, level = _bounds(foot)
        _check("Foot contact", level[0], base)
        if reach[1] >= _bounds(ends[1])[0][0] or level[1] >= sum(upright) / 2 - d["belt_width"] / 2:
            raise ValueError("Feet need clearance below the belt and behind the front wall")
    print(f"No belt: seat height {base:g} cm, back gap {belly[0] - _bounds(ends[0])[0][1]:.5f} cm")
    _belts(d, body, sides)
    fabric = material("Mint cushion", (0.13, 0.61, 0.43), (16, 16, 16), 0.055)
    length, width, height = d["cushion"]
    # Square the corners and pinch the two fabric panels together at their piping.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=80, ring_count=64, location=(22, 0, height / 2))
    pillow = bpy.context.object
    pillow.name = "Cushion"
    pillow.scale = (length / 2, width / 2, height / 2)
    pillow.data.materials.append(fabric)
    pillow.data.materials.append(material("Piping", (0.03, 0.3, 0.24), (10, 10, 10), 0.04))
    for vertex in pillow.data.vertices:
        x, y, z = vertex.co
        seam = 1 + 0.035 * max(0, 1 - abs(z) * 18)
        vertex.co = (copysign(abs(x) ** 0.48, x) * seam, copysign(abs(y) ** 0.48, y) * seam, z)
    pillow.data.update()
    for polygon in pillow.data.polygons:
        polygon.use_smooth = True
        if abs(polygon.center.z) < 0.03:
            polygon.material_index = 1
    floorboards()
    for position, power, size in [((20, -25, 36), 14500, 25), ((-20, 17, 26), 10500, 21)]:
        light(position, Vector((0, 0, 6)), power, size)
