"""Build the two reinforced carriers for the box handle comparison.

Purpose: Let maintainers inspect the same dowel passing through matched openings in two cardboard walls.
Scope: Read dimensions in centimetres through the shared studio and show both strip widths, tray and sealed load.
Usage: Run make model box-handle to measure the assemblies or build the illustrated lab to render them.
Outputs: Provide a tabletop studio scene and report opening size, dowel clearance, patch widths and tray clearance.
Failure: Raise an error if the patches, test load or rod do not fit within the intended assembly.
Used by: Standalone proofing and opening artwork. The geometric clearance check cannot establish deformation, attachment strength or visibility of a physical change.
"""

from math import pi

import bpy
from geometry import check_length, mesh_extent, smooth_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Set up matching carriers and check their patch and dowel fit."""
    d = dimensions()
    length, width, height = d["box"]
    wall = d["board"]
    opening = d["hole_diameter"]
    rod_diameter = d["rod_diameter"]
    rod_length = d["rod_length"]
    lift = d["test_lift"]
    hole = lift + d["hole_height"]
    patch_length = d["patch_length"]

    cardboard = material("Kraft board", (0.57, 0.31, 0.14), (26, 22, 32), 0.018)
    patch = material("Kraft patch", (0.73, 0.49, 0.25), (22, 18, 30), 0.015)
    wood = material("Wooden dowel", (0.89, 0.65, 0.33), (9, 19, 110), 0.007)
    bag = material("Paper rice bag", (0.93, 0.85, 0.68), (14, 14, 14), 0.004)
    tray = material("Tray", (0.14, 0.34, 0.42), (16, 16, 20), 0.004)
    table = material("Table", (0.09, 0.19, 0.23), (7, 7, 7), 0.005)

    for y, patch_width in zip((-8, 8), d["patch_widths"], strict=True):
        if not (opening < patch_width < height and wall < d["hole_height"] - patch_width / 2):
            raise ValueError("The opening and reinforcement must fit above the bottom board")
        if d["hole_height"] + patch_width / 2 >= height or patch_length >= width - 2 * wall:
            raise ValueError("The reinforcement must fit between the box edges")
        base = box("Box bottom", (0, y, lift + wall / 2), (length, width, wall), cardboard, 0)
        box("Sealed rice bag", (0, y, lift + wall + 0.75), (8, 6, 1.5), bag, 0.25)
        for side in (-1, 1):
            box(
                "Long wall", (0, y + side * (width - wall) / 2, lift + height / 2), (length, wall, height), cardboard, 0
            )
            end_x = side * (length - wall) / 2
            patch_x = end_x - side * wall
            end = box("Short wall", (end_x, y, lift + height / 2), (wall, width - 2 * wall, height), cardboard, 0)
            strip = box("Reinforcement", (patch_x, y, hole), (wall, patch_length, patch_width), patch, 0)
            cutter = smooth_cylinder(
                "Round opening", ((end_x + patch_x) / 2, y, hole), opening / 2, 4 * wall, patch, sides=64
            )
            cutter.rotation_euler.y = pi / 2
            bpy.context.view_layer.update()
            check_length("Opening diameter", mesh_extent(cutter, 2)[1] - mesh_extent(cutter, 2)[0], opening)
            check_length("Vertical strip size", mesh_extent(strip, 2)[1] - mesh_extent(strip, 2)[0], patch_width)
            for panel in (end, strip):
                cut = panel.modifiers.new("Cut opening", "BOOLEAN")
                cut.operation = "DIFFERENCE"
                cut.object = cutter
                bpy.context.view_layer.objects.active = panel
                bpy.ops.object.modifier_apply(modifier=cut.name)
            bpy.data.objects.remove(cutter, do_unlink=True)

        # The rod meets the top of each cut; the exposed ends allow a two-hand lift.
        rod_z = hole + (opening - rod_diameter) / 2
        rod = smooth_cylinder("Dowel", (0, y, rod_z), rod_diameter / 2, rod_length, wood, sides=64)
        rod.rotation_euler.y = pi / 2
        bpy.context.view_layer.update()
        check_length("Dowel contact height", mesh_extent(rod, 2)[1], hole + opening / 2)
        check_length("Lift above tray", mesh_extent(base, 2)[0], lift)
        if mesh_extent(rod, 0)[1] <= length / 2 + 3 or mesh_extent(rod, 2)[0] <= hole - opening / 2:
            raise ValueError("Both rod ends need finger room and the rod must clear the bottom of the hole")
        print(
            f"Patch {patch_width:g} cm, opening {opening:g} cm, lift {lift:g} cm, rod overhang {(rod_length - length) / 2:g} cm"
        )

    box("Tray", (0, 0, -0.5), (34, 33, 1), tray, 0.4)
    box("Table", (0, 0, -1.5), (150, 100, 1), table, 0)
    light((-20, -18, 35), (0, 0, 0), 11500, 20)
    light((25, 16, 29), (0, 0, 0), 6200, 18)
