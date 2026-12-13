"""Build the miniature tarp and its catch tray and check each pitch.

Purpose: Give the illustrator a realistic tabletop view of a taut rain shelter.
Scope: Read centimetres from the lab geometry file. A rigid thin card represents the support under the wipe-clean cloth. The assembly checks pitch and tray clearance with the lower edge held at a constant height.
Usage: Run make model tarp-slope or make render tarp-slope from the repository root.
Outputs: Add the pitched tarp and a shallow catch tray to the Blender scene. Report clearances for all three settings.
Failure: Wrong edge heights or inadequate tray clearance stop publication of the scene.
Used by: The local model and realistic artwork preparation for the tarp slope lab.
"""

from math import asin, cos, isclose, sin

import bpy
from garden import picnic_table
from mathutils import Vector
from studio import box, dimensions, material


def _roof(d: dict, rise: float, cloth, edge, card):
    """Wrap the wipe-clean fabric around the card and hold it at the trial pitch."""
    length, width = d["length"], d["width"]
    half_width = width / 2
    low = d["low_edge"]
    pitch = asin(rise / length)
    matrix_base = Vector((-length * cos(pitch) / 2, 0, low))
    # The card supports the flat face. Only the cloth surface contributes to the measured rise.
    normal = Vector((-sin(pitch), 0, cos(pitch)))
    axis = Vector((cos(pitch), 0, sin(pitch)))
    thickness = d["card_thickness"]
    panel = box(
        "Card backing",
        matrix_base + axis * (length / 2) - normal * (thickness / 2 + d["cover_thickness"]),
        (length, width, thickness),
        card,
        0.055,
    )
    panel.rotation_euler.y = -pitch
    rim = ((0, -half_width), (length, -half_width), (length, half_width), (0, half_width))
    vertices = [matrix_base + axis * offset + Vector((0, y, 0)) for offset, y in rim]
    vertices += [vertex - normal * (thickness + d["cover_thickness"]) for vertex in vertices]
    mesh = bpy.data.meshes.new("Cloth skin")
    mesh.from_pydata(vertices, [], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    mesh.update()
    tarp = bpy.data.objects.new("Taut coated fabric", mesh)
    bpy.context.collection.objects.link(tarp)
    mesh.materials.append(cloth)
    mesh.materials.append(edge)
    for polygon in mesh.polygons[1:]:
        polygon.material_index = 1
    return tarp, panel


def _check_pitch(d: dict, tarp, panel, rise: float, tray) -> None:
    """Check rise, roof dimensions and projection inside the tray walls."""
    bpy.context.view_layer.update()
    points = [tarp.matrix_world @ taper.co for taper in tarp.data.vertices]
    low, high, far, back = points[:4]
    normal = (high - low).cross(far - high).normalized()
    cloth_center = (low + high + far + back) / 4
    card_top = panel.matrix_world @ Vector((0, 0, d["card_thickness"] / 2))
    thickness = (cloth_center - card_top).dot(normal)
    if not isclose(thickness, d["cover_thickness"], abs_tol=0.00001):
        raise ValueError(f"Tarp fabric and card top overlap: {thickness:g} cm gap")
    floor = tray.location.z + tray.dimensions.z / 2
    if not (
        isclose(low.z - floor, d["low_edge"], abs_tol=0.00001)
        and isclose(high.z - low.z, rise, abs_tol=0.00001)
        and isclose((high - low).length, d["length"], abs_tol=0.00001)
        and isclose((far - high).length, d["width"], abs_tol=0.00001)
        and isclose(panel.dimensions.x, d["length"], abs_tol=0.00001)
    ):
        raise ValueError(f"Tarp geometry does not match the {rise:g} cm pitch")
    clearance = min(
        min(d["tray_length"] / 2 - 0.25 - abs(point.x), d["tray_width"] / 2 - 0.25 - abs(point.y)) for point in points
    )
    if clearance <= 0 or min(point.z for point in points) <= floor:
        raise ValueError("The tray must catch drips without touching the model")
    print(f"Tarp pitch verified: {low.z - floor:g}/{high.z - floor:g} cm edges, {clearance:.2f} cm inside the rim")


def assemble() -> None:
    """Check all three rises and show the steepest supported cloth surface."""
    d = dimensions()
    cloth = material("Turquoise coated weave", (0.012, 0.32, 0.35), (17, 17, 18), 0.016, 0.39)
    edge = material("Dark bound hem", (0.014, 0.10, 0.12), (16, 16, 22), 0.017)
    card = material("Card core", (0.48, 0.26, 0.11), (13, 19, 20), 0.021)
    enamel = material("Ivory tray", (0.87, 0.78, 0.61), (6, 6, 12), 0.008, 0.32)
    tray_len, tray_width = d["tray_length"], d["tray_width"]
    tray = box("Tray floor", (0, 0, -0.15), (tray_len, tray_width, 0.3), enamel, 0.14)
    for side in (-1, 1):
        box("Tray long rim", (0, side * (tray_width / 2 - 0.12), 0.33), (tray_len, 0.24, 0.92), enamel, 0.11)
        box("Tray end rim", (side * (tray_len / 2 - 0.12), 0, 0.33), (0.24, tray_width, 0.92), enamel, 0.11)
    for rise in d["rises"]:
        tarp, panel = _roof(d, rise, cloth, edge, card)
        _check_pitch(d, tarp, panel, rise, tray)
        if rise != d["rises"][-1]:
            bpy.data.objects.remove(tarp, do_unlink=True)
            bpy.data.objects.remove(panel, do_unlink=True)
    # The centre dot identifies the common pour point in the activity and vector artwork.
    pitch = asin(d["rises"][-1] / d["length"])
    z = d["low_edge"] + d["rises"][-1] / 2 + 0.014
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.22, depth=0.035, location=(0, 0, z))
    bpy.context.object.name = "Pour mark"
    bpy.context.object.rotation_euler.y = -pitch
    bpy.context.object.data.materials.append(enamel)
    picnic_table(-0.3, 13)
