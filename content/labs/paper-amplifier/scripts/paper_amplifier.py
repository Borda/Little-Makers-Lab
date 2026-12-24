"""Roll one uncut A4 sheet into the paper horn used in the whisper comparison.

Purpose: Model both openings and the rolled paper seam in centimetres for the print opening.
Scope: Read the lab dimensions, roll the whole rectangle round a cone and add two strips of tape and a background.
    Check both opening diameters, the overlap of the corners at the wide end and the contact with the table.
Usage: Run make model paper-amplifier or make lab paper-amplifier from the repository root.
Outputs: Populate the shared Blender scene with the horn resting on a contrasting tabletop.
Failure: Mismatched openings, a lifted horn or corners that do not meet at the wide end stop the build.
Used by: The lab builder. The model checks physical proportions. Sound direction and perceived level
    are observations to make with a real cone and listener.
"""

from math import asin, atan2, cos, dist, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _shell(name: str, points: list[tuple], ink: bpy.types.Material, thickness: float) -> None:
    """Finish a two-row ruled surface with a visible paper edge."""
    row_size = len(points) // 2
    faces = [(i, i + 1, i + row_size + 1, i + row_size) for i in range(row_size - 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(ink)
    modifier = obj.modifiers.new("Sheet thickness", "SOLIDIFY")
    modifier.thickness = thickness
    for polygon in mesh.polygons:
        polygon.use_smooth = True


def assemble() -> None:
    """Roll the whole sheet, check both ends and leave the seam visible beside the top of the horn."""
    d = dimensions()
    thickness, gap = d["paper_thickness"], d["layer_gap"]
    side, half_width = d["paper"][0], d["paper"][1] / 2
    slope = (d["mouth"] - d["throat"]) / 2 / side
    tilt = asin(slope)
    near = d["throat"] / 2 / slope
    far = near + side
    corner, last = atan2(half_width, far), atan2(half_width, near)

    def point(slant: float, turn: float, lift: float = 0) -> tuple[float, float, float]:
        """Place one point of the sheet, given its distance from the cone tip and its angle on the flat sheet."""
        angle = turn / slope
        radius = slant * slope + gap * angle / tau + lift
        along, up = slant * cos(tilt), -radius * cos(angle)
        return (
            along * cos(tilt) - up * sin(tilt) - near - side / 2,
            radius * sin(angle),
            along * sin(tilt) + up * cos(tilt) + thickness / 2,
        )

    def outer(turn: float) -> float:
        """Return where a line from the cone tip leaves the sheet, through the wide end or through a short side."""
        return far / cos(turn) if abs(turn) <= corner else half_width / sin(abs(turn))

    turns = sorted({last * step / 160 for step in range(-160, 161)} | {corner, -corner})
    points = [point(near / cos(turn), turn) for turn in turns] + [point(outer(turn), turn) for turn in turns]
    opposite = pi * slope
    narrow, wide = (dist(point(slant, 0), point(slant, opposite)) for slant in (near, far))
    overlap = 2 * (corner - opposite) * outer(corner)
    lip = 2 * outer(corner) * slope
    lowest = min(p[2] for p in points) - thickness / 2
    for label, measured, expected in (
        ("Narrow end", narrow, d["throat"]),
        ("Wide end", wide, d["mouth"]),
        ("Table clearance", lowest, 0),
    ):
        if not isclose(measured, expected, abs_tol=0.05):
            raise ValueError(f"{label}: measured {measured:g} cm; expected {expected:g} cm")
        print(f"Paper horn fit: {label} {measured:.3f} cm")
    if overlap < d["smallest_overlap"]:
        raise ValueError(f"The sheet overlaps only {overlap:.2f} cm at the wide end")
    print(f"Paper horn fit: overlap at the wide end {overlap:.2f} cm, diameter at the corners {lip:.2f} cm")

    paper = material("Apricot paper", (0.92, 0.39, 0.15), (3, 3, 3), 0.008)
    tape = material("Cream tape", (0.97, 0.84, 0.51), (2, 2, 2), 0.005, 0.45)
    table = material("Blue tabletop", (0.13, 0.26, 0.33), (0.2, 1, 0.8), 0.05)
    _shell("Paper horn", points, paper, thickness)
    for index, slant in enumerate((far - 0.95, far - 5.75)):
        seam = asin(half_width / slant)
        reach = 2.5 / slant
        patch = [
            point(row, seam + reach * step / 12, 0.03) for row in (slant - 1, slant + 1) for step in range(-12, 13)
        ]
        _shell(f"Tape over the seam {index + 1}", patch, tape, 0.01)
    box("Tabletop", (0, 0, -0.51), (95, 95, 1), table, 0.03)
    light((2, -22, 38), (0, 0, 3), 2600, 26)
    light((20, 19, 20), (0, 0, 3), 1200, 23)
