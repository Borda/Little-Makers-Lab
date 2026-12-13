"""Show a spring clothes peg interrupting a lamp circuit.

Purpose: Let readers match the peg's contact faces and insulated leads to the materials on the card.
Scope: Build a representative peg and one-cell kit from centimetres in out/geometry.json. The lower jaw
    rests on the table and the upper jaw turns about the spring. Measure the folded contacts in each of
    the three positions. The scene does not calculate contact resistance, spring forces or heat.
Usage: Run make model peg-switch or make render peg-switch from the repository root.
Outputs: Report contact overlap and open clearance and leave the resting circuit for the opening render.
Failure: Raise ValueError on an invalid placement before the scene is published.
Used by: The shared studio script for the lab and chapter illustration workflows.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _profile(name, points, width, finish):
    """Extrude the side outline of one wooden jaw."""
    count = len(points)
    vertices = [(x, y, z) for y in (-width / 2, width / 2) for x, z in points]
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


def _bounds(obj):
    """Measure finished mesh bounds in world coordinates."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    positions = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*positions)]


def _peg(d, wood, metal, tape):
    """Assemble two wooden jaws, offset foil contacts and a wire spring."""
    half = d["peg_length"] / 2
    width, thickness, pivot = d["peg_width"], d["foil_thickness"], d["pivot_height"]
    peg_x = -3.2
    outline = [
        (-half, pivot - 1.10),
        (-1.30, pivot - 0.96),
        (0.25, pivot - 0.84),
        (half, pivot - 1.10),
        (half, pivot - 0.49),
        (0.55, pivot - 0.35),
        (-0.62, pivot - 0.49),
        (-1.49, pivot - thickness),
        (-half, pivot - thickness),
    ]
    lower = _profile("Lower beech jaw", outline, width, wood)
    upper = _profile("Upper beech jaw", [(x, 2 * pivot - z) for x, z in reversed(outline)], width, wood)
    lower.location.x = upper.location.x = peg_x
    radius = 0.46
    spring = []
    for i in range(121):
        angle = i * pi / 15
        spring.append((peg_x + radius * cos(angle), -0.65 + 1.3 * i / 120, pivot + radius * sin(angle)))
    _lead("Wound steel spring", spring, 0.055, metal)

    contact_x = peg_x - half + d["foil_width"] / 2 + 0.14
    contacts = []
    tabs = []
    upper_parts = [upper]
    for side in (-1, 1):
        center_y = side * d["foil_side_offset"]
        center_z = pivot + side * thickness / 2
        contact = box(
            "Folded foil contact",
            (contact_x, center_y, center_z),
            (d["foil_width"], d["foil_length"], thickness),
            metal,
            0.003,
        )
        contacts.append(contact)
        # Tape secures the rear margin to wood. The uncovered front faces can meet.
        adhesive = box(
            "Masking tape",
            (contact_x + d["foil_width"] / 2 - 0.02, side * 0.26, pivot - side * 0.005),
            (0.52, 0.56, 0.014),
            tape,
            0.004,
        )
        tabs.append((contact_x, center_y + side * (d["foil_length"] / 2 - 0.25), center_z))
        if side > 0:
            upper_parts.extend((contact, adhesive))
    _check_contacts(d, contacts, upper_parts, (peg_x, 0, pivot))
    for side, contact, (tip_x, tip_y, tip_z) in zip((-1, 1), contacts, tabs, strict=True):
        (x0, x1), (y0, y1), (z0, z1) = _bounds(contact)
        if not (x0 < tip_x < x1 and y0 < tip_y < y1 and z0 < tip_z < z1 and side * tip_y > width / 2):
            raise ValueError("A clip must grip a foil tab clear of the wooden jaws")
        print(f"Foil clip tip lies {side * tip_y - width / 2:.2f} cm beyond the jaw edge")
    return tabs


def _check_contacts(d, contacts, upper_parts, hinge):
    """Measure closed overlap and the clearance produced by squeezing the handles."""
    # Update Blender's matrices before reusing the present assembly as the rest pose.
    bpy.context.view_layer.update()
    originals = [part.matrix_world.copy() for part in upper_parts]
    around = Matrix.Translation(hinge)
    for label, angle in [("Rest", 0), ("Squeezed", d["open_angle_degrees"]), ("Released", 0)]:
        motion = around @ Matrix.Rotation(radians(angle), 4, "Y") @ around.inverted()
        for part, original in zip(upper_parts, originals, strict=True):
            part.matrix_world = motion @ original
        bpy.context.view_layer.update()
        (lx, ly, lz), (ux, uy, uz) = map(_bounds, contacts)
        overlap_x = min(lx[1], ux[1]) - max(lx[0], ux[0])
        overlap_y = min(ly[1], uy[1]) - max(ly[0], uy[0])
        gap = uz[0] - lz[1]
        if overlap_x <= 0 or overlap_y <= 0:
            raise ValueError(f"{label}: foil pads must face one another")
        if (angle and gap < 0.25) or (not angle and not isclose(gap, 0, abs_tol=0.00001)):
            raise ValueError(f"{label}: unexpected clearance of {gap:.4f} cm")
        print(f"{label}: foil overlap {overlap_x:.2f} × {overlap_y:.2f} cm, gap {abs(gap):.3f} cm")


def _cell(d, body, metal, teal):
    """Seat one AA between the holder's contact faces."""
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
    negative = _bounds(shell)[0][1]
    positive = _bounds(button)[0][0]
    if not (
        isclose(_bounds(end_faces[0])[0][1], positive, abs_tol=0.00001)
        and isclose(_bounds(end_faces[1])[0][0], negative, abs_tol=0.00001)
    ):
        raise ValueError("Both holder contacts must meet the AA")
    for offset in (-1.79, 1.79):
        box("Polarity mark", (x + offset, y, z + radius), (0.46, 0.09, 0.018), metal, 0.007)
    box("Plus mark", (x - 1.79, y, z + radius - 0.018), (0.09, 0.46, 0.057), metal, 0.007)
    print(f"AA spans {negative - positive:.2f} cm and touches both holder terminals")


def _lamp(metal, orange, glass):
    """Seat the frosted bulb upright above two socket terminals."""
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
    bulb.name = "Lit bulb"
    bulb.data.materials.append(glass)
    bpy.ops.object.shade_smooth()


def _clip(name, tip, direction, metal, sleeve, foil_thickness):
    """Show the two steel jaws and insulated boot of one crocodile clip."""
    x, y, z = tip
    jaw_thickness = 0.11
    for side in (-1, 1):
        jaw_z = z + side * (foil_thickness + jaw_thickness) / 2
        jaw = box(name + " steel jaw", (x, y + direction * 0.24, jaw_z), (0.35, 0.69, jaw_thickness), metal, 0.04)
        contact_z = _bounds(jaw)[2][side < 0]
        if not isclose(contact_z, z + side * foil_thickness / 2, abs_tol=0.00001):
            raise ValueError(f"{name} must close against the foil")
    box(name + " boot", (x, y + direction * 0.87, z), (0.54, 0.90, 0.38), sleeve, 0.15)
    return (x, y + direction * 1.30, z)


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
    glass = material("Warm frosted bulb", (1.0, 0.83, 0.48), (22, 22, 22), 0.002, 0.19)
    shader = glass.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (1, 0.68, 0.17, 1)
    shader.inputs["Emission Strength"].default_value = 1.9
    lower, upper = _peg(d, wood, metal, tape)
    _cell(d, charcoal, metal, teal)
    _lamp(metal, orange, glass)

    # The wires run from the cell through both separate contacts and the lamp back to the cell.
    from_cell = _clip("Positive clip at top foil", upper, 1, metal, red, d["foil_thickness"])
    to_lamp = _clip("Lower foil clip", lower, -1, metal, blue, d["foil_thickness"])
    _lead("Cell to upper foil", [from_cell, (-4.2, 3.9, 0.3), (-0.9, 3.6, 0.14), (1.7, 2.2, 0.97)], 0.10, red)
    _lead("Lower foil to lamp", [to_lamp, (-4.1, -4.18, 0.3), (0.8, -3.7, 0.13), (3.06, -2.05, 0.78)], 0.10, blue)
    _lead(
        "Lamp to cell", [(6.14, -2.05, 0.78), (7.94, -1.65, 0.20), (8.22, 0.47, 0.15), (7.7, 2.2, 0.97)], 0.10, charcoal
    )
    table = material("Muted blue worktop", (0.32, 0.56, 0.66), (8, 8, 8), 0.004)
    box("Table", (0, 0, -0.90), (100, 100, 1.80), table, 0.10)
    light((-8, -8, 15), Vector((0, 0, 0)), 2400, 10)
    light((8, 5, 10), Vector((0, 0, 0)), 1200, 8)
