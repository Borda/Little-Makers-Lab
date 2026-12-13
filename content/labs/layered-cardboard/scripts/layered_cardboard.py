"""Build and check equal squares of layered corrugated cardboard.

Purpose: Show three flute arrangements with equal board area and thickness for the hand-bending comparison.
Scope: Read centimetres from out/geometry.json and model the liners, flutes and glue seam of each assembled square.
Usage: Run make model layered-cardboard from the repository root or use the illustrated lab build for the opening.
Outputs: Provide the shared studio with a tabletop scene and print the measured area, thickness and flute directions.
Failure: Raise an error if the flute envelopes, layer contact or directions fail the specified geometry checks.
Used by: Standalone lab proofing and chapter artwork. Relative bending effort needs a separate physical observation.
"""

from math import cos, isclose, radians, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh bounds in world coordinates."""
    return [(min(axis), max(axis)) for axis in zip(*(obj.matrix_world @ Vector(v) for v in obj.bound_box))]


def _flutes(d: dict, x: float, z: float, angle: int, kraft):
    """Sweep a corrugated sheet along the local X direction and turn it in the square."""
    side = d["side"]
    half = side / 2
    core = d["board_thickness"] - 2 * d["liner_thickness"]
    skin = d["flute_thickness"]
    samples = d["waves"] * 8
    amplitude = (core - skin) / 2
    if amplitude <= 0 or samples <= 0:
        raise ValueError("The folded sheet must fit inside the liner gap")
    vertices: list[tuple[float, float, float]] = []
    for i in range(samples + 1):
        across = side * i / samples - half
        height = amplitude * cos(tau * d["waves"] * i / samples)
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
    """Check all three assemblies against their common size and direction controls."""
    d = dimensions()
    side, height, liner, glue = (d[key] for key in ("side", "board_thickness", "liner_thickness", "glue_thickness"))
    kraft = material("Brown corrugated kraft", (0.57, 0.31, 0.13), (12, 12, 17), 0.018)
    board = material("Kraft liner", (0.73, 0.46, 0.23), (15, 15, 17), 0.013)
    paste = material("Dried adhesive", (0.41, 0.24, 0.12), (10, 10, 11), 0.005)
    for index, angles in enumerate(d["orientations"], start=-1):
        x = index * d["pitch"]
        bond = box("Bond seam", (x, 0, height + glue / 2), (side, side, glue), paste, 0)
        _, _, seam = _bounds(bond)
        for floor, contact, angle in zip((0, height + glue), seam, angles, strict=True):
            lower = box("Lower liner", (x, 0, floor + liner / 2), (side, side, liner), board, 0)
            upper = box("Upper liner", (x, 0, floor + height - liner / 2), (side, side, liner), board, 0)
            core = _flutes(d, x, floor + height / 2, angle, kraft)
            bpy.context.view_layer.update()
            cx, cy, cz = _bounds(core)
            lx, ly, lz = _bounds(lower)
            ux, uy, uz = _bounds(upper)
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
        print(f"Layer fit verified: {side:g} × {side:g} cm, thickness {2 * height + glue:g} cm, flute axes {angles}")
    print(f"Nominal test lift: {d['test_lift']:g} cm above the table")
    table = material("Dusty blue tabletop", (0.05, 0.25, 0.34), (11, 11, 11), 0.01)
    box("Table", (0, 0, -0.5), (150, 100, 1), table, 0)
    light((-22, -9, 29), (0, 0, 0), 8500, 17)
    light((20, 10, 24), (0, 0, 0), 3900, 15)
