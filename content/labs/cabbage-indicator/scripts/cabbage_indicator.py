"""Set out the cabbage indicator test before the first drop.

Purpose: Show three samples, three cups of extract and three dyed strips without revealing any result.
Scope: Matching open cups hold 20 ml of a sample or 15 ml of extract. One, two or three dots pair each sample with its
    cup and strip. The strips lie on a white plate. Liquid colours are examples.
Usage: Run make model cabbage-indicator or make render cabbage-indicator from the project root.
Outputs: Add the cups, plate and strips to the shared studio and report volumes and clearances.
Failure: Raise ValueError if cups touch, a fill or the added spoonful passes the rim, or a strip leaves the plate well.
Used by: tools/studio.py for the local model and illustrated covers.
"""

from math import cos, hypot, isclose, pi, sin, tau

import bpy
from liquids import clear_wall, liquid
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = 96


def _lathe(name, profile, place, finish, *, capped=False):
    """Sweep a radial profile.

    A capped profile closes its first and last ring.
    """
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (start + i, start + (i + 1) % SIDES, start + (i + 1) % SIDES + SIDES, start + i + SIDES)
        for start in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if capped:
        faces.extend((tuple(reversed(range(SIDES))), tuple(range(len(vertices) - SIDES, len(vertices)))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = place
    return part


def _filled_cup(d, x, y, volume, count, finishes):
    """Stand one dotted cup on the table and check the liquid and the spoonful still to come."""
    clear, contents, ink = finishes
    radius, wall, height, base = (d[key] for key in ("cup_radius", "cup_wall", "cup_height", "cup_base"))
    profile = [(radius + wall, 0), (radius + wall, height), (radius, height), (radius, base)]
    cup = _lathe("Clear cup", profile, (x, y, 0), clear, capped=True)
    inner = radius - 0.01
    depth = volume / (pi * inner**2)
    fill = _lathe("Liquid", [(inner, base), (inner, base + depth)], (x, y, 0), contents, capped=True)
    front = -(radius + wall)
    for i in range(count):
        angle = (i - (count - 1) / 2) * 0.36
        spot = (x - front * sin(angle), y + front * cos(angle), 2.95)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.25, location=spot)
        dot = bpy.context.object
        dot.name = "Pen dot"
        dot.scale = (1, 0.12, 1)
        dot.rotation_euler.z = angle
        dot.data.materials.append(ink)
    bpy.context.view_layer.update()
    measured = pi * (fill.dimensions.x / 2) ** 2 * fill.dimensions.z
    if not isclose(measured, volume, rel_tol=0.001):
        raise ValueError(f"The fill measures {measured:.2f} ml instead of {volume} ml")
    room = cup.dimensions.z - base - fill.dimensions.z - d["spoon_ml"] / (pi * inner**2)
    if room <= 0:
        raise ValueError("One more teaspoon would overflow the cup")
    if cup.dimensions.x >= min(d["spacing"], d["row_gap"]):
        raise ValueError("Neighbouring cups touch")
    return measured, fill.dimensions.z, room


def _strips(d, finishes, ink):
    """Lay three dyed strips with their bare dotted ends at the back of the plate."""
    white, dyed = finishes
    width, length, thick = d["paper"]
    bare, step = d["bare_end"], width + d["strip_gap"]
    level = 0.42
    corner = hypot(step + width / 2, length / 2)
    if corner >= d["plate_well"]:
        raise ValueError("The strips do not fit in the flat part of the plate")
    if 2 * d["spot_radius"] >= min(width, length - bare):
        raise ValueError("The wet spot is larger than the dyed part of a strip")
    for i in range(3):
        x = d["plate_x"] + (i - 1) * step
        box("Dyed strip", (x, -bare / 2, level + thick / 2), (width, length - bare, thick), dyed, 0.008)
        end = length / 2 - bare / 2
        box("Bare strip end", (x, end, level + thick / 2), (width, bare, thick), white, 0.008)
        for k in range(i + 1):
            place = (x + (k - i / 2) * 0.75, end, level + thick)
            bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.25, depth=0.008, location=place)
            bpy.context.object.name = "Pen dot"
            bpy.context.object.data.materials.append(ink)
    return d["plate_well"] - corner


def assemble() -> None:
    """Place the samples behind the extract and the strips beside them."""
    d = dimensions()
    clear = material("Clear plastic", (0.95, 0.99, 1), (1, 1, 1), 0, 0.10)
    clear_wall(clear)
    ink = material("Pen ink", (0.012, 0.03, 0.06), (1, 1, 1), 0, 0.5)
    extract = material("Cabbage water", (0.21, 0.06, 0.36), (1, 1, 1), 0, 0.15)
    liquid(extract, (0.26, 0.08, 0.44), transmission=0.35)
    samples = []
    for name, tint, clarity in (
        ("Water", (0.70, 0.90, 0.99), 0.95),
        ("Lemon juice", (0.93, 0.80, 0.30), 0.35),
        ("Soda water", (0.86, 0.90, 0.92), 0.70),
    ):
        finish = material(name, tint, (1, 1, 1), 0, 0.12)
        liquid(finish, tint, transmission=clarity)
        samples.append(finish)

    for i, sample in enumerate(samples):
        x = (i - 1) * d["spacing"]
        back = _filled_cup(d, x, d["row_gap"] / 2, d["sample_ml"], i + 1, (clear, sample, ink))
        front = _filled_cup(d, x, -d["row_gap"] / 2, d["extract_ml"], i + 1, (clear, extract, ink))
    print(f"Sample: {back[0]:.2f} ml at {back[1]:.2f} cm")
    print(f"Extract: {front[0]:.2f} ml at {front[1]:.2f} cm, {front[2]:.2f} cm to the rim after one more teaspoon")

    radius, well, height = d["plate_radius"], d["plate_well"], d["plate_height"]
    china = material("White china", (0.93, 0.94, 0.95), (1, 1, 1), 0, 0.2)
    profile = [(well * 0.8, 0), (well, 0.06), (radius, height - 0.18), (radius + 0.08, height - 0.06), (radius, height)]
    _lathe("White plate", [*profile, (well, 0.42), (0.02, 0.42)], (d["plate_x"], 0, 0), china, capped=True)
    if d["plate_x"] - radius <= d["spacing"] + d["cup_radius"] + d["cup_wall"]:
        raise ValueError("The plate touches the cups")
    bare = material("Filter paper", (0.93, 0.91, 0.86), (17, 17, 17), 0.017)
    dyed = material("Cabbage dyed paper", (0.40, 0.21, 0.56), (17, 17, 17), 0.017)
    print(f"Strips: {_strips(d, (bare, dyed), ink):.2f} cm inside the edge of the plate well")

    top = material("Teal tabletop", (0.20, 0.40, 0.42), (2, 2, 2), 0.002)
    kitchen_table(60, 34, top)
    light((-8, -8, 15), (6, 0, 1), 2400, 10)
    light((18, 7, 13), (8, 0, 1), 1800, 9)
