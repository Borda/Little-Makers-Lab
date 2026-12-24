"""Build and check equal pairs of layered corrugated cardboard.

Purpose: Show three channel arrangements with equal board size and thickness for the table-edge bending comparison.
Scope: Read centimetres from out/geometry.json and model the liners, flutes and glue seam of each assembled pair.
Usage: Run make model layered-cardboard from the repository root or use the illustrated lab build for the opening.
Outputs: Provide the shared studio with a tabletop scene and print the measured area, thickness and flute directions.
Failure: Raise an error if the flute envelopes, layer contact or directions fail the specified geometry checks.
Used by: Standalone lab proofing and chapter artwork. Relative bending effort needs a separate physical observation.
"""

from math import cos, isclose, radians, tau

import bpy
from geometry import box_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def _flutes(d: dict, x: float, z: float, angle: int, kraft):
    """Sweep a corrugated sheet along the local X direction and turn it in the piece."""
    along_side, across_side = (d["length"], d["width"]) if angle == 90 else (d["width"], d["length"])
    half = along_side / 2
    core = d["board_thickness"] - 2 * d["liner_thickness"]
    skin = d["flute_thickness"]
    waves = round(across_side / d["wave_length"])
    samples = waves * 8
    amplitude = (core - skin) / 2
    if amplitude <= 0 or samples <= 0:
        raise ValueError("The folded sheet must fit inside the liner gap")
    vertices: list[tuple[float, float, float]] = []
    for i in range(samples + 1):
        across = across_side * i / samples - across_side / 2
        height = amplitude * cos(tau * waves * i / samples)
        vertices.extend((along, across, height + dz) for dz in (-skin / 2, skin / 2) for along in (-half, half))
    faces = [(0, 1, 3, 2), (4 * samples, 4 * samples + 2, 4 * samples + 3, 4 * samples + 1)]
    for i in range(0, 4 * samples, 4):
        faces.extend(
            [
                (i, i + 4, i + 5, i + 1),
                (i + 2, i + 3, i + 7, i + 6),
                (i, i + 2, i + 6, i + 4),
                (i + 1, i + 5, i + 7, i + 3),
            ]
        )
    mesh = bpy.data.meshes.new("Corrugated kraft sheet")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    sheet = bpy.data.objects.new("Flutes", mesh)
    bpy.context.collection.objects.link(sheet)
    sheet.location = (x, 0, z)
    sheet.rotation_euler.z = radians(angle)
    sheet.data.materials.append(kraft)
    return sheet


def assemble() -> None:
    """Check all three assemblies against their common length, width and direction controls."""
    d = dimensions()
    length, width, height, liner, glue = (
        d[key] for key in ("length", "width", "board_thickness", "liner_thickness", "glue_thickness")
    )
    if not isclose(d["overhang"], length / 2):
        raise ValueError("The marked line must lie halfway along the pair")
    kraft = material("Brown corrugated kraft", (0.57, 0.31, 0.13), (12, 12, 17), 0.018)
    board = material("Kraft liner", (0.73, 0.46, 0.23), (15, 15, 17), 0.013)
    paste = material("Dried adhesive", (0.41, 0.24, 0.12), (10, 10, 11), 0.005)
    pencil = material("Pencil line", (0.05, 0.08, 0.13), (12, 12, 12), 0.003)
    for index, angles in enumerate(d["orientations"], start=-1):
        x = index * d["pitch"]
        bond = box("Bond seam", (x, 0, height + glue / 2), (width, length, glue), paste, 0)
        _, _, seam = box_bounds(bond)
        for floor, contact, angle in zip((0, height + glue), seam, angles, strict=True):
            lower = box("Lower liner", (x, 0, floor + liner / 2), (width, length, liner), board, 0)
            upper = box("Upper liner", (x, 0, floor + height - liner / 2), (width, length, liner), board, 0)
            core = _flutes(d, x, floor + height / 2, angle, kraft)
            bpy.context.view_layer.update()
            cx, cy, cz = box_bounds(core)
            lx, ly, lz = box_bounds(lower)
            ux, uy, uz = box_bounds(upper)
            # The core touches both liners, which align with the mating board face and glue.
            pairs = zip(
                (*cx, *cy, *lx, *ly, *cz, lz[0], uz[1]), (*ux, *uy, *ux, *uy, lz[1], uz[0], floor, floor + height)
            )
            direction = (core.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
            if not (
                all(isclose(actual, expected, abs_tol=0.00001) for actual, expected in pairs)
                and isclose(contact, uz[1] if floor == 0 else lz[0], abs_tol=0.00001)
                and isclose(direction.x, cos(radians(angle)), abs_tol=0.00001)
            ):
                raise ValueError(f"{angle}° board core or layer does not meet its measured liner and bond")
        line = d["line_thickness"]
        box("Pencil line", (x, 0, 2 * height + glue + line / 2), (width, 0.12, line), pencil, 0)
        print(f"Layer fit verified: {length:g} × {width:g} cm, thickness {2 * height + glue:g} cm, flute axes {angles}")
    print(f"Marked line and free end: {d['overhang']:g} cm")
    table = material("Pale blue tabletop", (0.42, 0.58, 0.64), (11, 11, 11), 0.01)
    box("Table", (0, 0, -0.5), (150, 100, 1), table, 0)
    light((-22, -9, 29), (0, 0, 0), 8500, 17)
    light((20, 10, 24), (0, 0, 0), 3900, 15)
