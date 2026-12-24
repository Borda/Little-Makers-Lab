"""Show a spring clothes peg interrupting a lamp circuit.

Purpose: Let readers match the peg's contact faces and insulated leads to the materials on the card.
Scope: Build a representative peg and one-cell kit from centimetres in out/geometry.json. The peg
    lies on its side and one jaw turns about the upright spring. Measure the folded contacts in each of
    the three positions. The scene does not calculate contact resistance, spring forces or heat.
Usage: Run make model peg-switch or make render peg-switch from the repository root.
Outputs: Report contact overlap and open clearance and leave the peg at rest beside an empty holder
    and an unlit bulb for the opening render.
Failure: Raise ValueError on an invalid placement before the scene is published.
Used by: The shared studio script for the lab and chapter illustration workflows.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, radians, sin, sqrt

import bpy
from geometry import mesh_bounds
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _profile(name, points, width, finish):
    """Extrude the side outline of one wooden jaw upwards from the table."""
    count = len(points)
    vertices = [(x, y, z) for z in (width, 0) for x, y in points]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces.extend((i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    bevel = obj.modifiers.new("Smoothed wood", "BEVEL")
    bevel.width = 0.075
    bevel.segments = 4
    return obj


def _cylinder(name, location, radius, length, finish, *, horizontal=False):
    """Make a round component along the horizontal cell axis or the vertical bulb axis."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=length, location=location, rotation=(0, pi / 2 if horizontal else 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bpy.ops.object.shade_smooth()
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.035, length / 4)
    bevel.segments = 4
    return obj


def _lead(name, points, radius, finish):
    """Route rounded tubing between visible connection points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for point, position in zip(spline.bezier_points, points, strict=True):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _strip(name, points, thickness, width, height, finish):
    """Stand a folded foil strip on its edge along a path of centreline points."""
    normals = []
    for (x0, y0), (x1, y1) in pairwise(points):
        length = hypot(x1 - x0, y1 - y0)
        normals.append(Vector(((y0 - y1) / length, (x1 - x0) / length, 0)))
    corners = []
    for i, (x, y) in enumerate(points):
        first, second = normals[max(i - 1, 0)], normals[min(i, len(normals) - 1)]
        corner = (first + second) / (1 + first.dot(second)) * thickness / 2
        corners.append([(x + side * corner.x, y + side * corner.y) for side in (-1, 1)])
    ring = [(x, y, z) for left, right in corners for x, y in (left, right) for z in (height, height + width)]
    faces = [(0, 1, 3, 2), tuple(len(ring) - 4 + i for i in (0, 2, 3, 1))]
    for start in range(0, len(ring) - 4, 4):
        faces.extend(
            tuple(start + i for i in side) for side in ((0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(ring, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _peg(d, wood, metal, tape):
    """Lay the peg on its side, wrap one foil strip over each jaw tip and tape it outside."""
    half, width, thickness = d["peg_length"] / 2, d["peg_width"], d["foil_thickness"]
    peg_x = -3.2
    outline = [
        (-half, -1.10),
        (-1.30, -0.96),
        (0.25, -0.84),
        (half, -1.10),
        (half, -0.49),
        (0.55, -0.35),
        (-0.62, -0.49),
        (-1.49, -thickness),
        (-half, -thickness),
    ]
    lower = _profile("Lower beech jaw", outline, width, wood)
    upper = _profile("Upper beech jaw", [(x, -y) for x, y in reversed(outline)], width, wood)
    lower.location.x = upper.location.x = peg_x
    radius = 0.46
    spring = []
    for i in range(121):
        angle = i * pi / 15
        spring.append((peg_x + radius * cos(angle), radius * sin(angle), 0.06 + 1.08 * i / 120))
    _lead("Wound steel spring", spring, 0.055, metal)

    inside, strip = d["foil_inside"], d["foil_strip_width"]
    base = (width - strip) / 2
    contacts, tabs, upper_parts = [], [], [upper]
    for side in (-1, 1):
        contact = box(
            "Foil contact",
            (peg_x - half + inside / 2, side * thickness / 2, width / 2),
            (inside, thickness, strip),
            metal,
            0.003,
        )
        contacts.append(contact)
        tip, bend, outer = -half - thickness / 2, -half + 1.2, 1.10 + thickness
        used = inside + outer + (bend - tip)
        tail = d["foil_length"] - used
        if tail < 1.2:
            raise ValueError("The foil needs a free tail for the clip")
        run = tail * sqrt(0.5)
        path = [(tip, thickness / 2), (tip, outer), (bend, outer - 0.04), (bend + run, outer - 0.04 + run)]
        wrap = _strip("Foil strip", [(peg_x + x, side * y) for x, y in path], thickness, strip, base, metal)
        patch_x = peg_x - half + 0.68
        band = box(
            "Tape outside", (patch_x, side * (1.10 + 2 * thickness), width / 2), (0.85, 0.014, 1.21), tape, 0.004
        )
        flap = box("Tape over the side", (patch_x, side * 0.68, width + 0.007), (0.85, 0.86, 0.014), tape, 0.004)
        reach = tail - 0.25
        grip = (peg_x + bend + reach * sqrt(0.5), side * (outer - 0.04 + reach * sqrt(0.5)), width / 2)
        tabs.append((grip, side * pi / 4))
        print(f"Free foil tail measures {tail:.2f} cm")
        if side > 0:
            upper_parts.extend((contact, wrap, band, flap))
    _check_contacts(d, contacts, upper_parts, (peg_x, 0, 0))
    return tabs


def _check_contacts(d, contacts, upper_parts, hinge):
    """Measure closed overlap and the clearance produced by squeezing the handles."""
    # Update Blender's matrices before reusing the present assembly as the rest pose.
    bpy.context.view_layer.update()
    originals = [part.matrix_world.copy() for part in upper_parts]
    around = Matrix.Translation(hinge)
    for label, angle in [("Rest", 0), ("Squeezed", d["open_angle_degrees"]), ("Released", 0)]:
        motion = around @ Matrix.Rotation(-radians(angle), 4, "Z") @ around.inverted()
        for part, original in zip(upper_parts, originals, strict=True):
            part.matrix_world = motion @ original
        bpy.context.view_layer.update()
        (lx, ly, lz), (ux, uy, uz) = map(mesh_bounds, contacts)
        overlap_x = min(lx[1], ux[1]) - max(lx[0], ux[0])
        overlap_z = min(lz[1], uz[1]) - max(lz[0], uz[0])
        gap = uy[0] - ly[1]
        if overlap_x <= 0 or overlap_z <= 0:
            raise ValueError(f"{label}: foil pads must face one another")
        if (angle and gap < 0.25) or (not angle and not isclose(gap, 0, abs_tol=0.00001)):
            raise ValueError(f"{label}: unexpected clearance of {gap:.4f} cm")
        print(f"{label}: foil overlap {overlap_x:.2f} × {overlap_z:.2f} cm, smallest gap {abs(gap):.3f} cm")
    spread = d["peg_length"] / 2 * sin(radians(d["open_angle_degrees"]))
    if spread >= 0.98:
        raise ValueError("The handles must stay apart when squeezed")
    print(f"Squeezed jaw tips stand {spread:.2f} cm apart")


def _cell(d, body, metal, teal):
    """Check that one AA fits the holder, then lay it on the table beside the empty holder."""
    x, y = 4.7, 2.2
    width, depth = d["holder_length"], d["holder_depth"]
    cell_length, radius = d["cell_length"], d["cell_diameter"] / 2
    z = 0.25 + radius
    box("Battery tray", (x, y, 0.125), (width, depth, 0.25), body, 0.09)
    end_faces = []
    for side in (-1, 1):
        box("Tray lip", (x, y + side * (depth / 2 - 0.085), 0.42), (width, 0.17, 0.54), body, 0.07)
        box("End wall", (x + side * (width / 2 - 0.10), y, 0.83), (0.20, depth, 1.3), body, 0.065)
        contact_width = (width - cell_length) / 2 - 0.20
        contact_x = x + side * (cell_length + contact_width) / 2
        end_faces.append(box("Cell contact", (contact_x, y, z), (contact_width, 0.74, 0.68), metal, 0.02))
    shell = _cylinder("AA jacket", (x + 0.08, y, z), radius, cell_length - 0.16, teal, horizontal=True)
    button = _cylinder("Positive button", (x - cell_length / 2 + 0.08, y, z), 0.24, 0.16, metal, horizontal=True)
    negative = mesh_bounds(shell)[0][1]
    positive = mesh_bounds(button)[0][0]
    if not (
        isclose(mesh_bounds(end_faces[0])[0][1], positive, abs_tol=0.00001)
        and isclose(mesh_bounds(end_faces[1])[0][0], negative, abs_tol=0.00001)
    ):
        raise ValueError("Both holder contacts must meet the AA")
    loose = [shell, button]
    for offset in (-1.79, 1.79):
        mark = box("Polarity mark", (x + offset, y, z + radius), (0.46, 0.09, 0.018), metal, 0.007)
        loose.append(mark)
    plus = box("Plus mark", (x - 1.79, y, z + radius - 0.018), (0.09, 0.46, 0.057), metal, 0.007)
    print(f"AA spans {negative - positive:.2f} cm and touches both holder terminals")
    for part in (*loose, plus):
        part.location.y += 2.15
        part.location.z -= 0.25


def _lamp(metal, orange, glass):
    """Seat the unlit bulb upright above two socket terminals."""
    x, y = 4.6, -2.05
    box("Socket base", (x, y, 0.22), (4.1, 2.35, 0.44), orange, 0.14)
    for z, radius, height, finish in [
        (0.58, 0.94, 0.28, orange),
        (0.90, 0.74, 0.36, metal),
        (1.13, 0.65, 0.12, metal),
        (1.34, 0.56, 0.30, glass),
    ]:
        _cylinder("Socket and bulb shell", (x, y, z), radius, height, finish)
    for end in (-1, 1):
        _cylinder("Lamp terminal", (x + end * 1.54, y, 0.61), 0.30, 0.34, metal)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.84, location=(x, y, 2.02))
    bulb = bpy.context.object
    bulb.name = "Unlit bulb"
    bulb.data.materials.append(glass)
    bpy.ops.object.shade_smooth()


def _clip(name, tip, angle, metal, sleeve, foil_thickness):
    """Show the two steel jaws and insulated boot of one crocodile clip."""
    jaw_thickness = 0.11
    parts = []
    for side in (-1, 1):
        jaw = box(
            name + " steel jaw",
            (0.24, side * (foil_thickness + jaw_thickness) / 2, 0),
            (0.69, jaw_thickness, 0.35),
            metal,
            0.04,
        )
        if not isclose(mesh_bounds(jaw)[1][side < 0], side * foil_thickness / 2, abs_tol=0.00001):
            raise ValueError(f"{name} must close against the foil")
        parts.append(jaw)
    parts.append(box(name + " boot", (0.87, 0, 0), (0.90, 0.38, 0.54), sleeve, 0.15))
    place = Matrix.Translation(tip) @ Matrix.Rotation(angle, 4, "Z")
    bpy.context.view_layer.update()
    for part in parts:
        part.matrix_world = place @ part.matrix_world
    return tuple(place @ Vector((1.30, 0, 0)))


def assemble() -> None:
    """Check the switch and arrange one circuit on a cool tabletop."""
    d = dimensions()
    wood = material("Beech", (0.62, 0.35, 0.15), (1.2, 20, 20), 0.012, 0.49)
    metal = material("Polished steel and foil", (0.77, 0.80, 0.85), (17, 17, 17), 0.003, 0.29)
    metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.76
    tape = material("Pale masking tape", (0.91, 0.77, 0.36), (20, 20, 20), 0.002)
    charcoal = material("Charcoal rubber", (0.025, 0.042, 0.051), (8, 8, 8), 0.002, 0.38)
    red = material("Red wire insulation", (0.80, 0.035, 0.025), (9, 9, 9), 0.001, 0.36)
    blue = material("Blue wire insulation", (0.018, 0.31, 0.66), (9, 9, 9), 0.001, 0.36)
    teal = material("Teal AA jacket", (0.016, 0.33, 0.38), (8, 8, 8), 0.002, 0.31)
    orange = material("Amber socket", (1.0, 0.28, 0.035), (8, 8, 8), 0.002, 0.32)
    glass = material("Unlit frosted bulb", (0.90, 0.92, 0.93), (22, 22, 22), 0.002, 0.19)
    (lower_grip, lower_angle), (upper_grip, upper_angle) = _peg(d, wood, metal, tape)
    _cell(d, charcoal, metal, teal)
    _lamp(metal, orange, glass)

    # The wires run from the cell through both separate contacts and the lamp back to the cell.
    from_cell = _clip("Positive clip at upper foil", upper_grip, upper_angle, metal, red, d["foil_thickness"])
    to_lamp = _clip("Lower foil clip", lower_grip, lower_angle, metal, blue, d["foil_thickness"])
    _lead("Cell to upper foil", [from_cell, (-1.4, 3.7, 0.16), (0.6, 2.9, 0.4), (1.7, 2.2, 0.97)], 0.10, red)
    _lead("Lower foil to lamp", [to_lamp, (-1.4, -3.7, 0.16), (1.2, -3.3, 0.13), (3.06, -2.05, 0.78)], 0.10, blue)
    _lead(
        "Lamp to cell", [(6.14, -2.05, 0.78), (7.94, -1.65, 0.20), (8.22, 0.47, 0.15), (7.7, 2.2, 0.97)], 0.10, charcoal
    )
    table = material("Muted blue worktop", (0.32, 0.56, 0.66), (8, 8, 8), 0.004)
    box("Table", (0, 0, -0.90), (100, 100, 1.80), table, 0.10)
    light((-8, -8, 15), Vector((0, 0, 0)), 2400, 10)
    light((8, 5, 10), Vector((0, 0, 0)), 1200, 8)
