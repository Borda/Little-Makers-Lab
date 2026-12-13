"""Build the open paper horn used in the whisper comparison.

Purpose: Model both openings and the rolled paper seam in centimetres for the print opening.
Scope: Read the lab dimensions and build the shell, a tape patch across its overlap and a background.
    Check the aperture diameters, axial length and approximate space required to develop the cone on A4.
Usage: Run make model paper-amplifier or make lab paper-amplifier from the repository root.
Outputs: Populate the shared Blender scene with the horn resting on a contrasting tabletop.
Failure: Mismatched apertures or a developed paper shape that exceeds the sheet stop the build.
Used by: The lab builder. The model checks physical proportions. Sound direction and perceived level
    are observations to make with a real cone and listener.
"""

from math import atan, cos, dist, hypot, isclose, pi, sin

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
    """Check the rolled fit, leaving the seam visible at the top of the horn."""
    d = dimensions()
    length, thickness = d["length"], d["paper_thickness"]
    throat, mouth = d["throat"] / 2, d["mouth"] / 2
    slope = (mouth - throat) / length
    tilt = atan(slope)
    development = hypot(length, mouth - throat)
    outer_arc = development * mouth / (mouth - throat)
    inner_arc = outer_arc - development
    half_sector = pi * mouth / outer_arc
    overlap = d["seam_overlap"]
    sheet_width, sheet_height = d["paper"]
    if outer_arc - inner_arc * cos(half_sector) + overlap > sheet_width:
        raise ValueError("The developed horn is too wide for A4")
    if 2 * outer_arc * sin(half_sector) + overlap > sheet_height:
        raise ValueError("The developed horn is too long for A4")

    def point(x: float, angle: float, lift: float = 0) -> tuple[float, float, float]:
        """Place one point on a horn whose bottom edge lies on the table."""
        radius = throat + slope * x + lift
        radial_z = radius * cos(angle)
        return (
            x * cos(tilt) - radial_z * sin(tilt) - length / 2,
            radius * sin(angle),
            x * sin(tilt) + radial_z * cos(tilt) + throat * cos(tilt) + thickness / 2,
        )

    shell_steps = 128
    angles = [2 * pi * index / shell_steps for index in range(shell_steps + 1)]
    points = [point(x, a) for x in (0, length) for a in (*angles, 2 * pi + overlap / (throat + slope * x))]
    small_ring, big_ring = [points[index : index + shell_steps + 1] for index in (0, shell_steps + 2)]
    small_diameter, big_diameter = (dist(ring[0], ring[shell_steps // 2]) for ring in (small_ring, big_ring))
    measured_length = dist(point(0, 0, -throat), point(length, 0, -mouth))
    for label, measured, expected in (
        ("Narrow aperture", small_diameter, d["throat"]),
        ("Wide aperture", big_diameter, d["mouth"]),
        ("Axial length", measured_length, length),
        ("Table clearance", min(p[2] for p in points) - thickness / 2, 0),
    ):
        if not isclose(measured, expected, abs_tol=0.005):
            raise ValueError(f"{label}: measured {measured:g} cm; expected {expected:g} cm")
        print(f"Paper horn fit: {label} {measured:.3f} cm")

    paper = material("Apricot paper", (0.92, 0.39, 0.15), (3, 3, 3), 0.008)
    tape = material("Cream tape", (0.97, 0.84, 0.51), (2, 2, 2), 0.005, 0.45)
    table = material("Blue tabletop", (0.13, 0.26, 0.33), (0.2, 1, 0.8), 0.05)
    _shell("Paper horn", points, paper, thickness)
    patch = [point(x, a / 40, 0.028) for x in (0.29 * length, 0.63 * length) for a in range(-9, 17)]
    _shell("Tape over the seam", patch, tape, 0.01)
    box("Tabletop", (0, 0, -0.51), (95, 95, 1), table, 0.03)
    light((2, -22, 38), (0, 0, 3), 2600, 26)
    light((20, 19, 20), (0, 0, 3), 1200, 23)
