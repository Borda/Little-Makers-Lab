"""Assemble a tabletop paper propeller with a straw crank.

Purpose: Check the rotor fold, axle bearing and clearance to the stand and fringe.
Scope: Dimensions are centimetres except the blade angle. The indicator hangs still in the display pose.
Usage: Run make model crank-propeller from the project root.
Outputs: Log blade pitch, sweep, bearing fit and the clearances for both fringe positions.
Failure: Raise an error if the blades, bearing, crank or indicator intersect.
Used by: The shared Blender studio for the opening illustration and chapter picture.
"""

from math import atan2, cos, degrees, hypot, isclose, radians, sin, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _mesh(name, points, faces, surface):
    """Build a part with editable vertices and assign its surface."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(surface)
    return part


def _rod(name, points, radius, surface):
    """Represent the round straw and pencil with their measured centre lines."""
    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points, strict=True):
        vertex.co = (*point, 1)
    rod = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(rod)
    curve.materials.append(surface)


def assemble() -> None:
    """Check a matched pair of tilted paper flaps on a free-running axle."""
    d = dimensions()
    half_span, half_width = d["blank_length"] / 2, d["blank_width"] / 2
    hub, angle = d["hub_width"] / 2, radians(d["blade_pitch"])
    radius = d["bearing_bore"] / 2
    outer = radius + 0.10
    height = d["stand_height"] + outer
    folded_depth = half_width * sin(angle)
    folded_height = half_width * cos(angle)

    paper = material("Teal card", (0.055, 0.51, 0.51), (13, 16, 14), 0.011)
    paper_fold = material("Bright folded card", (0.20, 0.73, 0.66), (15, 15, 15), 0.012)
    kraft = material("Box board", (0.64, 0.39, 0.16), (12, 14, 14), 0.017)
    sleeve_mat = material("Cream paper sleeve", (0.86, 0.80, 0.66), (14, 12, 12), 0.01)
    tape = material("Paper tape", (0.82, 0.64, 0.23), (13, 13, 13), 0.008)
    orange = material("Orange bendy straw", (0.90, 0.23, 0.045), (11, 12, 12), 0.004)
    pencil = material("Blue pencil", (0.057, 0.22, 0.60), (7, 18, 18), 0.007)
    tissue = material("Ivory tissue", (0.94, 0.91, 0.82), (20, 18, 21), 0.015)

    hub_plate = box("Card hub", (0, 0, height), (2 * hub, 0.035, 2 * half_width), paper, 0.008)
    panels = []
    for sign in (-1, 1):
        inside, tip = sign * hub, sign * half_span
        for depth, rise, name, surface in (
            (0, -half_width, "Flat paper half", paper),
            (folded_depth, folded_height, "Raised paper flap", paper_fold),
        ):
            z = height + sign * rise
            panel = _mesh(
                name,
                [(inside, 0, height), (tip, 0, height), (tip, -depth, z), (inside, -depth, z)],
                [(0, 1, 2, 3)],
                surface,
            )
            panel.modifiers.new("Card thickness", "SOLIDIFY").thickness = 0.035
            panels.append(panel)

    # The paper sleeve leaves the straw free to turn and is fixed to the stand with tape.
    sleeve_start = 2.5
    sleeve_end = sleeve_start + d["bearing_length"]
    sides = 48
    ring = [
        (r * cos(tau * i / sides), y, height + r * sin(tau * i / sides))
        for r, y in ((radius, sleeve_start), (radius, sleeve_end), (outer, sleeve_end), (outer, sleeve_start))
        for i in range(sides)
    ]
    faces = [
        (
            ring_index * sides + i,
            ring_index * sides + (i + 1) % sides,
            (ring_index + 1) % 4 * sides + (i + 1) % sides,
            (ring_index + 1) % 4 * sides + i,
        )
        for ring_index in range(4)
        for i in range(sides)
    ]
    sleeve = _mesh("Roll of paper around the axle", ring, faces, sleeve_mat)
    stand_start, stand_end = 2.3, 10.1
    stand = box(
        "Rotor box",
        (0, (stand_start + stand_end) / 2, d["stand_height"] / 2),
        (11, stand_end - stand_start, d["stand_height"]),
        kraft,
        0.14,
    )
    box("Tape around the bearing", (0, sleeve_end - 2.0, d["stand_height"] + 0.045), (3.4, 1.8, 0.09), tape, 0.035)
    hub_tape = box("Cross tape on the card hub", (0, 0.06, height), (1.5, 0.06, 0.65), tape, 0.024)
    cross_tape = box("Cross tape on the card hub", (0, 0.067, height), (0.65, 0.06, 1.5), tape, 0.024)
    crank_y = 13
    arm = d["crank_arm"]
    shaft_radius = d["straw_diameter"] / 2
    _rod(
        "Bendy straw crank",
        [(0, 0.04, height), (0, crank_y - 0.6, height), (0, crank_y, height - 0.5), (0, crank_y, height - arm)],
        shaft_radius,
        orange,
    )

    # The fringe hangs from the pencil within the blade height but beyond the axial sweep.
    fringe_y = -d["fringe_gap"]
    fringe_top = height + d["fringe_length"] / 2
    pencil_z = fringe_top + 0.24
    fringe_support = box(
        "Fringe support box",
        (13.9, fringe_y, (pencil_z - 0.33) / 2),
        (8.6, 8.0, pencil_z - 0.33),
        kraft,
        0.14,
    )
    _rod("Pencil for fringe", [(-4.4, fringe_y, pencil_z), (16.7, fringe_y, pencil_z)], 0.33, pencil)
    box("Tape holding pencil", (14.1, fringe_y, pencil_z + 0.26), (1.8, 1.8, 0.12), tape, 0.035)
    fringe_edge = -3.2 - d["fringe_width"] / 2
    box(
        "Uncut tissue header",
        (-3.2, fringe_y, fringe_top - 0.25),
        (d["fringe_width"], 0.04, 0.75),
        tissue,
        0.012,
    )
    strand = d["fringe_width"] / 6
    tips = []
    for index in range(6):
        x = fringe_edge + index * strand
        tip = (x + 0.07, fringe_y + 0.12 * (-1) ** index, fringe_top - d["fringe_length"])
        tips.append(tip)
        strip = _mesh(
            "Tissue fringe",
            [
                (x + 0.04, fringe_y, fringe_top - 0.62),
                (x + strand - 0.035, fringe_y, fringe_top - 0.62),
                (tip[0] + strand - 0.08, *tip[1:]),
                tip,
            ],
            [(0, 1, 2, 3)],
            tissue,
        )
        strip.modifiers.new("Tissue thickness", "SOLIDIFY").thickness = 0.012

    flap = panels[-1].data.vertices[2].co
    measured_pitch = degrees(atan2(-flap.y, flap.z - height))
    sweep = max(hypot(v.co.x, v.co.z - height) for panel in panels for v in panel.data.vertices)
    measured_bore = sleeve.data.vertices[0].co.x - sleeve.data.vertices[sides // 2].co.x
    ground_gap = height - sweep
    tissue_gap = min(-folded_depth - tip[1] for tip in tips)
    crank_gap = crank_y - stand_end - shaft_radius
    support_gap = fringe_support.location.x - fringe_support.dimensions.x / 2 - sweep
    if not (
        isclose(measured_pitch, d["blade_pitch"], abs_tol=0.00005)
        and measured_bore > d["straw_diameter"]
        and ground_gap > 0
        and tissue_gap > 0
        and crank_gap > 0
        and support_gap > 0
        and stand.dimensions.z < height
        and sleeve_start > 0
    ):
        raise ValueError("Check the fold, axle bore and running clearances.")
    print(f"Pitch {measured_pitch:.1f}°; sweep radius {sweep:.3f} cm; table clearance {ground_gap:.3f} cm")
    print(
        f"Bore {measured_bore:.2f} cm, straw {d['straw_diameter']:.2f} cm; crank clearance {crank_gap:.2f} cm; side stand clearance {support_gap:.2f} cm"
    )
    print(f"Tissue clearance at 5 cm: {tissue_gap:.3f} cm; at 8 cm: {tissue_gap + 3:.3f} cm")

    # Show the same checked rotor partway through a turn so the pencil cannot mask its outline.
    pivot = Vector((0, 0, height))
    display_pose = Matrix.Translation(pivot) @ Matrix.Rotation(radians(-37), 4, "Y") @ Matrix.Translation(-pivot)
    for part in (hub_plate, hub_tape, cross_tape, *panels):
        part.matrix_world = display_pose @ part.matrix_world

    backdrop = material("Lilac-grey work surface", (0.44, 0.43, 0.58), (4, 4, 4), 0.006)
    box("Worktop", (0, 0, -1), (105, 115, 2), backdrop, 0.12)
    light((-29, -29, 34), (0, 0, 7), 14200, 25)
    light((26, 19, 34), (0, 0, 8), 10200, 23)
