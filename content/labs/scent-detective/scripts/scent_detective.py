"""Build the three matching scent cups and check that their napkin covers fit.

Purpose: Model the setup that keeps the ingredients out of sight during the guessing game.
Scope: Dimensions are in centimetres. Each cup carries one napkin square held below the rim
    by a rubber band. The hanging corners have to stay clear of the table and of the next cup.
Usage: Run make model scent-detective or make render scent-detective from the repository root.
Outputs: Add cups, napkins, bands, a tabletop and lights to the shared studio scene.
Failure: Raise an error when a cover is too small or too long, a sample touches it or cups interfere.
Used by: The Little Makers Lab Blender model check and illustrated opening. The meshes
    establish geometry and leave scent strength and usability to a physical trial.
"""

from itertools import pairwise
from math import cos, pi, radians, sin

import bpy
from geometry import cardboard_ring, flat_disc, mesh_extent, mesh_object
from studio import box, dimensions, light, material


def cover(x: float, d: dict, surface: bpy.types.Material) -> bpy.types.Object:
    """Drape a square napkin over one cup, with a flat top and a skirt that follows its straight hems."""
    rim, half, height = d["cup_diameter"] / 2 + 0.06, d["napkin_side"] / 2, d["cup_height"] + 0.06
    sides, rows = 144, 16
    points = [(x, 0, height)]
    for row in range(rows + 1):
        for side in range(sides):
            angle = 2 * pi * side / sides
            drop = (half / max(abs(cos(angle)), abs(sin(angle))) - rim) * row / rows
            loose = max(0, drop - d["band_drop"])
            fold = 0.16 * loose / 3 * sin(12 * angle)
            radius = rim + 0.12 * loose + fold
            points.append((x + radius * cos(angle), radius * sin(angle), height - drop))
    faces: list[tuple[int, ...]] = [(0, 1 + side, 1 + (side + 1) % sides) for side in range(sides)]
    for row in range(rows):
        for side in range(sides):
            after = (side + 1) % sides
            low, high = 1 + (row + 1) * sides, 1 + row * sides
            faces.append((high + side, low + side, low + after, high + after))
    return mesh_object("Napkin cover", points, faces, surface)


def assemble() -> None:
    """Check the covers, the sample clearance and the space between cups."""
    d = dimensions()
    cup_radius = d["cup_diameter"] / 2
    height, wall, spacing = d["cup_height"], d["cup_wall"], d["cup_spacing"]
    cup = material("Opaque teal cup", (0.055, 0.31, 0.34), (9, 9, 9), 0.005)
    napkin = material("White paper napkin", (0.86, 0.86, 0.83), (19, 19, 15), 0.003)
    rubber = material("Red rubber band", (0.72, 0.13, 0.09), (18, 18, 18), 0.001)
    table = material("Pale wooden tabletop", (0.62, 0.49, 0.33), (1, 18, 18), 0.012)

    hem = d["napkin_side"] / 2 - cup_radius
    corner = d["napkin_side"] / 2 / cos(radians(45)) - cup_radius
    if hem <= d["band_drop"] + 1:
        raise ValueError("The napkin does not reach far enough below the band")
    if corner >= height:
        raise ValueError("The napkin corners touch the table")
    clearance = height - wall - d["sample_height"]
    if clearance <= 0:
        raise ValueError("The sample touches the napkin")

    edges = []
    for x in (-spacing, 0, spacing):
        flat_disc("Cup base", (x, 0, wall / 2), cup_radius, wall, cup)
        cardboard_ring("Cup wall", (x, 0, 0), cup_radius, wall, height, cup)
        edges.append(mesh_extent(cover(x, d, napkin), 0))
        bpy.ops.mesh.primitive_torus_add(
            major_segments=96,
            minor_segments=12,
            location=(x, 0, height - d["band_drop"]),
            major_radius=cup_radius + 0.14,
            minor_radius=0.12,
        )
        band = bpy.context.object
        band.name = "Rubber band"
        band.data.materials.append(rubber)
    gap = min(right[0] - left[1] for left, right in pairwise(edges))
    if gap <= 0:
        raise ValueError("Neighbouring napkins touch")

    print(
        f"Scent cups: hem {hem:.1f} cm and corner {corner:.1f} cm below the rim, "
        f"gap between covers {gap:.1f} cm, sample clearance {clearance:.1f} cm"
    )
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -13, 30), (0, 0, 0), 1450, 26)
    light((17, 7, 18), (0, 0, 0), 480, 18)
