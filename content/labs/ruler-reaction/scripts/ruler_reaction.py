"""Model the card reaction ruler with the scale and colours used to read each catch.

Purpose: Give the illustrator a model of the doubled card ruler and check the printed fall times.
Scope: Read centimetres from out/geometry.json, place the ruler on the tabletop and calculate its straight fall.
    Tilting, spinning and the catch itself are outside this static model.
Usage: Run make model ruler-reaction or make render ruler-reaction from the repository root.
Outputs: Add the folded card, coloured zones, scale, tabletop and lighting to the shared studio scene.
Failure: Raise an error before publishing the model if the ticks, the grip or a printed time is wrong.
Used by: The Little Makers Lab Blender model and rendering workflow for the reaction ruler card.
"""

from itertools import pairwise
from math import cos, isclose, radians, sin, sqrt

import bpy
from studio import box, dimensions, light, material

GRAVITY = 980.0  # cm/s²
AIR_DENSITY = 0.0012  # g/cm³
AIR_VISCOSITY = 0.15  # cm²/s


def fall_time(distance: float, length: float, width: float, thickness: float, mass: float) -> float:
    """Time a straight fall through air in small steps.

    The drag adds laminar friction on both faces and the pressure on the lower edge.
    """
    dt, time, speed, fallen = 1e-5, 0.0, 0.0, 0.0
    while fallen < distance:
        reynolds = max(speed * length / AIR_VISCOSITY, 1)
        area = 2 * length * width * 1.328 / sqrt(reynolds) + 2 * width * thickness
        speed += (GRAVITY - 0.5 * AIR_DENSITY * speed**2 * area / mass) * dt
        fallen += speed * dt
        time += dt
    return time


def check_times(d: dict, thickness: float) -> None:
    """Compare every printed time with free fall and with the fall of the light strip in air."""
    length, width = d["strip"]
    grip = length - d["last_tick"]
    mass = d["card_mass"] * d["layers"]
    marks = [(length, mark, time) for mark, time in zip(d["zones"], d["zone_times"], strict=True)]
    marks += [
        (2 * length - grip, mark, time) for mark, time in zip(d["extension_zones"], d["extension_times"], strict=True)
    ]
    for strip_length, mark, printed in marks:
        free = sqrt(2 * mark / GRAVITY)
        in_air = fall_time(mark, strip_length, width, thickness, mass * strip_length * width)
        if abs(free - printed) > 0.005 or abs(in_air - printed) > 0.005:
            raise ValueError(f"The printed time at {mark} cm is wrong: {free:.3f} s free, {in_air:.3f} s in air")
        lag = 0.5 * GRAVITY * in_air**2 - mark
        print(f"Fall to {mark} cm: {free:.4f} s free, {in_air:.4f} s in air, {lag:.2f} cm lag, printed {printed:g} s")


def assemble() -> None:
    """Lay the two glued halves, the zones and equally spaced marks from the zero end."""
    d = dimensions()
    length, width = d["strip"]
    layers = d["layers"]
    thickness = d["card"] * layers
    last_tick, pitch, zones = d["last_tick"], d["tick_pitch"], d["zones"]
    if not 0 < pitch <= last_tick < length or length - last_tick < 1.5:
        raise ValueError("The scale must fit on the ruler and leave at least 1.5 cm to hold")
    if zones[-1] != last_tick or d["extension_last_tick"] != 2 * last_tick:
        raise ValueError("The last colour must end with the scale, and a second strip must double it")
    if 2 * length - (length - last_tick) - d["extension_last_tick"] < 1.5:
        raise ValueError("The extension leaves too little to hold")
    check_times(d, thickness)

    card = material("Kraft cardboard", (0.62, 0.42, 0.24), (6, 7, 8), 0.002)
    ink = material("Graphite", (0.025, 0.033, 0.038), (18, 18, 18), 0.001)
    table = material("Slate blue tabletop", (0.045, 0.20, 0.26), (0.7, 1, 3), 0.01)
    paints = [
        material(f"{name} pencil on card", colour, (14, 15, 16), 0.001, finish="paper")
        for name, colour in (
            ("Green", (0.36, 0.80, 0.26)),
            ("Yellow", (1.0, 0.80, 0.14)),
            ("Orange", (1.0, 0.42, 0.14)),
        )
    ]
    angle = radians(10)

    def point(x: float, y: float, z: float) -> tuple[float, float, float]:
        """Place parts in the plane of the turned ruler."""
        return (cos(angle) * x - sin(angle) * y, sin(angle) * x + cos(angle) * y, z)

    halves = []
    for number in range(layers):
        half = box(
            f"Card half {number + 1}",
            (0, 0, d["card"] * (number + 0.5)),
            (length, width, d["card"] * 0.94),
            card,
            0.012,
        )
        half.rotation_euler.z = angle
        halves.append(half)
    if not isclose(sum(half.dimensions.y for half in halves), 6, abs_tol=0.00001):
        raise ValueError("The two halves do not add up to the 6 cm strip that the child cuts")

    skin = 0.004
    for start, end, paint in zip([0, *zones], zones, paints, strict=False):
        zone = box(
            f"Zone to {end} cm",
            point((start + end) / 2 - length / 2, 0, thickness + skin / 2),
            (end - start, width - 0.04, skin),
            paint,
            0,
        )
        zone.rotation_euler.z = angle

    ticks = []
    for measure in range(0, last_tick + 1, pitch):
        x = measure - length / 2 + (0.03 if measure == 0 else 0)
        tick_length = width - 0.06 if measure in zones else 1.1 if measure % 5 == 0 else 0.62
        tick = box(
            f"{measure} cm tick",
            point(x, (tick_length - width) / 2 + 0.03, thickness + skin),
            (0.05, tick_length, 0.008),
            ink,
            0.002,
        )
        tick.rotation_euler.z = angle
        ticks.append(tick)
        if measure % 5 == 0 or measure == last_tick:
            label = bpy.data.curves.new(f"Label {measure}", "FONT")
            label.body = str(measure)
            label.size = 1.35
            label.align_x = "LEFT" if measure == 0 else "RIGHT"
            label.materials.append(ink)
            obj = bpy.data.objects.new(f"Scale label {measure}", label)
            bpy.context.collection.objects.link(obj)
            obj.location = point(x + (0.12 if measure == 0 else -0.14), -0.12, thickness + skin + 0.005)
            obj.rotation_euler.z = angle

    extents = [tick.location.x * cos(angle) + tick.location.y * sin(angle) for tick in ticks]
    if not all(isclose(v - u, pitch, abs_tol=0.031) for u, v in pairwise(extents)):
        raise ValueError("The centimetre ticks are not evenly spaced")
    if not isclose(extents[-1] - extents[0], last_tick, abs_tol=0.031):
        raise ValueError("The first and last ticks do not delimit the complete scale")
    print(
        f"Card ruler verified: {length:g} × {width:g} × {thickness:g} cm, ticks {pitch:g} cm apart, "
        f"grip {length - last_tick:g} cm"
    )

    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -14, 30), (0, 0, 0), 2600, 25)
    light((17, 8, 18), (0, 0, 0), 540, 18)
