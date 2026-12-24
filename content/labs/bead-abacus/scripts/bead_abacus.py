"""Build the three-cord abacus and check its clearance in all counting positions.

Purpose: Model a real-size cardboard abacus, including the ten sliding beads on each cord.
Scope: Use nominal dimensions in centimetres and treat each bead's separate bore and exterior as rigid surfaces.
Usage: Run make model bead-abacus or make render bead-abacus from the repository root.
Outputs: Provide the Blender scene for 99 and log the smallest stack and bore clearances.
Failure: Raise an error if either half cannot store ten beads, the cords cannot reach around the board, or the bore is too narrow.
Used by: The shared Blender studio for the card opening and cover artwork. Tape strength and physical sliding need a bench trial.
"""

from math import cos, hypot, pi, sin

import bpy
from studio import box, dimensions, light, material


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


def assemble() -> None:
    """Check all bead positions on each cord and display 99 on the counting board."""
    d = dimensions()
    width, length, thickness = d["board_width"], d["board_depth"], d["board_thickness"]
    cord, pitch, count = d["cord_diameter"], d["cord_pitch"], d["beads_per_cord"]
    bead = _bead_mesh(d)
    hole = 2 * min(hypot(v.co.x, v.co.z) for v in bead.vertices)
    axial = max(v.co.y for v in bead.vertices) - min(v.co.y for v in bead.vertices)
    diameter = 2 * max(hypot(v.co.x, v.co.z) for v in bead.vertices)
    spacing, end = d["bead_spacing"], d["stack_end"]
    centre_room = end - (count - 1) * spacing - axial / 2
    edge_room = length / 2 - end - axial / 2
    and_back = (d["cord_length"] - length - 2 * (thickness + diameter / 2)) / 2
    if count != 10 or min(hole - cord, spacing - axial, centre_room, edge_room, pitch - diameter, and_back) <= 0:
        raise ValueError("The decimal stacks must slide on the cords and fit on both halves of the board")
    if pitch + diameter / 2 >= width / 2:
        raise ValueError("The outer beads must stay over the board")

    card = material("Box card", (0.72, 0.49, 0.27), (18, 19, 24), 0.018)
    tape = material("Cloth-backed tape", (0.86, 0.77, 0.55), (21, 21, 2), 0.008)
    ink = material("Indigo markings", (0.038, 0.12, 0.15), (22, 21, 24), 0.002)
    cord_mat = material("Cream cord", (0.92, 0.86, 0.61), (15, 2, 15), 0.01)
    palette = [
        material("Teal hundred beads", (0.035, 0.50, 0.48), (15, 4, 15), 0.008),
        material("Gold ten beads", (0.94, 0.53, 0.065), (15, 4, 15), 0.008),
        material("Coral one beads", (0.81, 0.23, 0.12), (15, 4, 15), 0.008),
    ]
    box("Cardboard backing", (0, 0, thickness / 2), (width, length, thickness), card, 0.08)
    box("Midline", (0, 0, thickness + 0.005), (width - 1, 0.12, 0.01), ink, 0.006)
    z = thickness + diameter / 2
    for index, (place, active) in enumerate(((100, 0), (10, 9), (1, 9))):
        x = (index - 1) * pitch
        string = bpy.data.curves.new(f"Cord {place}", type="CURVE")
        string.dimensions = "3D"
        string.bevel_depth = cord / 2
        string.bevel_resolution = 3
        route = string.splines.new("POLY")
        route.points.add(7)
        coords = [
            (x, -length / 2 + and_back, 0, 1),
            (x, -length / 2, 0, 1),
            (x, -length / 2, thickness + cord / 2, 1),
            (x, -length / 2 + 0.6, z, 1),
            (x, length / 2 - 0.6, z, 1),
            (x, length / 2, thickness + cord / 2, 1),
            (x, length / 2, 0, 1),
            (x, length / 2 - and_back, 0, 1),
        ]
        for point, co in zip(route.points, coords, strict=True):
            point.co = co
        obj = bpy.data.objects.new(string.name, string)
        bpy.context.collection.objects.link(obj)
        string.materials.append(cord_mat)
        mesh = bead.copy()
        mesh.materials.append(palette[index])
        positions = [end - i * spacing for i in range(active)] + [-end + i * spacing for i in range(count - active)]
        for position in positions:
            obj = bpy.data.objects.new(f"Bead {place}", mesh)
            bpy.context.collection.objects.link(obj)
            obj.location = (x, position, z)
        label = bpy.data.curves.new(f"Place label {place}", type="FONT")
        label.body = str(place)
        label.size = 2.4
        label.materials.append(ink)
        label_obj = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(label_obj)
        label_obj.location = (x + (1.0 if active else 0.3), 9.7, thickness + 0.01)
        for side in (-1, 1):
            box("Tape on reverse", (x, side * (length / 2 - 0.50), -0.035), (1.55, 1.00, 0.09), tape, 0.025)

    tabletop = material("Pale blue worktable", (0.50, 0.69, 0.77), (12, 12, 22), 0.009)
    box("Table", (0, 0, -1.14), (160, 160, 2), tabletop, 0.25)
    light((-30, -15, 41), (0, 0, 0), 10500, 25)
    light((25, 16, 29), (0, 0, 0), 5200, 29)
    print(
        f"Abacus fit: 10 beads per zone, {centre_room:.2f} cm to midline, {edge_room:.2f} cm at end, {hole - cord:.2f} cm bore clearance"
    )
