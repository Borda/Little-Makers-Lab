"""Model the paper reaction ruler with the scale used to read each catch.

Purpose: Give the illustrator a model of the folded ruler with a readable centimetre scale.
Scope: Read centimetres from out/geometry.json and place the paper and graphite on the tabletop.
    Height in the test and time of fall are outside this static model.
Usage: Run make model ruler-reaction or make render ruler-reaction from the repository root.
Outputs: Add the folded ruler, scale, tabletop and lighting to the shared studio scene.
Failure: Raise an error before publishing the model if the tick spacing, paper size or top grip is invalid.
Used by: The Little Makers Lab Blender model and rendering workflow for the reaction ruler card.
"""

from itertools import pairwise
from math import cos, isclose, radians, sin

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Fold the model width and lay out equally spaced marks from its lower end."""
    d = dimensions()
    length, sheet_width, ply = d["sheet"]
    layers = 2 ** d["folds"]
    width = sheet_width / layers
    thickness = ply * layers
    last_tick, pitch = d["last_tick"], d["tick_pitch"]
    if not 0 < pitch <= last_tick < length or length - last_tick < 1:
        raise ValueError("The scale must fit on the strip and leave at least 1 cm to hold")

    paper = material("Saffron paper", (0.95, 0.72, 0.31), (17, 18, 19), 0.003)
    ink = material("Graphite", (0.025, 0.033, 0.038), (18, 18, 18), 0.001)
    table = material("Slate blue tabletop", (0.045, 0.20, 0.26), (0.7, 1, 3), 0.01)
    strip = box("Folded A4 ruler", (0, 0, thickness / 2), (length, width, thickness), paper, 0.025)
    if not isclose(strip.dimensions.y * layers, sheet_width, abs_tol=0.00001):
        raise ValueError("The folded width does not recover the available paper width")

    angle = radians(10)
    strip.rotation_euler.z = angle

    def point(x: float, y: float, z: float) -> tuple[float, float, float]:
        """Place scale marks in the plane of the turned strip."""
        return (cos(angle) * x - sin(angle) * y, sin(angle) * x + cos(angle) * y, z)

    ticks = []
    for measure in range(0, last_tick + 1, pitch):
        x = measure - length / 2
        long = measure % 5 == 0 or measure == last_tick
        tick_length = 1 if long else 0.54
        tick = box(
            f"{measure} cm tick",
            point(x, width / 2 - tick_length / 2, thickness),
            (0.045, tick_length, 0.008),
            ink,
            0.004,
        )
        tick.rotation_euler.z = angle
        ticks.append(tick)
        if long:
            label = bpy.data.curves.new(f"Label {measure}", "FONT")
            label.body = str(measure)
            label.size = 0.72
            label.align_x = "LEFT" if measure == 0 else "CENTER"
            label.materials.append(ink)
            obj = bpy.data.objects.new(f"Scale label {measure}", label)
            bpy.context.collection.objects.link(obj)
            obj.location = point(x, -0.75, thickness + 0.005)
            obj.rotation_euler.z = angle

    extents = [(tick.location.x * cos(angle) + tick.location.y * sin(angle)) for tick in ticks]
    if not all(isclose(v - u, pitch, abs_tol=0.00001) for u, v in pairwise(extents)):
        raise ValueError("The centimetre ticks are not evenly spaced")
    if not isclose(extents[-1] - extents[0], last_tick, abs_tol=0.00001):
        raise ValueError("The first and last ticks do not delimit the complete scale")
    print(f"Paper ruler verified: {length:g} × {width:g} cm, ticks {pitch:g} cm apart, grip {length - last_tick:g} cm")

    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -14, 30), (0, 0, 0), 1600, 25)
    light((17, 8, 18), (0, 0, 0), 540, 18)
