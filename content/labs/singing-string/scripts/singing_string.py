"""Build the acoustic guitar with five damped strings and one free string.

Purpose: Show the borrowed instrument, sound hole, frets and cloth in their actual
    experimental relationship without showing the result of either sung pitch.
Scope: Make a schematic but dimensioned classical guitar using centimetres. The body
    provides the physical frame and a real opening. Soundboard stiffness, resonance,
    pitch matching and damping strength are outside the model.
Usage: Run make model singing-string for the fit check or build the illustrated lab
    for a view of the same assembled setup.
Outputs: Add the model, stopped strings and folded cloth to the studio and print their clearances.
Failure: Raise ValueError if the example fails the sound-hole, scale or cloth clearance checks.
Used by: tools/studio.py during model validation and illustrated lab rendering.
"""

from math import cos, exp, isclose, sin, tau

from geometry import mesh_object
from studio import box, dimensions, light, material


def _body(d: dict, wood) -> None:
    """Build the soundboard, body wall and back around an unobstructed aperture."""
    count = 80
    angles = [tau * index / count for index in range(count)]
    length, width, depth = d["body_half_length"], d["body_half_width"], d["body_depth"]
    radius = d["sound_hole_radius"]
    outer = [
        (length * cos(a), width * (1 - 0.3 * exp(-((cos(a) / 0.32) ** 2))) * (1 - 0.18 * cos(a)) * sin(a))
        for a in angles
    ]
    vertices = [
        *((x, y, 0) for x, y in outer),
        *((x, y, depth) for x, y in outer),
        *((radius * cos(a), radius * sin(a), depth) for a in angles),
        *((radius * cos(a), radius * sin(a), depth - 0.25) for a in angles),
    ]
    faces = [tuple(reversed(range(count)))]
    for start in range(0, 3 * count, count):
        for index in range(count):
            a, b = start + index, start + (index + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh_object("Acoustic guitar body", vertices, faces, wood)


def assemble() -> None:
    """Assemble the example and validate the undamped string's route."""
    d = dimensions()
    bridge, nut = d["bridge_x"], d["nut_x"]
    depth, string_z = d["body_depth"], d["strings_z"]
    string_pitch = d["string_y"]
    if not (bridge < -d["sound_hole_radius"] < d["sound_hole_radius"] < d["body_half_length"] < nut):
        raise ValueError("Bridge, sound hole and neck must keep the reference positions apart.")
    maple = material("Spruce top and maple back", (0.78, 0.50, 0.22), (2, 15, 5), 0.012, 0.28)
    walnut = material("Dark fingerboard", (0.15, 0.066, 0.035), (2, 15, 5), 0.008, 0.30)
    nylon = material("Light nylon strings", (0.88, 0.81, 0.65), (10, 10, 10), 0.005, 0.33)
    trim = material("Fret and tuning hardware", (0.59, 0.55, 0.47), (15, 15, 15), 0.006, 0.28)
    cloth = material("Green folded cloth", (0.11, 0.39, 0.29), (21, 21, 25), 0.023, 0.8)
    table = material("Blue tabletop", (0.22, 0.38, 0.44), (8, 8, 8), 0.014)
    _body(d, maple)
    box("Neck", (37, 0, depth - 1.06), (32, 6, 2.45), walnut, 0.25)
    box("Head", (57.5, 0, depth - 1.12), (9, 7.3, 1.55), maple, 0.45)
    for row in (-1, 1):
        for x in (54.8, 57.4, 60):
            box("Tuning peg", (x, row * 4.25, depth - 0.92), (1.1, 1.4, 0.45), trim, 0.16)
    box("Bridge", (bridge, 0, depth + 0.42), (2.8, 8.5, 0.84), walnut, 0.18)
    box("Nut", (nut, 0, depth + 0.50), (0.4, 6.1, 1), trim, 0.14)
    base_length = nut - bridge
    for fret in range(1, 15):
        fret_x = bridge + base_length / (2 ** (fret / 12))
        if fret_x >= 21.3:
            box("Fret", (fret_x, 0, d["fretboard_top"] + 0.05), (0.15, 5.85, 0.1), trim, 0.04)
    for index in range(6):
        y = (index - 2.5) * string_pitch
        box("Acoustic string", ((bridge + nut) / 2, y, string_z), (base_length, 0.06, 0.06), nylon, 0.025)
    pad = box("Folded cloth", (49.8, -0.5, string_z - 0.32), (3.4, 5, 0.64), cloth, 0.19)
    if pad.location.y + pad.dimensions.y / 2 >= 2.5 * string_pitch - 0.03 or not isclose(base_length, 65):
        raise ValueError("The folded cloth needs to leave the full example open scale free.")
    print(f"Open scale {base_length:g} cm; free string clears folded cloth by 0.47 cm.")
    box("Padded table", (17, 0, -0.5), (125, 80, 1), table, 0.1)
    light((-20, -32, 62), (10, 0, 6), 6200, 23)
    light((42, 30, 48), (22, 0, 6), 5200, 22)
