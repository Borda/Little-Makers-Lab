"""Build the sky wheel with three paper star groups and a fixed horizon.

Purpose: Check how far each group travels from the paper pivot and how that compares to the card edge.
Scope: Show the tabletop model and its deliberately simplified horizon. The paper stars are original marks for comparing
    three distances from the centre. Their positions do not encode named constellations or actual observing times.
Usage: Run make model sky-map or make render sky-map from the repository root.
Outputs: Add the tested assembly, contrasting tabletop and lights to the scene and print the verified dimensions.
Failure: Report an error if a star exceeds the wheel, a group reaches the wrong side of the horizon or parts intersect.
Used by: The shared Blender studio and the local builds for the sky wheel lab.
"""

from math import hypot, isclose

import bpy
from studio import box, dimensions, light, material


def _disc(name: str, position: tuple, radius: float, thickness: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Place one paper disc or ink dot with a flat face."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=thickness, location=position)
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(surface)
    return disc


def assemble() -> None:
    """Measure the radii of the visible star paths and the mask offset."""
    d = dimensions()
    blue = material("Midnight card stock", (0.025, 0.09, 0.22), (13, 13, 25), 0.009)
    white = material("Pale ink", (0.95, 0.89, 0.73), (14, 14, 24), 0.003)
    orange = material("Warm horizon card", (0.76, 0.30, 0.09), (14, 13, 28), 0.009)
    table = material("Slate blue tabletop", (0.20, 0.29, 0.38), (5, 5, 8), 0.012)
    thickness = d["paper_thickness"]
    wheel = _disc("Sky wheel", (0, 0, thickness / 2), d["wheel_radius"], thickness, blue)
    centre = _disc("Pivot mark", (0, 0, thickness + 0.006), 0.21, 0.012, white)
    offset = d["horizon_offset"]
    depth = d["card_depth"]
    width = d["card_width"]
    card_thickness = d["card_thickness"]
    card = box(
        "Horizon card",
        (0, -offset - depth / 2, thickness + 0.025 + card_thickness / 2),
        (width, depth, card_thickness),
        orange,
        0.02,
    )
    edge = card.location.y + card.dimensions.y / 2
    if not isclose(edge, -offset, abs_tol=0.00001) or card.location.z - card.dimensions.z / 2 <= thickness + 0.012:
        raise ValueError("The fixed straight edge must clear the sky wheel at the stated offset")
    radii = []
    for group_index, group in enumerate(d["sky_groups"]):
        dots = [_disc(f"Group {group_index + 1} star", (x, y, thickness + 0.006), 0.19, 0.012, white) for x, y in group]
        outer = max((dot.location - centre.location).xy.length for dot in dots)
        if outer + 0.19 >= wheel.dimensions.x / 2 or (outer + 0.19 > -edge) != (group_index == 2):
            raise ValueError(f"Group {group_index + 1} has an unexpected horizon crossing or leaves the wheel")
        # At the outer star's lowest point, the card covers the full width of its track.
        if outer >= width / 2 or outer >= offset + depth or not isclose(outer, hypot(*group[0]), abs_tol=0.00001):
            raise ValueError(f"Group {group_index + 1} does not match the marked outer guide star")
        radii.append(round(outer, 2))
    print(f"Sky wheel fit: star paths {radii} cm, straight edge {offset:g} cm from the pivot, 0.025 cm paper clearance")
    box("Tabletop", (0, 0, -1), (80, 65, 2), table, 0.2)
    light((-15, -12, 30), (0, 0, 0), 6500, 20)
    light((16, 5, 19), (0, 0, 0), 3500, 18)
