"""Model a funnel and a separate air vent in one bottle neck.

Purpose: Check the scale of the two openings, their fit through a clay seal and the space to cover the vent.
Scope: Build a dry assembly beside a measured portion of water. A removable contact disc represents a fingertip
    for the two covered trials. The geometry cannot establish airtightness, flow rate or ease of handling.
Usage: Run make model vented-funnel or make render vented-funnel in the project root.
Outputs: Add the parts and tabletop to the shared studio and print clearances and measured dimensions in centimetres.
Failure: Raise ValueError before export if the openings interfere, the passage is obstructed or a pour cannot fit.
Used by: The Blender studio for this lab, its chapter and the illustrated book.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _turn(name, x, profile, finish, *, tube=False):
    """Turn a radial profile into a shell with either a continuous bore or flat end caps."""
    sides = 96
    angles = [2 * pi * i / sides for i in range(sides)]
    points = [(x + r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = []
    for k in range(len(profile) if tube else len(profile) - 1):
        base, above = k * sides, ((k + 1) % len(profile)) * sides
        for i in range(sides):
            j = (i + 1) % sides
            faces.append((base + i, base + j, above + j, above + i))
    if not tube:
        faces.extend([tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _check(d, bottle, funnel, straw, seal, portion):
    """Measure the meshes and trace both paths with and without a fingertip."""
    h, x, v = d["bottle_height"], d["stem_x"], d["vent_x"]

    def radii(obj, center, z):
        """Measure the inner and outer rims at a particular height."""
        distances = [(p.co - Vector((center, 0, z))).length for p in obj.data.vertices if abs(p.co.z - z) < 1e-5]
        return min(distances), max(distances)

    neck, rim = radii(bottle, 0, h)
    top = max(p.co.z for p in seal.data.vertices)
    low = min(p.co.z for p in funnel.data.vertices)
    tip = max(p.co.z for p in straw.data.vertices)
    outlet, stem = radii(funnel, x, low)
    bore, vent = radii(straw, v, tip)
    if radii(seal, 0, h)[1] < rim:
        raise ValueError("The clay must cover the rim of the bottle")
    web = v - x - stem - vent
    edge = neck - max(abs(x) + stem, abs(v) + vent)
    if min(web, edge) <= 0 or low >= h or min(p.co.z for p in straw.data.vertices) >= h:
        raise ValueError("Both tubes must enter the bottle with room for clay between and around them")
    for value, expected in (
        (neck, d["neck_radius"]),
        (outlet, d["outlet_radius"]),
        (bore, d["straw_bore"]),
        (tip - top, d["exposed"]),
        (tip - min(p.co.z for p in straw.data.vertices), d["straw_length"]),
        (min(p.co.z for p in seal.data.vertices), h),
        (max(p.co.z for p in portion.data.vertices), d["wall"] + d["pour_ml"] / (pi * d["cup_radius"] ** 2)),
    ):
        if not isclose(value, expected, abs_tol=1e-5):
            raise ValueError(f"Measured {value} cm, expected {expected} cm")
    # Trace the finished meshes after cutting the seal. A contact surface covers only the straw.
    for covered in (True, False):
        if covered:
            pad = _turn("Finger contact", v, [(0.65, tip), (0.65, tip + 1)], seal.data.materials[0])
            if v - x <= stem + 0.65 or tip + 1 >= low + d["stem_length"]:
                raise ValueError("The funnel leaves too little room to cover the straw")
        graph = bpy.context.evaluated_depsgraph_get()
        for center in (x, v):
            # The bowl overhangs the vent. Check the first centimetre of free air above its tip.
            limit = tip + 1 if center == v else max(p.co.z for p in funnel.data.vertices) + 1
            hit = bpy.context.scene.ray_cast(graph, (center, 0, h - 4), (0, 0, 1), distance=limit - (h - 4))
            if hit[0] != (covered and center == v) or (hit[0] and hit[4] != pad):
                raise ValueError(f"Unexpected passage state at x={center}, covered={covered}, hit={hit[4]}")
        if covered:
            bpy.data.objects.remove(pad, do_unlink=True)
    print(f"Neck {2 * neck:g} cm, tube gap {web:g} cm, neck margin {edge:g} cm, exposed straw {tip - top:g} cm")
    print(f"Open and covered paths checked, funnel bore {2 * outlet:g} cm, vent {2 * bore:g} cm")


def assemble() -> None:
    """Fit the two tubes through the same clay collar and show the open trial."""
    d = dimensions()
    h, n, r, w = d["bottle_height"], d["neck_radius"], d["bottle_radius"], d["wall"]
    x, stem, bore = d["stem_x"], d["stem_radius"], d["outlet_radius"]
    v, vent, air = d["vent_x"], d["straw_radius"], d["straw_bore"]
    b, rise = d["bowl_radius"], d["bowl_height"]
    cup, height, dose = d["cup_radius"], d["cup_height"], d["pour_ml"]
    if not 0 < bore < stem < b or not 0 < air < vent or not 0 < w < n < r:
        raise ValueError("Use positive bores and leave room for the walls")
    if not 0 < dose < min(pi * b**2 * rise / 3, pi * cup**2 * (height - w), pi * (r - w) ** 2 * (h - 5)):
        raise ValueError("One pour must fit in the cup, funnel and bottle")

    pet = material("Blue PET", (0.12, 0.62, 0.81), (2, 2, 2), 0.001, 0.18)
    pet.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.38
    gold = material("Tangerine", (1, 0.29, 0.008), (4, 4, 4), 0.003, 0.31)
    mint = material("Mint", (0.01, 0.49, 0.29), (6, 6, 6), 0.003, 0.32)
    pink = material("Berry clay", (0.68, 0.045, 0.22), (2, 2, 2), 0.045)
    blue = material("Water", (0.01, 0.31, 0.83), (1, 1, 1), 0, 0.12)
    bottle = _turn(
        "Bottle",
        0,
        [
            (r - 0.5, 0),
            (r - 0.16, 0.08),
            (r, 0.5),
            (r, 1),
            (r - 0.15, 1.15),
            (r, 1.3),
            (r, h - 5),
            (r - 0.15, h - 4.85),
            (r, h - 4.7),
            (r, h - 4.3),
            (r - 0.25, h - 3.6),
            (n + 0.4, h - 2.2),
            (n + w, h - 1.9),
            (n + w, h - 1.6),
            (n + 0.4, h - 1.5),
            (n + 0.4, h - 1.35),
            (n + w, h - 1.3),
            (n + w, h - 0.25),
            (n + 0.2, h - 0.2),
            (n + 0.2, h),
            (n, h),
            (n, h - 2),
            (r - 0.45, h - 3.75),
            (r - w, h - 4.3),
            (r - w, 0.5),
            (r - 0.5, w),
        ],
        pet,
    )
    top = h + d["clay_thickness"]
    low = h - 1.5
    base = low + d["stem_length"]
    lip = base + rise
    funnel = _turn(
        "Funnel",
        x,
        [
            (stem, low),
            (stem, base),
            (b + w, lip - 0.3),
            (b + 0.25, lip - 0.23),
            (b + 0.25, lip),
            (b, lip),
            (bore, base),
            (bore, low),
        ],
        gold,
        tube=True,
    )
    tip = top + d["exposed"]
    end = tip - d["straw_length"]
    straw = _turn("Vent", v, [(vent, end), (vent, tip), (air, tip), (air, end)], mint, tube=True)
    seal = _turn("Clay", 0, [(n + 0.3, h), (n + 0.42, h + 0.28), (n + 0.38, top - 0.2), (n + 0.14, top)], pink)
    for center, radius in ((x, stem), (v, vent)):
        cutter = _turn("Opening", center, [(radius, h - 1), (radius, top + 1)], pink)
        cut = seal.modifiers.new("Tube passage", "BOOLEAN")
        cut.object = cutter
        cut.operation = "DIFFERENCE"
        bpy.context.view_layer.objects.active = seal
        bpy.ops.object.modifier_apply(modifier=cut.name)
        bpy.data.objects.remove(cutter, do_unlink=True)

    side = -10
    _turn("Measure", side, [(cup + w, 0), (cup + w, height - 0.2), (cup + 0.25, height), (cup, height), (cup, w)], pet)
    level = w + dose / (pi * cup**2)
    portion = _turn("Portion", side, [(cup, w), (cup, level)], blue)
    for i in range(1, 5):
        z = w + i * (level - w) / 2
        box("Graduation", (side, -cup - w, z), (1.3 if i % 2 == 0 else 0.7, 0.12, 0.085), mint, 0.03)
    _check(d, bottle, funnel, straw, seal, portion)
    table = material("Pale stone", (0.65, 0.72, 0.79), (8, 8, 8), 0.012)
    box("Table", (0, 0, -1), (300, 300, 2), table, 0)
    for pos, power, size in [((-23, -18, 38), 14500, 25), ((24, 8, 30), 9300, 17)]:
        light(pos, Vector((0, 0, h)), power, size)
