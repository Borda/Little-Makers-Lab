"""Check the contacts and clearances of a toy hammer suspended from a ruler.

Purpose: Model the setup before release for the adjustment of the ruler overhang.
Scope: Dimensions are centimetres and the handle angle is measured from the ruler.
The model checks rigid geometry. It makes no prediction about actual hammer mass,
contact friction, the strength of the tape or whether a sample stays balanced.
Usage: Run make model hanging-hammer or make render hanging-hammer at repository root.
Outputs: Add the ruler, loop, hammer, stool, catch towel, floor and studio lights.
Failure: Raise ValueError if the loop or handle misses its contact or if a part
touches the stool or catch towel where it needs to hang freely.
Used by: The shared Blender studio for this lab's model and rendered openings.
"""

from math import cos, radians, sin

from geometry import insulated_lead
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all ruler placements and render the middle setup."""
    d = dimensions()
    length, width, thickness = d["ruler"]
    top_length, top_width, height = d["stool"]
    shaft_length, shaft_width, shaft_height = d["handle"]
    angle = radians(d["slope_degrees"])
    tip = d["tip"]
    loop = d["loop"]
    head_x = tip - shaft_length * cos(angle)
    tip_z = height - shaft_height / (2 * cos(angle))
    head_z = tip_z - shaft_length * sin(angle)
    loop_z = tip_z - (tip - loop) * sin(angle) / cos(angle) - shaft_height / (2 * cos(angle))
    head_depth, _head_width, head_height = d["head"]
    if not 0 < head_x < loop < tip < length or width <= shaft_width:
        raise ValueError("The head, loop and tip must fall in order and the loop must clear the ruler sides")
    if loop <= max(d["supported_lengths"]) or head_z - head_height / 2 <= 1:
        raise ValueError("The loop must hang past the stool and the head must clear the folded towel")
    if head_z + head_height / 2 >= height - 2:
        raise ValueError("The head must clear the stool seat")
    for support in d["supported_lengths"]:
        if head_x - head_depth / 2 + support >= top_length - 2:
            raise ValueError("The head needs clearance from the stool legs")
        print(
            f"Support {support:g} cm: loop {loop - support:g} cm beyond edge, head bottom at {head_z - head_height / 2:.2f} cm"
        )
    origin = -d["supported_lengths"][1]
    wood = material("Beech", (0.63, 0.36, 0.15), (3, 15, 18), 0.018)
    blue = material("Painted wood", (0.035, 0.27, 0.54), (12, 12, 12), 0.01)
    red = material("Toy hammer head", (0.78, 0.06, 0.04), (12, 12, 12), 0.013)
    yellow = material("Cotton loop", (0.97, 0.61, 0.08), (20, 20, 24), 0.01)
    cloth = material("Folded towel", (0.27, 0.48, 0.39), (16, 16, 20), 0.02)
    ink = material("Black scale", (0.018, 0.024, 0.035), (5, 5, 5), 0)
    box("Stool seat", (-top_length / 2, 0, height - 1), (top_length, top_width, 2), blue, 0.14)
    for x in (-top_length + 2, -2):
        for y in (-10, 10):
            box("Stool leg", (x, y, (height - 2) / 2), (3, 3, height - 2), blue, 0.1)
    box("Folded towel", (8, 0, 0.5), (40, 16, 1), cloth, 0.18)
    box("Ruler", (origin + length / 2, 0, height + thickness / 2), d["ruler"], wood, 0.035)
    for cm in range(1, int(length)):
        tick = 0.9 if cm % 5 == 0 else 0.46
        box("Graduation", (origin + cm, (tick - width) / 2, height + thickness + 0.012), (0.045, tick, 0.01), ink, 0)
    shaft = box("Hammer handle", (origin + (head_x + tip) / 2, 0, (head_z + tip_z) / 2), d["handle"], wood, 0.12)
    shaft.rotation_euler.y = -angle
    box("Hammer head", (origin + head_x, 0, head_z), d["head"], red, 0.5)
    x = origin + loop
    span = width / 2 + 0.09
    upper = height + thickness + 0.09
    lower = loop_z - 0.09
    path = [(x, -span, upper), (x, span, upper), (x, shaft_width / 2, lower), (x, -shaft_width / 2, lower)]
    insulated_lead("Cotton loop", [*path, path[0]], yellow)
    box("Floor", (0, 0, -0.5), (170, 140, 1), material("Pale floor", (0.64, 0.68, 0.71), (8, 20, 8), 0.01), 0)
    for position, power in [((-20, -23, 45), 6800), ((25, -6, 40), 4200)]:
        light(Vector(position), (0, 0, 9), power, 24)
