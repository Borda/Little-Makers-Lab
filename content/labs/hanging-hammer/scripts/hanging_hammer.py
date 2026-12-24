"""Check the contacts and clearances of a spoon hammer suspended from a ruler.

Purpose: Model the held setup before the child lifts a hand from the ruler.
Scope: Dimensions are centimetres and the handle angle is measured from the ruler.
The model checks rigid geometry and the flat length of the string loop. It also
prints an estimated balance point for assumed masses. It does not show whether an
actual sample stays balanced.
Usage: Run make model hanging-hammer or make render hanging-hammer at repository root.
Outputs: Add the ruler, loop, spoon, clay head, stool, towel, floor and studio lights.
Failure: Raise ValueError if the loop or handle misses its contact or if a part
touches the stool or towel where it needs to hang freely.
Used by: The shared Blender studio for this lab's model and rendered openings.
"""

from math import cos, hypot, pi, radians, sin

import bpy
from geometry import insulated_lead, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

DENSITIES = {"clay": 1.7, "nylon": 1.14}
RULER_GRAMS = 22
TOWEL = 1


def handle_point(d: dict, distance: float) -> tuple[float, float]:
    """Return the ruler coordinate and height of a point measured along the handle from its free end."""
    angle = radians(d["slope_degrees"])
    lift = d["spoon"][1] / (2 * cos(angle))
    return d["loop"] + (d["handle_mark"] - distance) * cos(angle), d["stool"][2] - lift - distance * sin(angle)


def balance_point(d: dict) -> float:
    """Estimate how much of the ruler must rest on the stool, in centimetres from its zero end."""
    head_length, head_width = d["head"]
    shaft_length, shaft_width = d["spoon"]
    clay = pi * head_width**2 / 4 * head_length * DENSITIES["clay"]
    shaft = pi * shaft_width**2 / 4 * shaft_length * DENSITIES["nylon"]
    parts = [
        (RULER_GRAMS, d["ruler"][0] / 2),
        (shaft, handle_point(d, shaft_length / 2)[0]),
        (clay, handle_point(d, d["head_centre"])[0]),
    ]
    return sum(mass * x for mass, x in parts) / sum(mass for mass, _ in parts)


def check_fit(d: dict) -> None:
    """Check the contacts, the loop length and every clearance."""
    length, width, thickness = d["ruler"]
    height, shaft_width, head_width, loop = d["stool"][2], d["spoon"][1], d["head"][1], d["loop"]
    end = handle_point(d, 0)[0]
    head_z = handle_point(d, d["head_centre"])[1]
    if not loop < end < length or width <= shaft_width:
        raise ValueError("The handle end must reach under the ruler beyond the loop")
    if loop <= max(d["supported_lengths"]):
        raise ValueError("The loop must hang past the stool")
    if head_z - head_width / 2 <= TOWEL + 1 or head_z + head_width / 2 >= height - 3:
        raise ValueError("The head must clear the towel and the stool seat")
    lift = shaft_width / (2 * cos(radians(d["slope_degrees"])))
    drop = height + thickness - (handle_point(d, d["handle_mark"])[1] - lift)
    flat = (width + 2 * hypot(drop, (width - shaft_width) / 2) + shaft_width) / 2
    print(f"Handle end at {end:.1f} cm on the ruler, loop needs {flat:.1f} cm folded flat")
    if abs(flat - d["loop_length"]) > 0.6:
        raise ValueError("The knotted loop does not fit around the ruler and the handle")
    for support in d["supported_lengths"]:
        print(
            f"Support {support:g} cm: loop {loop - support:g} cm beyond edge, "
            f"head {head_z - head_width / 2 - TOWEL:.1f} cm above towel"
        )
    print(f"Estimated balance point: {balance_point(d):.1f} cm")


def assemble() -> None:
    """Check all ruler placements and render the first, longest support."""
    d = dimensions()
    check_fit(d)
    length, width, thickness = d["ruler"]
    top_length, top_width, height = d["stool"]
    shaft_length, shaft_width = d["spoon"]
    bowl_length, bowl_width, bowl_depth = d["bowl"]
    head_length, head_width = d["head"]
    angle = radians(d["slope_degrees"])
    loop, mark, towel = d["loop"], d["handle_mark"], TOWEL
    lift = shaft_width / (2 * cos(angle))
    origin = -max(d["supported_lengths"])
    plastic = material("Purple plastic", (0.36, 0.24, 0.68), (8, 8, 8), 0)
    ruler = material("Birch ruler", (0.78, 0.55, 0.2), (3, 15, 18), 0.012)
    blue = material("Painted wood", (0.035, 0.27, 0.54), (12, 12, 12), 0.01)
    red = material("Red plasticine", (0.78, 0.08, 0.05), (12, 12, 12), 0.02)
    green = material("Cotton string", (0.03, 0.36, 0.33), (20, 20, 24), 0.01)
    tape = material("Masking tape", (0.93, 0.83, 0.5), (12, 12, 12), 0.005)
    cloth = material("Folded towel", (0.27, 0.48, 0.39), (16, 16, 20), 0.02)
    ink = material("Black scale", (0.018, 0.024, 0.035), (5, 5, 5), 0)
    box("Stool seat", (-top_length / 2, 0, height - 1), (top_length, top_width, 2), blue, 0.14)
    for x in (-top_length + 3.25, -3.25):
        for y in (-top_width / 2 + 1.75, top_width / 2 - 1.75):
            box("Stool leg", (x, y, (height - 2) / 2), (2.5, 2.5, height - 2), blue, 0.1)
    box("Folded towel", (-0.5, 1, towel / 2), (27, 12, towel), cloth, 0.18)
    box("Ruler", (origin + length / 2, 0, height + thickness / 2), d["ruler"], ruler, 0.035)
    for cm in range(1, int(length)):
        tick = 1.5 if cm % 5 == 0 else 0.8
        box("Graduation", (origin + cm, (tick - width) / 2, height + thickness + 0.012), (0.05, tick, 0.01), ink, 0)

    def point(distance: float) -> tuple:
        """Place a handle point in the scene with the longest support on the stool."""
        x, z = handle_point(d, distance)
        return origin + x, 0, z

    shaft = smooth_cylinder(
        "Hammer handle", point(shaft_length / 2 - 2), shaft_width / 2, shaft_length - 4, plastic, sides=48
    )
    shaft.rotation_euler.y = pi / 2 - angle
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=point(27))
    bowl = bpy.context.object
    bowl.name = "Spoon bowl"
    bowl.scale = (bowl_length, bowl_width, bowl_depth)
    bowl.rotation_euler.y = -angle
    bowl.data.materials.append(plastic)
    head = smooth_cylinder("Clay head", point(d["head_centre"]), head_width / 2, head_length, red, sides=64)
    head.rotation_euler.x = pi / 2
    bevel = head.modifiers.new("Soft rim", "BEVEL")
    bevel.width, bevel.segments, bevel.limit_method = 0.4, 5, "ANGLE"

    x = origin + loop
    span = width / 2 + 0.09
    upper = height + thickness + 0.09
    lower = handle_point(d, mark)[1] - lift - 0.09
    path = [(x, -span, upper), (x, span, upper), (x, shaft_width / 2, lower), (x, -shaft_width / 2, lower)]
    insulated_lead("String loop", [*path, path[0]], green)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x, -0.3, lower - 0.2))
    bpy.context.object.data.materials.append(green)
    for reach in (-1.6, 1.4):
        tail = [(x, -0.3, lower - 0.2), (x + reach * 0.6, -0.5, lower - 1.6), (x + reach, -0.6, lower - 3.2)]
        insulated_lead("String end", tail, green)
    box("Tape on ruler", (x, 0, upper + 0.1), (2.4, 2.2, 0.03), tape, 0)
    band = smooth_cylinder(
        "Tape on handle", (x, 0, handle_point(d, mark)[1]), shaft_width / 2 + 0.16, 2.2, tape, sides=48
    )
    band.rotation_euler.y = pi / 2 - angle
    box("Floor", (0, 0, -0.5), (170, 140, 1), material("Pale floor", (0.64, 0.68, 0.71), (8, 20, 8), 0.01), 0)
    for position, power in [((-20, -23, 45), 6800), ((25, -6, 40), 4200)]:
        light(Vector(position), (0, 0, 9), power, 24)
