"""Stand a switched-off torch on a table with closed fingers over its glass.

Purpose: Check that the cover hides the glass and show the setup before the light is switched on.
Scope: Blender assembles a torch, one posed hand, a pile of paper slips and crayons. The scene uses
    centimetres throughout. It does not calculate how much light passes through paper or skin.
Usage: Run make model torch-behind-fingers or make render torch-behind-fingers from the repository root.
Outputs: Add the parts, a pale table and lights to the shared studio and print the checked clearances.
Failure: Raise ValueError if the glass stays uncovered, the hand misses the rim or the eyes meet the beam.
Used by: The local studio workflow for the illustrated opening of torch-behind-fingers.
"""

from math import atan2, degrees, hypot, isclose, pi

import bpy
from studio import box, dimensions, light, material


def _oval(name: str, center: tuple, radii: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Create one smooth volume for skin or fabric."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = radii
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return obj


def _rod(name: str, center: tuple, radii: tuple, depth: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Raise a round section from the lower to the upper radius."""
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=radii[0], radius2=radii[1], depth=depth, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth_by_angle()
    return obj


def _torch(d: dict) -> bpy.types.Object:
    """Stand the torch on its flat end with a rim level with the glass."""
    top, head = d["torch_length"], d["head_diameter"] / 2
    teal = material("Teal plastic", (0.02, 0.42, 0.4), (12, 12, 12), 0.004, 0.35)
    yellow = material("Yellow plastic", (0.95, 0.5, 0.05), (12, 12, 12), 0.004, 0.35)
    _rod("Torch body", (0, 0, 3.8), (1.25, 1.25), 7.6, yellow)
    _rod("Torch neck", (0, 0, 8.4), (1.25, head), 1.6, teal)
    _rod("Torch head", (0, 0, (9.2 + top) / 2), (head, head), top - 9.2, teal)
    box(
        "Switch", (0, -1.25, 5.2), (0.7, 0.4, 1.5), material("Dark plastic", (0.03, 0.05, 0.07), (9, 9, 9), 0.004), 0.18
    )
    glass = material("Pale lens", (0.95, 0.92, 0.75), (1, 1, 1), 0)
    return _rod("Glass", (0, 0, top - 0.05), (d["glass_diameter"] / 2,) * 2, 0.1, glass)


def _hand(d: dict) -> bpy.types.Object:
    """Lay the closed fingers across the glass and raise the wrist to the right."""
    skin = material("Warm skin", (0.73, 0.38, 0.22), (11, 11, 11), 0.004, 0.6)
    width, count, length = d["finger_width"], d["fingers"], d["finger_length"]
    half, top = width / 2, d["torch_length"]
    parts = []
    for i in range(count):
        y = (i - (count - 1) / 2) * width
        tip = -2.4 + (0.5, 0, 0.15, 0.9)[i % 4]
        for k in range(28):
            x = tip + half + k * length / 27
            lift = 0.03 * max(0, x - 1.6) ** 2
            size = half * (1.04 if k else 0.98)
            parts.append(_oval("Finger", (x, y, top + size + lift), (size, size, size), skin))
    parts.append(_oval("Knuckles", (4.6, 0, top + 1.15), (2.3, 2.45, 0.9), skin))
    parts.append(_oval("Palm", (6.8, 0, top + 1.5), (3, 2.5, 1.15), skin))
    for k in range(25):
        parts.append(_oval("Thumb", (6.3 - 0.12 * k, -2.1 - 0.033 * k, top + 1 - 0.067 * k), (0.68, 0.66, 0.66), skin))
    for k in range(19):
        parts.append(_oval("Wrist", (8.6 + 0.3 * k, 0, top + 1.8 + 0.1 * k), (1.3, 1.85, 1.2), skin))
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    hand = parts[0]
    bpy.context.view_layer.objects.active = hand
    bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
    hand.name = "Covering hand"
    join = hand.modifiers.new("Join skin volumes", "REMESH")
    join.mode = "VOXEL"
    join.voxel_size = 0.07
    join.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=join.name)
    soften = hand.modifiers.new("Soften joints", "SMOOTH")
    soften.iterations = 14
    bpy.ops.object.modifier_apply(modifier=soften.name)
    fabric = material("Blue cotton knit", (0.049, 0.19, 0.36), (10, 25, 20), 0.03)
    sleeve = _rod("Sleeve", (20, 0, top + 5.6), (2.3, 2.6), 14, fabric)
    sleeve.rotation_euler.y = pi / 2 - 0.32
    return hand


def _table_top(d: dict) -> None:
    """Set out the spare slips and the crayons on a pale table."""
    paper = material("White paper", (0.95, 0.95, 0.93), (16, 16, 16), 0.002)
    for i in range(d["slips"]):
        slip = box("Paper slip", (-10, 1, 0.02 + 0.04 * i), (d["slip"], d["slip"], 0.03), paper, 0)
        slip.rotation_euler.z = 0.03 * (i % 4)
    colours = [(0.9, 0.62, 0.03), (0.05, 0.42, 0.16), (0.04, 0.16, 0.62), (0.72, 0.05, 0.04), (0.3, 0.07, 0.42)]
    for i, colour in enumerate(colours):
        wax = material(f"Wax crayon {i}", colour, (14, 14, 14), 0.004, 0.45)
        x = 6.5 + 1.7 * i
        for name, y, radii, depth in [("Crayon", -3, (0.45, 0.45), 7), ("Crayon tip", 1, (0.45, 0.14), 1)]:
            _rod(name, (x, y, 0.45), radii, depth, wax).rotation_euler.x = -pi / 2
    birch = material("Birch", (0.78, 0.62, 0.42), (0.2, 8, 12), 0.008)
    box("Table", (0, 0, -1), (700, 700, 2), birch, 0.15)


def assemble() -> None:
    """Check the cover, its contact with the rim and the sight line before the light goes on."""
    d = dimensions()
    glass = _torch(d)
    hand = _hand(d)
    _table_top(d)
    bpy.context.view_layer.update()
    radius, top = glass.dimensions.x / 2, d["torch_length"]
    if 2 * radius > d["glass_limit"] + 1e-5 or 3 * d["finger_width"] < 2 * radius:
        raise ValueError("Three closed fingers of a young child must cover the glass")
    if d["slip"] < 2 * d["head_diameter"]:
        raise ValueError("The slip must leave an edge to hold beside the torch")
    points = [hand.matrix_world @ v.co for v in hand.data.vertices]
    over = [p for p in points if hypot(p.x, p.y) < d["head_diameter"] / 2]
    contact = min(p.z for p in over)
    if not isclose(contact, top, abs_tol=0.12):
        raise ValueError(f"Fingers rest at {contact:.2f} cm instead of the rim at {top:g} cm")
    reach = [min(p.x for p in points), max(p.x for p in points), min(p.y for p in over), max(p.y for p in over)]
    if reach[0] > -radius or reach[1] < radius or reach[2] > -radius or reach[3] < radius:
        raise ValueError("The hand leaves part of the glass open")
    x, y, z = d["eye"]
    angle = degrees(atan2(hypot(x, y), z - top))
    if angle < d["beam_half_angle"] + 10:
        raise ValueError("The child looks into the beam")
    light((-20, -26, 34), (0, 0, 5), 9000, 18)
    light((22, 14, 28), (0, 0, 5), 4500, 18)
    print(f"Glass {2 * radius:.1f} cm covered, fingers at {contact:.2f} cm, eyes {angle:.0f}° from the beam axis")
