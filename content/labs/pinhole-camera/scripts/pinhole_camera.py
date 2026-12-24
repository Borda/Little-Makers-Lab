"""Check both folded cards and the path from the torch through the aperture.

Purpose: Check the real opening and the position of the torch glass on its stack of books for every height on the card.
Scope: Work in centimetres from out/geometry.json. A central line through the measured opening locates
    the ideal image centre on the white card. The studio lighting illustrates the central trial.
    It cannot establish the brightness, shape or visibility of a real spot.
Usage: Run make model pinhole-camera or make render pinhole-camera at the project root.
Outputs: Add the sheets, books, ruler, torch and table to the shared scene and print measured geometry.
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
    """Lay out a torch with a wide head, a slim handle and its glass at the pivot."""
    teal = material("Teal moulded plastic", (0.03, 0.42, 0.40), (16, 16, 16), 0.008, 0.3)
    glass = material("Pale torch lens", (1, 0.94, 0.72), (1, 1, 1), 0, finish="plain")
    red = material("Red plastic switch", (0.75, 0.05, 0.03), (16, 16, 16), 0.004)
    wide, slim, length, head = d["torch_radius"], d["handle_radius"], d["torch_length"], d["head_length"]
    bpy.ops.object.empty_add()
    torch = bpy.context.object
    torch.name = "Torch"

    def turned(name, start, depth, back, front, finish):
        """Add a round part measured back from the glass, with its own radius at each end."""
        bpy.ops.mesh.primitive_cone_add(
            vertices=96,
            depth=depth,
            radius1=back,
            radius2=front,
            location=(-start - depth / 2, 0, 0),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.parent = torch
        part.data.materials.append(finish)
        for face in part.data.polygons:
            face.use_smooth = len(face.vertices) == 4
        bevel = part.modifiers.new("Soft rim", "BEVEL")
        bevel.width = min(0.08, depth / 4)
        bevel.segments = 3
        return part

    lens = turned("Lens", 0, 0.08, wide * 0.84, wide * 0.84, glass)
    turned("Bezel", 0.08, 1.1, wide, wide, teal)
    turned("Head", 1.18, head - 1.18, slim, wide * 0.97, teal)
    handle = turned("Handle", head, length - head - 0.5, slim, slim, yellow)
    turned("Tail", length - 0.5, 0.5, slim, slim, ink)
    switch = box("Switch", (-head - 1.7, -slim, 0.2), (1.5, 0.4, 0.7), red, 0.18)
    switch.parent = torch
    bpy.ops.object.light_add(type="SPOT", location=(0.01, 0, 0), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object
    lamp.parent = torch
    lamp.data.energy = 12500
    lamp.data.color = (1, 0.76, 0.39)
    lamp.data.shadow_soft_size = 0.06
    lamp.data.spot_size = radians(48)
    lamp.data.spot_blend = 0.8
    return torch, lens, lamp, handle


def _books(d, count):
    """Stack closed books behind the torch head and return the height of the top cover."""
    pages = material("Cream book pages", (0.88, 0.80, 0.62), (30, 30, 2), 0.006, finish="paper")
    colours = [(0.05, 0.27, 0.52), (0.72, 0.13, 0.08), (0.05, 0.36, 0.17), (0.31, 0.17, 0.55)]
    long, deep = d["book_size"]
    middle = -d["gap"] - d["head_length"] - long / 2
    top = 0
    for i, thick in enumerate(d["books"][:count]):
        cover = material(f"Book cover {i + 1}", colours[i % 4], (18, 18, 18), 0.006, finish="paper")
        for z in (top + 0.1, top + thick - 0.1):
            box("Book cover", (middle, 0, z), (long, deep, 0.2), cover, 0.03)
        # The spine faces away from the camera, so the pages stay visible.
        box("Book spine", (middle, deep / 2 - 0.1, top + thick / 2), (long, 0.2, thick), cover, 0.03)
        box("Book pages", (middle, -0.05, top + thick / 2), (long - 0.5, deep - 0.5, thick - 0.4), pages, 0.01)
        top += thick
    return top


def assemble() -> None:
    """Check that the ray from each lens centre clears the dark card and lands on the white one."""
    d = dimensions()
    ink = material("Charcoal", (0.014, 0.018, 0.032), (18, 18, 18), 0.005)
    white = material("White card", (0.92, 0.92, 0.88), (18, 18, 18), 0.005)
    yellow = material("Saffron", (1, 0.48, 0.008), (14, 14, 14), 0.01)
    desk = material("Pale green tabletop", (0.30, 0.50, 0.46), (0.4, 10, 10), 0.008)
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
    long = d["ruler_length"]
    # The ruler lies on the table beside the gap, with its zero at the mask.
    ruler = box("Ruler", (-long / 2, -12.6, 0.1), (long, 2.6, 0.2), yellow, 0.04)
    for half in range(1, long * 2):
        length = 1.3 if half % 10 == 0 else (0.9 if half % 2 == 0 else 0.5)
        box("Tick", (-half / 2, -13.85 + length / 2, 0.21), (0.06, length, 0.02), ink, 0)
    torch, lens, lamp, handle = _torch(d, ink, yellow)
    if d["heights"] != [5, 10, 15] or not 5 < d["extra_height"] < 15:
        raise ValueError("Match the three table entries and the free choice between them")
    low, middle, high = d["heights"]
    for count, height in ((2, low), (4, middle), (6, high)):
        if not isclose(sum(d["books"][:count]) + d["handle_radius"], height, abs_tol=1e-5):
            raise ValueError("The books must lift the middle of the glass to the chosen height")
    for height in (low, high, d["extra_height"], middle):
        torch.location = (-d["gap"], 0, height)
        bpy.context.view_layer.update()
        centre = lens.matrix_world @ Vector((0, 0, max(v.co.z for v in lens.data.vertices)))
        if not (isclose(front - centre.x, 15, abs_tol=1e-5) and isclose(centre.z, height, abs_tol=1e-5)):
            raise ValueError("Measure the lens centre 15 cm in front of the mask at the chosen height")
        bottom = min(
            (obj.matrix_world @ v.co).z for obj in torch.children if obj.type == "MESH" for v in obj.data.vertices
        )
        if bottom <= 0:
            raise ValueError("The torch head hits the table")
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
    if ruler.dimensions.x < d["gap"]:
        raise ValueError("The ruler must span the gap")
    top = _books(d, 4)
    rest = min((handle.matrix_world @ v.co).z for v in handle.data.vertices)
    if not isclose(top, rest, abs_tol=0.01):
        raise ValueError("The handle must lie on the top book")
    print(f"Four books: {top:.2f} cm, handle rests at {rest:.2f} cm")
    light((-30, -24, 38), (0, 0, 10), 4600, 23)
    light((25, 16, 34), (0, 0, 9), 3500, 20)
