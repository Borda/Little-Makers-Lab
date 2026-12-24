"""Build the common ramp and show two equal starting portions.

Purpose: Let readers match the smooth board, the support, the lanes and the village mark to a tabletop setup.
Scope: Read centimetres from the isolated geometry record. Each smooth patch represents a starting portion on the
    same surface. It supplies neither a predicted travel distance nor a physical comparison of the liquids.
Usage: Run make model lava-flows or make render lava-flows from the repository root.
Outputs: Populate the shared Blender studio with a ramp, spill tray, book, two flowing shapes, two edge tapes and their marks.
Failure: Reject a mark beyond the board, traces too near the edges, or a ramp that misses either of its bearing surfaces.
Used by: The worksheet build and the standalone studio preparation workflow.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _trace(
    name: str, origin: float, y: float, length: float, transform: Matrix, fluid: bpy.types.Material
) -> bpy.types.Object:
    """Shape a long narrow lobe for the illustration, sitting on the board plane."""
    vertices = []
    sections = 30
    ring = 12
    for i in range(sections + 1):
        progress = i / sections
        bell = max(sin(pi * progress), 0.0001)
        width = 1.5 * bell**0.48 * (1 - 0.44 * progress)
        depth = 0.26 * bell**0.65 * (1.3 - 0.65 * progress)
        for j in range(ring):
            angle = 2 * pi * j / ring
            vertices.append(
                transform
                @ Vector(
                    (
                        origin + length * progress,
                        y + width * cos(angle) + 0.36 * progress**2,
                        depth * (1 + sin(angle)) / 2,
                    )
                )
            )
    faces: list[tuple[int, ...]] = [
        (i * ring + j, i * ring + (j + 1) % ring, (i + 1) * ring + (j + 1) % ring, (i + 1) * ring + j)
        for i in range(sections)
        for j in range(ring)
    ]
    faces.extend((tuple(reversed(range(ring))), tuple(range(sections * ring, (sections + 1) * ring))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    mesh.materials.append(fluid)
    for face in mesh.polygons:
        face.use_smooth = True
    return shape


def _house(centre: Vector, transform: Matrix, colour: bpy.types.Material) -> None:
    """Draw the small village house flat on the tape, its roof pointing up the page."""
    outline = ((-0.65, -0.7), (0.65, -0.7), (0.65, 0.05), (0, 0.75), (-0.65, 0.05))
    mesh = bpy.data.meshes.new("Village house")
    mesh.from_pydata([transform @ (centre + Vector((x, y, 0))) for x, y in outline], [], [tuple(range(5))])
    mesh.materials.append(colour)
    bpy.context.collection.objects.link(bpy.data.objects.new("Village house", mesh))


def assemble() -> None:
    """Seat the ramp and place both flow lanes and marks in its local plane."""
    d = dimensions()
    length, width, thickness = d["board"]
    tray_x, tray_y = d["tray_inside"]
    wall = d["tray_wall"]
    base = d["tray_bottom"]
    book_length, book_depth, book_height = d["book"]
    overlap = d["book_overlap"]
    slope = asin(book_height / (length - overlap))
    tilt = Matrix.Rotation(slope, 4, "Y")
    bottom_end = tilt @ Vector((length / 2, 0, -thickness / 2))
    board_centre = Vector((0, 0, base - bottom_end.z))
    board_pose = Matrix.Translation(board_centre) @ tilt
    surface_pose = board_pose @ Matrix.Translation(Vector((0, 0, thickness / 2)))

    ramp = material("Ivory polyethylene board", (0.90, 0.91, 0.83), (11, 11, 11), 0.015, 0.56)
    enamel = material("Ink blue baking pan", (0.05, 0.15, 0.27), (10, 10, 10), 0.015, 0.35)
    cloth = material("Deep teal book cover", (0.03, 0.30, 0.34), (11, 11, 11), 0.03)
    paper = material("Book pages", (0.76, 0.69, 0.57), (0.2, 0.2, 16), 0.03)
    tape = material("Yellow paper tape", (0.90, 0.66, 0.22), (12, 12, 12), 0.008)
    pencil = material("Dark pencil mark", (0.03, 0.05, 0.09), (12, 12, 12), 0.004)
    village = material("Red house drawing", (0.75, 0.10, 0.05), (12, 12, 12), 0.004)
    honey = material("Amber honey", (0.64, 0.20, 0.012), (1, 1, 1), 0.003, 0.21)
    ketchup = material("Tomato ketchup", (0.59, 0.021, 0.015), (2, 2, 2), 0.025, 0.38)

    board = box("Smooth cutting board", board_centre, (length, width, thickness), ramp, 0.015)
    board.rotation_euler.y = slope
    rest = board_pose @ Vector((-length / 2 + overlap, 0, -thickness / 2))
    book_x = rest.x - book_length / 2
    for z in (base + 0.11, base + book_height - 0.11):
        box("Book cover", (book_x, 0, z), (book_length, book_depth, 0.22), cloth, 0.008)
    box(
        "Book pages",
        (book_x, 0, base + book_height / 2),
        (book_length - 0.3, book_depth - 0.3, book_height - 0.44),
        paper,
        0.06,
    )
    tray_centre = -3
    box("Drip tray floor", (tray_centre, 0, base / 2), (tray_x + 2 * wall, tray_y + 2 * wall, base), enamel, 0.11)
    for side in (-1, 1):
        cy = side * (tray_y + wall) / 2
        cx = tray_centre + side * (tray_x + wall) / 2
        box("Tray side", (tray_centre, cy, base + 0.6), (tray_x + 2 * wall, wall, 1.2), enamel, 0.15)
        box("Tray end", (cx, 0, base + 0.6), (wall, tray_y, 1.2), enamel, 0.15)

    start = -length / 2 + d["mark_from_top"]
    mark = start + d["village_from_mark"]
    tape_width = d["tape_width"]
    if d["lane_offset"] + 1.6 > width / 2 - tape_width:
        raise ValueError("The portions must stay clear of the edge tapes")
    for side in (-1, 1):
        y = side * (width - tape_width) / 2
        strip = box("Edge tape", surface_pose @ Vector((0, y, 0.02)), (length, tape_width, 0.04), tape, 0.01)
        strip.rotation_euler.y = slope
        line = box("Start line", surface_pose @ Vector((start, y, 0.05)), (0.25, tape_width, 0.03), pencil, 0.005)
        line.rotation_euler.y = slope
        _house(Vector((mark, y, 0.06)), surface_pose, village)

    # Show equal starting portions in separate lanes before either flow advances.
    offset = d["lane_offset"]
    for name, lane, reach, colour in (
        ("Honey portion", -offset, 3.2, honey),
        ("Ketchup portion", offset, 3.2, ketchup),
    ):
        shape = _trace(name, start, lane, reach, surface_pose, colour)
        back_to_board = surface_pose.inverted()
        positions = [back_to_board @ v.co for v in shape.data.vertices]
        if max(abs(p.y) for p in positions) >= width / 2 or max(p.x for p in positions) >= length / 2:
            raise ValueError(f"{name} leaves its board")
        if min(p.z for p in positions) < -0.0001 or any(p.y * lane < 0 for p in positions):
            raise ValueError(f"{name} penetrates the board or crosses into the other lane")
    bpy.context.view_layer.update()
    measured_low = min((board.matrix_world @ Vector(vertex)).z for vertex in board.bound_box)
    if not isclose(measured_low, base, abs_tol=0.0001) or not isclose(rest.z, base + book_height, abs_tol=0.0001):
        raise ValueError("Both ends must touch their supporting surfaces")
    if not (tray_centre - tray_x / 2 < book_x - book_length / 2 and bottom_end.x < tray_centre + tray_x / 2):
        raise ValueError("The support and board must fit within the tray")
    print(
        f"Ramp fit verified: {book_height:g} cm book, contact span {length - overlap:g} cm, {mark - start:g} cm to village"
    )
    table = material("Powder blue worktop", (0.51, 0.64, 0.71), (8, 8, 8), 0.01)
    box("Table", (0, 0, -0.7), (150, 150, 1.4), table, 0.12)
    light((-23, -15, 37), Vector((0, 0, 2)), 15000, 25)
    light((20, 18, 30), Vector((0, 0, 2)), 8800, 21)
