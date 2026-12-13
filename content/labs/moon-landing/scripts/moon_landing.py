"""Check which map sites clear all four feet of a transparent lander template.

Purpose: Reproduce the position and size of the template and crater marks from the tabletop activity.
Scope: The crater shapes are mapped hazards. Contact includes overlap or a rim touch in plan view.
Usage: Run make model moon-landing from the repository root.
Outputs: Save a scene showing the clear template at site C and report the footprint contact count at each site.
Failure: Raise if any crater or template leaves the paper, any foot leaves the template, or the example sites disagree with the expected contact counts.
Used by: The shared Blender studio and the illustrated opening for the Moon landing lab.
"""

from itertools import product
from math import hypot

import bpy
from studio import box, dimensions, light, material


def _disc(name: str, x: float, y: float, z: float, diameter: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Draw a circular footprint or mapped hazard with a thin, flat mesh."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=diameter / 2, depth=0.005, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _cross(label: str, x: float, z: float, ink: bpy.types.Material) -> None:
    """Mark the alignment centre with two strokes."""
    box(label, (x, 0, z), (0.8, 0.06, 0.005), ink, 0)
    box(label, (x, 0, z), (0.06, 0.8, 0.005), ink, 0)


def assemble() -> None:
    """Build the paper map, check every placement, then display the template at the clear site."""
    d = dimensions()
    table = material("Midnight blue table", (0.060, 0.108, 0.18), (7, 9, 10), 0.018)
    paper = material("Warm paper", (0.81, 0.78, 0.71), (35, 40, 35), 0.011)
    clear = material("Clear folder plastic", (0.92, 0.97, 1.0), (12, 12, 12), 0, 0.17)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 1.0
    crater = material("Slate pencil", (0.19, 0.22, 0.29), (26, 26, 26), 0.009)
    centre = material("Graphite marking", (0.085, 0.09, 0.105), (20, 20, 20), 0.005)
    marker = material("Teal template marking", (0.015, 0.34, 0.32), (18, 18, 18), 0.004)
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
        _disc("Footprint", x, y, paper_depth + sheet_depth + 0.004, d["foot_diameter"], marker)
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
        bpy.ops.object.text_add(location=(x - 0.35, -4.25, paper_depth + 0.006))
        label = bpy.context.object
        label.name = f"Label {site}"
        label.data.body = site
        label.data.size = 0.9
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

    safe_site = d["site_centres"][-1]
    sheet.location.x = safe_site
    _cross("Template centre", safe_site, paper_depth + sheet_depth + 0.008, marker)
    for foot in feet:
        foot.location.x += safe_site
    print(f"Template {sheet_width:g} × {sheet_length:g} cm; adjacent foot centres {2 * half_spacing:g} cm apart")
    light((-12, -9, 17), (0, 0, 0), 2700, 14)
    light((10, 9, 18), (0, 0, 0), 1950, 15)
