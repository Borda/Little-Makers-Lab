"""Assemble a tabletop paper propeller with a straw crank.

Purpose: Check the rotor fold, axle bearing and clearance to the stand and fringe.
Scope: Dimensions are centimetres except the blade angle. The indicator hangs still in the display pose.
Usage: Run make model crank-propeller from the project root.
Outputs: Log blade pitch, sweep, bearing fit and the running clearances.
Failure: Raise an error if the blades, bearing, crank or indicator intersect.
Used by: The shared Blender studio for the opening illustration and chapter picture.
"""

from math import atan2, cos, degrees, hypot, isclose, pi, radians, sin, tau

import bpy
from geometry import mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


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
    return rod


def _strap(y, radius, top, surface):
    """Lay a strip of tape over the sleeve and down onto the box."""
    centre = top + radius
    arch = [(-(radius + 0.03) * cos(pi * i / 12), centre + (radius + 0.03) * sin(pi * i / 12)) for i in range(13)]
    profile = [(-2.2, top + 0.02), (-radius - 0.25, top + 0.02), *arch, (radius + 0.25, top + 0.02), (2.2, top + 0.02)]
    count = len(profile)
    vertices = [(x, y + side, z) for side in (-0.65, 0.65) for x, z in profile]
    faces = [(i, i + 1, count + i + 1, count + i) for i in range(count - 1)]
    strip = mesh_object("Tape over the sleeve", vertices, faces, surface)
    strip.modifiers.new("Tape thickness", "SOLIDIFY").thickness = 0.025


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
    front = d["stand_gap"]
    rear = front + d["stand_depth"]

    paper = material("Pale teal card", (0.38, 0.76, 0.70), (13, 16, 14), 0.011)
    paper_fold = material("Teal folded card", (0.055, 0.51, 0.51), (15, 15, 15), 0.012)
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
            # The left flap is cut from the upper edge and the right one from the lower edge, as on the sheet.
            z = height - sign * rise
            panel = mesh_object(
                name,
                [(inside, 0, height), (tip, 0, height), (tip, -depth, z), (inside, -depth, z)],
                [(0, 1, 2, 3)],
                surface,
            )
            panel.modifiers.new("Card thickness", "SOLIDIFY").thickness = 0.035
            panels.append(panel)

    # The paper sleeve leaves the straw free to turn and is fixed to the stand with tape.
    sleeve_start = front + (d["stand_depth"] - d["bearing_length"]) / 2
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
    sleeve = mesh_object("Roll of paper around the axle", ring, faces, sleeve_mat)
    stand = box(
        "Rotor box",
        (0, (front + rear) / 2, d["stand_height"] / 2),
        (11, d["stand_depth"], d["stand_height"]),
        kraft,
        0.14,
    )
    for y in (sleeve_start + 1.5, sleeve_end - 1.5):
        _strap(y, outer, d["stand_height"], tape)
    shaft_radius = d["straw_diameter"] / 2
    for y in (sleeve_start - 0.4, sleeve_end + 0.4):
        _rod("Tape ring on the straw", [(0, y - 0.35, height), (0, y + 0.35, height)], outer, tape)
    # The split straw end lies open on the back of the hub under two strips of tape.
    wings = [box("Open straw half", (sign * 0.8, 0.06, height), (1.4, 0.06, 0.6), orange, 0.02) for sign in (-1, 1)] + [
        box("Tape on the open straw", (sign * 1.4, 0.1, height), (0.95, 0.04, 2.2), tape, 0.015) for sign in (-1, 1)
    ]
    crank_y = rear + 2.5
    arm = d["crank_arm"]
    lift = radians(40)
    _rod(
        "Bendy straw crank",
        [
            (0, 0.04, height),
            (0, crank_y - 0.6, height),
            (-0.5 * sin(lift), crank_y, height + 0.5 * cos(lift)),
            (-arm * sin(lift), crank_y, height + arm * cos(lift)),
        ],
        shaft_radius,
        orange,
    )

    # The pencil lies flat on a second box of the same height, so the fringe starts beside the axle.
    fringe_y = -d["fringe_gap"]
    pencil_radius = 0.35
    pencil_z = d["stand_height"] + pencil_radius
    fringe_top = pencil_z + pencil_radius
    fringe_support = box(
        "Fringe support box",
        (13.8, fringe_y, d["stand_height"] / 2),
        (8, d["stand_depth"], d["stand_height"]),
        kraft,
        0.14,
    )
    half_fringe = d["fringe_width"] / 2
    _rod("Pencil for fringe", [(-half_fringe, fringe_y, pencil_z), (15.5, fringe_y, pencil_z)], pencil_radius, pencil)
    box("Tape holding pencil", (12, fringe_y, d["stand_height"] + 0.74), (1.8, 0.9, 0.06), tape, 0.02)
    for sign in (-1, 1):
        side = box(
            "Tape holding pencil", (12, fringe_y + sign * 0.92, d["stand_height"] + 0.38), (1.8, 1.2, 0.05), tape, 0.02
        )
        side.rotation_euler.x = -sign * radians(37)
    fringe_edge = -half_fringe
    header = 1.4
    box(
        "Uncut tissue header",
        (0, fringe_y - pencil_radius - 0.03, fringe_top - header / 2),
        (d["fringe_width"], 0.03, header),
        tissue,
        0.01,
    )
    box("Tape on the fringe", (0, fringe_y - pencil_radius - 0.06, fringe_top - 0.35), (3.4, 0.03, 0.6), tape, 0.01)
    strand = d["fringe_width"] / 5
    tips = []
    for index in range(5):
        x = fringe_edge + index * strand
        tip = (x + 0.05, fringe_y - pencil_radius + 0.08 * (-1) ** index, fringe_top - d["fringe_length"])
        tips.append(tip)
        strip = mesh_object(
            "Tissue fringe",
            [
                (x + 0.03, fringe_y - pencil_radius - 0.03, fringe_top - header),
                (x + strand - 0.03, fringe_y - pencil_radius - 0.03, fringe_top - header),
                (tip[0] + strand - 0.1, *tip[1:]),
                tip,
            ],
            [(0, 1, 2, 3)],
            tissue,
        )
        strip.modifiers.new("Tissue thickness", "SOLIDIFY").thickness = 0.012

    flap = panels[-1].data.vertices[2].co
    measured_pitch = degrees(atan2(-flap.y, abs(flap.z - height)))
    sweep = max(hypot(v.co.x, v.co.z - height) for panel in panels for v in panel.data.vertices)
    measured_bore = sleeve.data.vertices[0].co.x - sleeve.data.vertices[sides // 2].co.x
    ground_gap = height - sweep
    tissue_gap = min(-folded_depth - tip[1] for tip in tips)
    crank_gap = crank_y - rear - shaft_radius
    stand_gap = front - 0.0175
    straight = crank_y + 1
    support_gap = fringe_support.location.x - fringe_support.dimensions.x / 2 - sweep
    if not (
        isclose(measured_pitch, d["blade_pitch"], abs_tol=0.00005)
        and measured_bore > d["straw_diameter"]
        and ground_gap > 0
        and tissue_gap > 0
        and crank_gap > 0
        and support_gap > 0
        and stand.dimensions.z < height
        and stand_gap > 0
        and d["straw_diameter"] < 2 * pencil_radius < d["bearing_bore"]
        and straight <= 14
    ):
        raise ValueError("Check the fold, axle bore and running clearances.")
    print(f"Pitch {measured_pitch:.1f}°; sweep radius {sweep:.3f} cm; table clearance {ground_gap:.3f} cm")
    print(
        f"Bore {measured_bore:.2f} cm, straw {d['straw_diameter']:.2f} cm; crank clearance {crank_gap:.2f} cm; side stand clearance {support_gap:.2f} cm"
    )
    print(f"Tissue clearance at 5 cm: {tissue_gap:.3f} cm; rotor to box: {stand_gap:.3f} cm")
    print(f"Straight straw needed: {straight:.1f} cm")

    # Show the same checked rotor partway through a turn so the pencil cannot mask its outline.
    pivot = Vector((0, 0, height))
    display_pose = Matrix.Translation(pivot) @ Matrix.Rotation(radians(-35), 4, "Y") @ Matrix.Translation(-pivot)
    for part in (hub_plate, *wings, *panels):
        part.matrix_world = display_pose @ part.matrix_world

    backdrop = material("Lilac-grey work surface", (0.44, 0.43, 0.58), (4, 4, 4), 0.006)
    box("Worktop", (0, 0, -1), (105, 115, 2), backdrop, 0.12)
    light((-29, -29, 34), (0, 0, 7), 14200, 25)
    light((26, 19, 34), (0, 0, 8), 10200, 23)
