"""Build the shoebox-lid abacus and check its clearance in all counting positions.

Purpose: Model a real-size abacus whose lid frame carries three cords in slits, with ten sliding beads on each.
Scope: Use nominal dimensions in centimetres and treat the lid, cords and beads as rigid bodies.
Usage: Run make model bead-abacus or make render bead-abacus from the repository root.
Outputs: Provide the Blender scene for 99 and log the stack, line, finger, bore and cord-end clearances.
Failure: Raise an error if a half cannot store ten beads, a bead reads across the line, a finger cannot reach, or a cord is too short.
Used by: The shared Blender studio for the card opening and cover artwork. Tape strength, wall stiffness and sliding need a bench trial.
"""

from math import cos, hypot, pi, sin, tan

import bpy
from studio import box, dimensions, light, material

FINGER = 1.2  # Room in centimetres that a child's fingertip needs beside and below a bead.
LOW_GAZE = pi / 6  # Lowest angle above the table from which the line must still read correctly.


def _bead_mesh(d: dict) -> bpy.types.Mesh:
    """Revolve an eight-ring profile with a cylindrical bore along the cord axis."""
    length, radius, hole = d["bead_length"], d["bead_diameter"] / 2, d["bead_hole"] / 2
    rings = [
        (-0.5, hole),
        (-0.5, radius * 0.69),
        (-0.39, radius * 0.92),
        (-0.13, radius),
        (0.13, radius),
        (0.39, radius * 0.92),
        (0.5, radius * 0.69),
        (0.5, hole),
    ]
    sides = 24
    points = [
        (r * cos(2 * pi * i / sides), y * length, r * sin(2 * pi * i / sides)) for y, r in rings for i in range(sides)
    ]

    def vertex(ring: int, side: int) -> int:
        """Close the profile and each ring around the bore."""
        return (ring % len(rings)) * sides + side % sides

    faces = [
        (vertex(ring, side), vertex(ring + 1, side), vertex(ring + 1, side + 1), vertex(ring, side + 1))
        for ring in range(len(rings))
        for side in range(sides)
    ]
    mesh = bpy.data.meshes.new("Drilled wooden bead")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    return mesh


def _check(d: dict, hole: float, axial: float, diameter: float) -> str:
    """Return the measured clearances or raise when one of them fails."""
    length, wall, count = d["lid_length"], d["lid_thickness"], d["beads_per_cord"]
    seat = d["lid_height"] - d["slit_depth"]
    height = seat + d["cord_diameter"] / 2
    stack = (count - 1) * d["bead_spacing"] + axial
    end_room = length / 2 - wall - d["stack_end"] - axial / 2
    line = d["line_from_near"] - length / 2
    line_room = d["stack_end"] + axial / 2 - stack - d["tape_width"] / 2 - abs(line)
    below = height - diameter / 2 - wall
    shift = below / tan(LOW_GAZE)
    side = min(d["slit_first"], d["lid_width"] - d["slit_first"] - 2 * d["cord_pitch"]) - diameter / 2 - wall
    between = d["cord_pitch"] - diameter
    near_tail = d["cord_length"] - length - 2 * seat - d["cord_tail"]
    spare = d["cord_supply"] - 3 * d["cord_length"]
    rooms = (hole - d["cord_diameter"], d["bead_spacing"] - axial, end_room, line_room - shift, spare)
    if count != 10 or min(rooms) <= 0:
        raise ValueError("Ten beads must slide, fit in either half and read clearly beside the line")
    if min(below, side, between) < FINGER:
        raise ValueError("A fingertip must reach every bead")
    if near_tail < d["cord_tail"]:
        raise ValueError("Each cord needs a taped end below both walls")
    return (
        f"Abacus fit: stack {stack:.2f} cm, {end_room:.2f} cm to the wall, {line_room:.2f} cm to the line "
        f"({shift:.2f} cm shift at a low gaze), {below:.2f} cm below, {side:.2f} cm beside, "
        f"{hole - d['cord_diameter']:.2f} cm bore, cord ends {d['cord_tail']:.1f} and {near_tail:.1f} cm"
    )


def _lid(d: dict, slits: list[float], card: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Build the open lid with taped, slit end walls and the counting line."""
    length, width, height, t = d["lid_length"], d["lid_width"], d["lid_height"], d["lid_thickness"]
    seat, gap = height - d["slit_depth"], d["cord_diameter"]
    box("Lid floor", (0, 0, t / 2), (width, length, t), card, 0.03)
    for side in (-1, 1):
        box("Long wall", (side * (width - t) / 2, 0, height / 2), (t, length, height), card, 0.05)
        for name, y, deep, paint in (
            ("Short wall", side * (length - t) / 2, t, card),
            ("Wall tape", side * (length / 2 + 0.02), 0.04, tape),
        ):
            box(name, (0, y, seat / 2), (width, deep, seat), paint, 0.01)
            edges = [-width / 2, *[x + s * gap / 2 for x in slits for s in (-1, 1)], width / 2]
            for left, right in zip(edges[::2], edges[1::2], strict=True):
                middle = ((left + right) / 2, y, (seat + height) / 2)
                box(f"{name} between slits", middle, (right - left, deep, d["slit_depth"]), paint, 0.01)
    line = d["line_from_near"] - length / 2
    box("Counting line", (0, line, t + 0.015), (width - 2 * t, d["tape_width"], 0.03), tape, 0.005)


def _cord(d: dict, x: float, paint: bpy.types.Material) -> None:
    """Run one cord below the floor, up both walls and through the two slits."""
    half, r = d["lid_length"] / 2, d["cord_diameter"] / 2
    seat = d["lid_height"] - d["slit_depth"] + r
    near = d["cord_length"] - 2 * half - 2 * (d["lid_height"] - d["slit_depth"]) - d["cord_tail"]
    out = half + 0.04 + r
    route = [(-half + near, -r), (-out, -r), (-out, seat), (out, seat), (out, -r), (half - d["cord_tail"], -r)]
    curve = bpy.data.curves.new("Cord", type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = r
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(route) - 1)
    for point, (y, z) in zip(spline.points, route, strict=True):
        point.co = (x, y, z, 1)
    obj = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(paint)


def assemble() -> None:
    """Check all bead positions on each cord and display 99 in the lid."""
    d = dimensions()
    bead = _bead_mesh(d)
    hole = 2 * min(hypot(v.co.x, v.co.z) for v in bead.vertices)
    axial = max(v.co.y for v in bead.vertices) - min(v.co.y for v in bead.vertices)
    diameter = 2 * max(hypot(v.co.x, v.co.z) for v in bead.vertices)
    fit = _check(d, hole, axial, diameter)

    card = material("Box card", (0.76, 0.54, 0.31), (18, 19, 24), 0.018)
    tape = material("Violet cloth tape", (0.22, 0.13, 0.43), (21, 21, 2), 0.008)
    ink = material("Dark marker", (0.02, 0.06, 0.09), (22, 21, 24), 0.002)
    cord_mat = material("Cream cord", (0.92, 0.86, 0.61), (15, 2, 15), 0.01)
    palette = [
        material("Teal hundred beads", (0.035, 0.50, 0.48), (15, 4, 15), 0.008),
        material("Gold ten beads", (0.94, 0.53, 0.065), (15, 4, 15), 0.008),
        material("Coral one beads", (0.81, 0.23, 0.12), (15, 4, 15), 0.008),
    ]
    slits = [d["slit_first"] + i * d["cord_pitch"] - d["lid_width"] / 2 for i in range(3)]
    _lid(d, slits, card, tape)
    # A bead hangs with the top of its bore on the cord.
    z = d["lid_height"] - d["slit_depth"] + d["cord_diameter"] - hole / 2
    end, spacing, count = d["stack_end"], d["bead_spacing"], d["beads_per_cord"]
    for x, place, active, paint in zip(slits, (100, 10, 1), (0, 9, 9), palette, strict=True):
        _cord(d, x, cord_mat)
        mesh = bead.copy()
        mesh.materials.append(paint)
        for y in [end - i * spacing for i in range(active)] + [-end + i * spacing for i in range(count - active)]:
            obj = bpy.data.objects.new(f"Bead {place}", mesh)
            bpy.context.collection.objects.link(obj)
            obj.location = (x, y, z)
        label = bpy.data.curves.new(f"Place label {place}", type="FONT")
        label.body = str(place)
        label.size = 2.6
        label.materials.append(ink)
        label_obj = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(label_obj)
        label_obj.location = (x + 0.8, 2.0, d["lid_thickness"] + 0.01)

    tabletop = material("Pale blue worktable", (0.50, 0.69, 0.77), (12, 12, 22), 0.009)
    box("Table", (0, 0, -1 - d["cord_diameter"]), (160, 160, 2), tabletop, 0.25)
    light((-30, -15, 41), (0, 0, 0), 10500, 25)
    light((25, 16, 29), (0, 0, 0), 5200, 29)
    print(fit)
