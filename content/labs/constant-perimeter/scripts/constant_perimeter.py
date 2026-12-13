"""Lay a single length of string around different rectangles on squared paper.

Purpose: Let a reader count the rows and columns inside a rabbit pen on a tabletop.
Scope: Read centimetres and cell counts from out/geometry.json. Treat the string as a round cord with
    ideal square bends and touching ends. The grid represents pencil marks on the face of the sheet.
    Actual corner rounding, the grip of helping hands and the behaviour of fibres are outside this model.
Usage: Run make model constant-perimeter or make render constant-perimeter from the repository root.
Outputs: Leave the three-row pen, paper, grid, table and lighting in the studio scene.
Failure: Raise ValueError before export if the string misses the grid, changes length or leaves the paper.
Used by: tools/studio.py during local model checks and illustrated lab and chapter builds.
"""

from math import cos, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _fence(corners, radius, cotton):
    """Sweep a round cord around four mitred bends and return its measured corner centres."""
    vertices = []
    faces = []
    samples = 24
    # The diagonal at a bend extends the cylinder by one radius in both directions.
    for i, (x, y) in enumerate(corners):
        dx, dy = [(-1, -1), (1, -1), (1, 1), (-1, 1)][i]
        for j in range(samples):
            angle = j * tau / samples
            offset = radius * cos(angle)
            vertices.append((x + dx * offset, y + dy * offset, radius * (1 + sin(angle))))
            a = i * samples + j
            b = i * samples + (j + 1) % samples
            faces.append((a, (a + samples) % (4 * samples), (b + samples) % (4 * samples), b))
    mesh = bpy.data.meshes.new("Cotton cord")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cord = bpy.data.objects.new("Fence", mesh)
    bpy.context.collection.objects.link(cord)
    mesh.materials.append(cotton)
    for face in mesh.polygons:
        face.use_smooth = True

    # Opposite points on each cross section recover the path independently of string thickness.
    centres = []
    for i in range(0, len(vertices), samples):
        bottom = mesh.vertices[i + 3 * samples // 4].co
        top = mesh.vertices[i + samples // 4].co
        centres.append((top + bottom) / 2)
    return cord, centres


def assemble() -> None:
    """Check all four fences against the pencil lines and keep the middle trial in view."""
    d = dimensions()
    width, height = d["paper"]
    cell, radius = d["cell"], d["diameter"] / 2
    if not 0 < 2 * radius < cell or d["columns"] * cell >= width or d["rows"] * cell >= height:
        raise ValueError("Leave a margin around the grid and space to see inside each square")
    paper = material("Ivory paper", (0.96, 0.91, 0.78), (60, 60, 60), 0.002)
    sheet = box("Paper", (0, 0, -d["thickness"] / 2), (width, height, d["thickness"]), paper, 0.008)
    graphite = material("Pencil", (0.065, 0.12, 0.18), (60, 60, 60), 0.001)
    columns = [
        box("Column", ((i - d["columns"] / 2) * cell, 0, 0), (0.025, d["rows"] * cell, 0.002), graphite, 0)
        for i in range(d["columns"] + 1)
    ]
    rows = [
        box("Row", (0, (i - d["rows"] / 2) * cell, 0), (d["columns"] * cell, 0.025, 0.002), graphite, 0)
        for i in range(d["rows"] + 1)
    ]
    surface = sheet.location.z + sheet.dimensions.z / 2
    cotton = material("Tangerine cotton", (1.0, 0.084, 0.006), (70, 70, 70), 0.013)
    for index, (nr, nc) in enumerate(d["pens"]):
        if not (0 < nr < len(rows) - 1 and 0 < nc < len(columns) - 1):
            raise ValueError("The pen must fit one square in from the lower left")
        left, right = columns[1].location.x, columns[1 + nc].location.x
        bottom, top = rows[1].location.y, rows[1 + nr].location.y
        corners = [(left, bottom), (right, bottom), (right, top), (left, top)]
        cord, centres = _fence(corners, radius, cotton)
        for centre, (x, y) in zip(centres, corners, strict=True):
            if (centre - Vector((x, y, surface + radius))).length > 1e-5:
                raise ValueError("The cord must touch the paper at every marked corner")
        sides = [(point - centres[i - 1]).length for i, point in enumerate(centres)]
        perimeter, area = sum(sides), sides[0] * sides[1]
        if not isclose(perimeter, d["length"], abs_tol=1e-5) or not isclose(area, nr * nc * cell**2, abs_tol=1e-5):
            raise ValueError(f"Check the {nr} by {nc} pen: {perimeter:g} cm around, {area:g} square cm inside")
        print(f"Pen verified: {nr} by {nc}, {perimeter:g} cm around, {area:g} square cm inside")
        if index != 1:
            bpy.data.objects.remove(cord, do_unlink=True)
    table = material("Blue stained oak", (0.018, 0.19, 0.27), (0.45, 16, 16), 0.016)
    box("Table", (0, 0, -d["thickness"] - 1), (100, 100, 2), table, 0)
    light((-8, 4, 12), (0, 0, 0), 1200, 6)
    light((7, -7, 9), (0, 0, 0), 400, 9)
