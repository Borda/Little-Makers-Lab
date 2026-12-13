"""Check both folded cards and the path from the torch through the aperture.

Purpose: Check the real opening and the position of the handheld lens for every height on the card.
Scope: Work in centimetres from out/geometry.json. A central line through the measured opening locates
    the ideal image centre on the white card. The studio lighting illustrates the central trial.
    It cannot establish the brightness, shape or visibility of a real spot.
Usage: Run make model pinhole-camera or make render pinhole-camera at the project root.
Outputs: Add the sheets, ruler, torch and table to the shared scene and print measured geometry.
Failure: Raise ValueError before export on invalid dimensions, a blocked aperture or a missed screen.
Used by: tools/studio.py in the per-lab working directory prepared by tools/build.py.
"""

from math import isclose, pi, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _card(name, x, d, finish):
    """Fold the side edges away from the torch and leave a circular opening in the mask only."""
    fold, height = d["fold"], d["sheet_height"]
    half = d["sheet_width"] / 2 - fold
    # A thin solid face permits a real through-cut while preserving the nominal face spacing.
    sheet = box(name, (x + 0.01, 0, height / 2), (0.02, 2 * half, height), finish, 0)
    wings = [box("Fold", (x + fold / 2, side * half, height / 2), (fold, 0.02, height), finish, 0) for side in (-1, 1)]
    if x == 0:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48,
            radius=d["hole_diameter"] / 2,
            depth=1,
            rotation=(0, pi / 2, 0),
            location=(x, 0, d["hole_height"]),
        )
        cutter = bpy.context.object
        hole = sheet.modifiers.new("Pinhole", "BOOLEAN")
        hole.object = cutter
        hole.operation = "DIFFERENCE"
        bpy.context.view_layer.objects.active = sheet
        bpy.ops.object.modifier_apply(modifier=hole.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
    front = sheet.location.x - sheet.dimensions.x / 2
    width = sheet.dimensions.y + sum(wing.dimensions.x for wing in wings)
    if not (
        isclose(width, 29.7, abs_tol=1e-5)
        and isclose(sheet.dimensions.z, 21, abs_tol=1e-5)
        and all(isclose(wing.dimensions.x, 4, abs_tol=1e-5) for wing in wings)
    ):
        raise ValueError("Fold both edges of landscape A4 by 4 cm")
    print(f"{name}: {sheet.dimensions.y:.2f} cm between folds, {width:.2f} cm unfolded")
    return sheet, front


def _torch(d, ink, yellow):
    """Place a ribbed handheld torch with its front face at the pivot."""
    blue = material("Ocean blue", (0.02, 0.39, 0.61), (16, 16, 16), 0.012, 0.3)
    glass = material("Diffuser", (1, 0.94, 0.72), (1, 1, 1), 0)
    radius, length = d["torch_radius"], d["torch_length"]
    bpy.ops.object.empty_add()
    torch = bpy.context.object
    torch.name = "Handheld torch"

    def cylinder(name, start, depth, r, finish):
        """Measure each circular part back from the lens face."""
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, depth=depth, radius=r, location=(-start - depth / 2, 0, 0), rotation=(0, pi / 2, 0)
        )
        part = bpy.context.object
        part.name = name
        part.parent = torch
        part.data.materials.append(finish)
        bevel = part.modifiers.new("Soft rim", "BEVEL")
        bevel.width = min(0.08, depth / 4)
        bevel.segments = 3
        return part

    lens = cylinder("Lens", 0, 0.08, radius * 0.86, glass)
    cylinder("Bezel", 0.08, 0.55, radius, ink)
    cylinder("Head", 0.63, 2, radius * 0.98, yellow)
    cylinder("Handle", 2.63, length - 3.23, radius * 0.8, blue)
    cylinder("Tail", length - 0.6, 0.6, radius * 0.87, ink)
    for i in range(7):
        cylinder("Rib", 6 + i * 0.68, 0.23, radius * 0.84, ink)
    switch = box("Switch", (-4.2, -0.75 * radius, 0), (1.3, 0.38, 0.92), yellow, 0.18)
    switch.parent = torch
    bpy.ops.object.light_add(type="SPOT", location=(0.01, 0, 0), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object
    lamp.parent = torch
    lamp.data.energy = 12500
    lamp.data.color = (1, 0.76, 0.39)
    lamp.data.shadow_soft_size = 0.06
    lamp.data.spot_size = radians(48)
    lamp.data.spot_blend = 0.8
    return torch, lens, lamp


def assemble() -> None:
    """Check that the ray from each lens centre clears the dark card and lands on the white one."""
    d = dimensions()
    ink = material("Charcoal", (0.014, 0.018, 0.032), (18, 18, 18), 0.005)
    white = material("White card", (0.92, 0.92, 0.88), (18, 18, 18), 0.005)
    yellow = material("Saffron", (1, 0.48, 0.008), (14, 14, 14), 0.01)
    desk = material("Sea green", (0.064, 0.24, 0.25), (0.4, 10, 10), 0.008)
    box("Table", (0, 0, -1), (180, 160, 2), desk, 0)
    mask, front = _card("Mask", 0, d, ink)
    screen, back = _card("Screen", d["gap"], d, white)
    rim = [mask.matrix_world @ v.co for v in mask.data.vertices if abs(v.co.y) < 1]
    if not rim:
        raise ValueError("Missing pinhole rim")
    hole = Vector((front, 0, 10))
    if not all(isclose((point.yz - hole.yz).length, 0.1, abs_tol=1e-5) for point in rim):
        raise ValueError("Check the 2 mm opening 10 cm above the table")
    if not isclose(back - front, 15, abs_tol=1e-5):
        raise ValueError("Stand the screen 15 cm behind the mask")
    h = d["ruler_height"]
    ruler = box("Ruler", (-d["gap"], 3, h / 2), (2.4, 0.25, h), yellow, 0.04)
    for half in range(1, h * 2):
        length = 1.65 if half % 10 == 0 else (0.9 if half % 2 == 0 else 0.54)
        box("Tick", (-d["gap"] + 1.2 - length / 2, 2.87, half / 2), (length, 0.025, 0.07), ink, 0)
    torch, lens, lamp = _torch(d, ink, yellow)
    if d["heights"] != [5, 10, 15] or d["extra_height"] != 12:
        raise ValueError("Match the three table entries and the extra challenge")
    low, middle, high = d["heights"]
    for height in (low, high, d["extra_height"], middle):
        torch.location = (-d["gap"], 0, height)
        bpy.context.view_layer.update()
        centre = lens.matrix_world @ Vector((0, 0, max(v.co.z for v in lens.data.vertices)))
        if not (
            isclose(front - centre.x, 15, abs_tol=1e-5)
            and isclose(centre.z, height, abs_tol=1e-5)
            and height <= ruler.dimensions.z
        ):
            raise ValueError("Measure the lens centre 15 cm in front of the mask at the chosen height")
        bottom = min(
            (obj.matrix_world @ v.co).z for obj in torch.children if obj.type == "MESH" for v in obj.data.vertices
        )
        if bottom <= 0:
            raise ValueError("The handle hits the table")
        direction = (hole - centre).normalized()
        if direction.angle(Vector((1, 0, 0))) >= lamp.data.spot_size / 2:
            raise ValueError("The opening falls outside the torch beam")
        hit, point, _, _, obj, _ = bpy.context.scene.ray_cast(
            bpy.context.evaluated_depsgraph_get(), centre + direction * 0.01, direction
        )
        if not (hit and obj == screen and isclose(point.z, 20 - height, abs_tol=1e-5)):
            raise ValueError("Central ray must pass through the opening and meet the screen")
        print(
            f"Lens {centre.z:.2f} cm, gap {front - centre.x:.2f} cm, screen hit {point.z:.2f} cm, clearance {bottom:.2f} cm"
        )
    light((-30, -24, 38), (0, 0, 10), 4600, 23)
    light((25, 16, 34), (0, 0, 9), 3500, 20)
