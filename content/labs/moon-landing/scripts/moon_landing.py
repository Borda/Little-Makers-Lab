"""Check which map sites clear all four feet of a transparent lander template.

Purpose: Reproduce the position and size of the template and crater marks from the tabletop activity.
Scope: The crater shapes are mapped hazards. Contact includes overlap or a rim touch in plan view.
Usage: Run make model moon-landing from the repository root.
Outputs: Save a scene with the clear template waiting at the lower edge of the map and report the footprint contact count at each site, straight and turned by 45 degrees.
Failure: Raise if any crater or template leaves the paper, any foot leaves the template, or the example sites disagree with the expected contact counts.
Used by: The shared Blender studio and the illustrated opening for the Moon landing lab.
"""

from itertools import product
from math import hypot, sqrt

import bpy
from studio import box, dimensions, light, material


def _disc(name: str, x: float, y: float, z: float, diameter: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Draw a shaded crater with a thin, flat mesh."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=diameter / 2, depth=0.005, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _ring(name: str, x: float, y: float, z: float, diameter: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Draw the marker outline around a coin.

    The outer rim has the given diameter.
    """
    line = 0.09
    bpy.ops.mesh.primitive_torus_add(
        major_segments=72, minor_segments=8, major_radius=diameter / 2 - line, minor_radius=line, location=(x, y, z)
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale.z = 0.05
    obj.data.materials.append(finish)
    return obj


def _cross(label: str, x: float, z: float, ink: bpy.types.Material) -> None:
    """Mark the alignment centre with two strokes."""
    box(label, (x, 0, z), (1.1, 0.13, 0.005), ink, 0)
    box(label, (x, 0, z), (0.13, 1.1, 0.005), ink, 0)


def _contacts(feet: list[tuple[float, float]], craters: list[list[float]], reach: float, site: float) -> int:
    """Count the feet that overlap or touch a crater, each foot at most once."""
    return sum(any(hypot(site + x - cx, y - cy) <= reach for cx, cy in craters) for x, y in feet)


def assemble() -> None:
    """Build the paper map, check every placement, then leave the template at its start, clear of all sites."""
    d = dimensions()
    table = material("Blue table", (0.10, 0.24, 0.38), (7, 9, 10), 0.018)
    paper = material("Warm paper", (0.81, 0.78, 0.71), (35, 40, 35), 0.011)
    # The film waits on blank paper, so a pale tint shows it better than real transparency.
    clear = material("Clear folder film", (0.42, 0.72, 0.76), (12, 12, 12), 0, 0.17)
    crater = material("Shaded pencil", (0.20, 0.155, 0.125), (26, 26, 26), 0.009)
    centre = material("Graphite marking", (0.085, 0.09, 0.105), (20, 20, 20), 0.005)
    marker = material("Teal template marking", (0.004, 0.10, 0.10), (18, 18, 18), 0.004)
    box("Table", (0, 0, -0.5), (90, 90, 1), table, 0.12)
    width, length, paper_depth = d["map"]
    sheet_width, sheet_length, sheet_depth = d["sheet"]
    box("Paper map", (0, 0, paper_depth / 2), (width, length, paper_depth), paper, 0.007)
    sheet = box("Transparent template", (0, 0, paper_depth + sheet_depth / 2), tuple(d["sheet"]), clear, 0.018)
    crater_marks = [
        _disc("Crater hazard", x, y, paper_depth + 0.004, d["crater_diameter"], crater) for x, y in d["craters"]
    ]
    half_spacing = d["foot_spacing"] / 2
    feet = [
        _ring("Footprint", x, y, paper_depth + sheet_depth + 0.004, d["foot_diameter"], marker)
        for x, y in product((-half_spacing, half_spacing), repeat=2)
    ]
    foot_radius = feet[0].dimensions.x / 2
    crater_radius = crater_marks[0].dimensions.x / 2
    if half_spacing + foot_radius >= min(sheet_width, sheet_length) / 2:
        raise ValueError("Draw all four feet inside the transparent sheet")
    if any(
        abs(c.location.x) + crater_radius > width / 2 or abs(c.location.y) + crater_radius > length / 2
        for c in crater_marks
    ):
        raise ValueError("Keep the full crater marks on the paper")

    contacts = []
    for site, x in zip("ABC", d["site_centres"], strict=True):
        if abs(x) + sheet.dimensions.x / 2 > width / 2 or sheet.dimensions.y > length:
            raise ValueError(f"The template must fit within the map at site {site}")
        _cross(f"Site {site}", x, paper_depth + 0.005, centre)
        bpy.ops.object.text_add(location=(x - 0.5, 4.3, paper_depth + 0.006))
        label = bpy.context.object
        label.name = f"Label {site}"
        label.data.body = site
        label.data.size = 1.8
        label.data.materials.append(centre)
        # Each foot is counted at most once, even if it contacts two crater rims.
        offsets = [
            min(hypot(x + foot.location.x - c.location.x, foot.location.y - c.location.y) for c in crater_marks)
            - foot_radius
            - crater_radius
            for foot in feet
        ]
        count = sum(clearance <= 0 for clearance in offsets)
        contacts.append(count)
        print(f"Site {site}: {count} of 4 feet meet craters, nearest rim clearance {min(offsets):.2f} cm")
    if contacts != d["expected_contacts"] or contacts[-1] != 0:
        raise ValueError(f"Unexpected contacts for the illustrated map: {contacts}")

    reach = foot_radius + crater_radius
    diagonal = half_spacing * sqrt(2)
    turned_feet = [(diagonal, 0.0), (-diagonal, 0.0), (0.0, diagonal), (0.0, -diagonal)]
    turned = [_contacts(turned_feet, d["craters"], reach, x) for x in d["site_centres"]]
    print(f"Turned by 45 degrees, feet in craters at A, B, C: {turned}")
    if turned != d["turned_contacts"]:
        raise ValueError(f"Unexpected contacts for the turned template: {turned}")

    start_x, start_y = d["start"]
    if start_y - sheet_length / 2 < -length / 2 or any(
        abs(start_x - cx) < sheet_width / 2 + crater_radius and abs(start_y - cy) < sheet_length / 2 + crater_radius
        for cx, cy in d["craters"]
    ):
        raise ValueError("Start the template on the paper and clear of every crater")
    top = paper_depth + sheet_depth
    sheet.location.x, sheet.location.y = start_x, start_y
    for foot in feet:
        foot.location.x += start_x
        foot.location.y += start_y
    for offset in (-half_spacing, half_spacing):
        box("Marker line", (start_x + offset, start_y, top + 0.002), (0.07, sheet_length, 0.003), marker, 0)
        box("Marker line", (start_x, start_y + offset, top + 0.002), (sheet_width, 0.07, 0.003), marker, 0)
    box("Template centre", (start_x, start_y, top + 0.008), (0.9, 0.13, 0.005), marker, 0)
    box("Template centre", (start_x, start_y, top + 0.008), (0.13, 0.9, 0.005), marker, 0)
    print(f"Template {sheet_width:g} × {sheet_length:g} cm; adjacent foot centres {2 * half_spacing:g} cm apart")
    light((-27, -14, 17), (0, 0, 0), 8200, 9)
    light((26, -18, 20), (0, 0, 0), 6200, 10)
