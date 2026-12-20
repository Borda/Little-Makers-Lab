"""Build the open cardboard stand and verify clearance for the paper pendulum.

Purpose: Model a side-to-side swing that the adult can see from above and the
    seated observer can see from the front.
Scope: Dimensions are in centimetres. The model checks one stationary bob
    and the extrema of a planar arc. It does not model vision or a release.
Usage: Run make model dark-lens-pendulum or make render dark-lens-pendulum.
Outputs: Add the box, ruler, paper bob, marks, tabletop and lighting to the studio.
Failure: Raise an error if the bob can contact the base or sides, or the ruler lacks support.
Used by: The Little Makers Lab Blender model check and illustrated opening. A family
    pilot must check actual motion, visibility and stability before integration.
"""

from math import sqrt

import bpy
from geometry import mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the bob clears the stand from one release extreme to the other."""
    d = dimensions()
    width, depth, height = d["box"]
    wall = d["wall"]
    radius = d["bob_diameter"] / 2
    length = d["string"] + radius
    release = d["release"]
    card = material("Corrugated kraft", (0.63, 0.40, 0.22), (3, 14, 14), 0.011)
    wood = material("Wooden ruler", (0.82, 0.63, 0.32), (1, 16, 8), 0.007)
    white = material("Paper bob", (0.92, 0.89, 0.82), (22, 22, 22), 0.010)
    ink = material("Guide mark and thread", (0.06, 0.12, 0.17), (11, 11, 11), 0.001)
    tape = material("Masking tape", (0.95, 0.72, 0.28), (15, 15, 15), 0.002)
    table = material("Teal tabletop", (0.08, 0.31, 0.35), (3, 12, 8), 0.009)

    floor = box("Box floor", (0, 0, wall / 2), (width, depth, wall), card, 0.03)
    for x in (-(width - wall) / 2, (width - wall) / 2):
        box("Side wall", (x, 0, height / 2), (wall, depth, height), card, 0.03)
    box("Back wall", (0, (depth - wall) / 2, height / 2), (width, wall, height), card, 0.03)
    ruler = box("Wooden ruler", (0, 0, height + d["ruler"][2] / 2), d["ruler"], wood, 0.02)

    for x in (-width / 2, width / 2):
        box("Tape across the ruler", (x, 0, height + d["ruler"][2] + 0.015), (2.5, 3.2, 0.03), tape, 0)
        box("Tape folded onto the outer wall", (x, 0, height - 0.75), (0.06, 3, 1.5), tape, 0)

    centre = height - length
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=radius, location=(0, 0, centre))
    bob = bpy.context.object
    bob.name = "Crumpled paper bob"
    bob.data.materials.append(white)
    box("Hanging thread", (0, 0, height - d["string"] / 2), (0.12, 0.12, d["string"]), white, 0)
    for x in (-release, 0):
        plan_stroke("Position tick", (x, -0.5), (x, 0.5), wall, ink, 0.15)
    for x in range(-14, 15):
        plan_stroke("Ruler tick", (x, -1.35), (x, -1.0), height + d["ruler"][2], ink, 0.035)

    minimum_clearance = mesh_extent(bob, 2)[0] - mesh_extent(floor, 2)[1]
    side_clearance = width / 2 - wall - release - radius
    overhang = mesh_extent(ruler, 0)[1] - width / 2
    if not 0 < release < length or min(minimum_clearance, side_clearance, overhang, depth / 2 - wall - radius) <= 0:
        raise ValueError("Check bob clearance throughout the arc and ruler overhang")
    release_height = height - sqrt(length**2 - release**2)
    print(
        f"Pendulum: release centre {release_height:.2f} cm high, floor clearance {minimum_clearance:.2f} cm, side clearance {side_clearance:g} cm, ruler overhang {overhang:g} cm"
    )
    box("Tabletop", (0, 0, -0.5), (240, 190, 1), table, 0.2)
    light((-23, -29, 47), (0, 0, 14), 3100, 35)
    light((25, 14, 40), (0, 0, 14), 950, 24)
