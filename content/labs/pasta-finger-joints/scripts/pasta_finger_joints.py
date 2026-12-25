"""Model whole pasta tubes joined by a tape hinge and stopped by rim contact.

Purpose: Check the effect of removable card stops on the closing angle at one tabletop joint.
Scope: Treat the tubes as straight open cylinders and tape as an ideal in-plane hinge at the outer edge.
    The dimensions cover the stated diameter range. Ignore tape migration, crushed rims and variation in cut ends.
Usage: Run make model pasta-finger-joints or make render pasta-finger-joints from the repository root.
Outputs: Draw the straight joint with its card stops on the drawn finger. Print the angle and the travel of the
    free end at first ideal contact with and without stops for each checked diameter.
Failure: Raise ValueError if the tape cannot span the opening, the stops touch in the starting position, a part
    leaves the drawn finger at the start or the base while bending, or the calculated contact points fail to coincide. Also raise it if a hinge anywhere along the
    taut tape could hide the effect of the stops.
Used by: The shared Blender studio for illustrated lab, chapter and book openings.
"""

from math import acos, asin, atan, cos, degrees, hypot, pi, sin

import bpy
from geometry import cardboard_ring, check_length, mesh_extent, mesh_object, plan_stroke
from studio import box, dimensions, light, material


def _letter(value: str, x: float, height: float, ink: bpy.types.Material) -> None:
    """Write one part mark on top of a tube."""
    bpy.ops.object.text_add(location=(x, 0, height))
    mark = bpy.context.object
    mark.name = f"Mark {value}"
    mark.data.body = value
    mark.data.size = 0.85
    mark.data.offset = 0.02
    mark.data.align_x = "CENTER"
    mark.data.align_y = "CENTER"
    mark.data.materials.append(ink)


def _drape(x: float, width: float, radius: float, tape: bpy.types.Material) -> None:
    """Lay a strip of tape over a tube and down to the sheet on both sides."""
    reach, lift, grip = radius + 0.03, 0.045, 1.6
    middle = radius + 0.03
    # The free part of the strip touches the tube as a tangent from the point where it leaves the sheet.
    start = acos(reach / hypot(grip, middle)) - atan(middle / grip)
    turns = [start + (pi - 2 * start) * step / 24 for step in range(25)]
    profile = [(reach * cos(turn), middle + reach * sin(turn)) for turn in turns]
    profile = [(grip + 0.3, lift), (grip, lift), *profile, (-grip, lift), (-grip - 0.3, lift)]
    vertices = [(x + side * width / 2, y, z) for y, z in profile for side in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(profile) - 1)]
    mesh_object("Tape on fixed tube", vertices, faces, tape)


def _strap(x: float, width: float, radius: float, stop: tuple[float, float], tape: bpy.types.Material) -> None:
    """Lay a strip of tape from the top of a tube over its stop of the given depth and height."""
    depth, height = stop
    crown = [(radius * sin(turn / 10), radius + 0.03 + (radius + 0.03) * cos(turn / 10)) for turn in range(-2, 8)]
    far = radius + depth + 0.03
    profile = [*crown, (radius + 0.06, height + 0.07), (far, height + 0.07), (far, 0.3)]
    vertices = [(x + side * width / 2, y, z) for y, z in profile for side in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(profile) - 1)]
    mesh_object("Tape over a stop", vertices, faces, tape)


def _patch(name: str, outline: list, z: float, surface: bpy.types.Material) -> None:
    """Paint a flat area on the base."""
    mesh_object(name, [(x, y, z) for x, y in outline], [tuple(range(len(outline)))], surface)


def _draw_finger(d: dict, shift: tuple[float, float], ink: bpy.types.Material) -> None:
    """Draw the finger from the side with its nail and the wrinkles at the joint."""
    low, high = d["finger"]["edges"]
    straight, z = d["finger"]["straight"], 0.035
    middle, round_tip = (low + high) / 2, (high - low) / 2
    skin = material("Pink pencil on card", (0.90, 0.47, 0.38), (14, 15, 16), 0.001, finish="paper")
    white = material("White paper nail", (0.94, 0.95, 0.92), (150, 200, 150), 0.001)

    def shape(inset: float, start: float) -> list:
        """Return the outline of the finger, moved inwards by the inset."""
        turns = [pi * (step / 30 - 0.5) for step in range(31)]
        size = round_tip - inset
        arc = [(straight + size * cos(turn), middle + size * sin(turn)) for turn in turns]
        return [(x + shift[0], y + shift[1]) for x, y in [(start, low + inset), *arc, (start, high - inset)]]

    _patch("Finger outline", shape(0, 0.02), z, ink)
    _patch("Finger", shape(0.1, 0.02), z + 0.004, skin)
    turns = [-pi / 2 + step * 0.105 for step in range(10)]
    rim = [(straight + round_tip * cos(turn), middle + round_tip * sin(turn)) for turn in turns]
    inner = [(straight + 1.0, low + 0.60), (straight + 0.35, low + 0.42), (straight - 0.1, low + 0.2)]
    nail = [(x + shift[0], y + shift[1]) for x, y in [(straight - 0.7, low), *rim, *inner]]
    _patch("Nail outline", nail, z + 0.008, ink)
    centre = [sum(value) / len(nail) for value in zip(*nail, strict=True)]
    small = [(centre[0] + 0.86 * (x - centre[0]), centre[1] + 0.72 * (y - centre[1])) for x, y in nail]
    _patch("Nail", small, z + 0.012, white)
    for dx, reach in ((-0.45, 0.24), (0, 0.34), (0.45, 0.24)):
        plan_stroke("Wrinkle", (dx, low + shift[1]), (dx, low + shift[1] + reach), z + 0.01, ink, 0.06)
        far = high + shift[1]
        plan_stroke("Crease", (dx * 0.8, far), (dx * 0.55, far - 1.1 * reach), z + 0.01, ink, 0.06)


def _check_base(d: dict, stop_depth: float) -> None:
    """Keep the straight joint inside the drawn finger and the bent joint on the base."""
    finger, (base_length, base_width, _) = d["finger"], d["card"]
    low, high = finger["edges"]
    end = finger["start"] + 2 * d["length"] + d["opening"]
    if end > finger["straight"] or finger["straight"] + (high - low) / 2 > base_length - 2:
        raise ValueError("The tubes must end before the round fingertip, and the finger before the edge of the base")
    hinge_x, hinge_y = finger["start"] + d["length"] + d["opening"] / 2, low + finger["seat"]
    for size in d["diameters"]:
        if hinge_y + size + stop_depth > high:
            raise ValueError("Tube and stop must fit between the two lines of the finger")
        angle = 2 * atan(d["opening"] / 2 / size)
        reach = d["opening"] / 2 + d["length"]
        top = hinge_y + reach * sin(angle) + size * cos(angle)
        if top > base_width - 1:
            raise ValueError("Leave at least 1 cm of the base past the bent tube for the marks")
        print(f"  tube {size:.1f} cm: stop ends {high - hinge_y - size - stop_depth:.1f} cm inside the finger")
        print(f"  bent tube reaches {top:.1f} of {base_width:g} cm above the lower edge, hinge at {hinge_x:g} cm")


def _contact(size: float, offset: float, half: float) -> float:
    """Return the angle in degrees at which the two inside corners meet."""
    # The inside corners are each half a gap from the hinge and one combined width above it.
    reach = size + offset
    angle = 2 * atan(half / reach)
    check_length("Coincident stop x", half * cos(angle) - reach * sin(angle), -half)
    check_length("Coincident stop y", half * sin(angle) + reach * cos(angle), reach)
    return degrees(angle)


def assemble() -> None:
    """Render the common starting position and verify both contact angles throughout the size range."""
    d = dimensions()
    length, opening = d["length"], d["opening"]
    bumper_length, bumper_width, bumper_height = d["bumper"]
    stop_depth = d["layers"] * bumper_height
    half = opening / 2
    if not 0 < d["wall"] < min(d["diameters"]) / 2 or not opening < d["tape_length"] < 2 * length + opening:
        raise ValueError("Check tube wall and tape length")
    if not 0 < bumper_length < length or not 0 < bumper_width < min(d["diameters"]) or bumper_height <= 0:
        raise ValueError("Each stop must fit and extend past the inside of a tube")

    pasta = material("Dry pasta", (0.86, 0.46, 0.07), (155, 175, 120), 0.08)
    base = material("Kraft cardboard", (0.62, 0.42, 0.24), (6, 7, 8), 0.002)
    card = material("Card stops", (0.48, 0.25, 0.12), (185, 140, 180), 0.10)
    tape = material("Blue tape", (0.18, 0.40, 0.70), (145, 145, 120), 0.03)
    wood = material("Slate blue tabletop", (0.045, 0.16, 0.26), (0.7, 1, 3), 0.01)
    box("Table", (0, 0, -0.52), (90, 80, 1), wood, 0)
    _check_base(d, stop_depth)

    diameter = d["diameters"][1]
    radius = diameter / 2
    base_length, base_width, base_depth = d["card"]
    shift = (-half - length - d["finger"]["start"], -radius - d["finger"]["edges"][0] - d["finger"]["seat"])
    middle = (base_length / 2 + shift[0], base_width / 2 + shift[1], 0.03 - base_depth / 2)
    box("Cereal box base", middle, (base_length, base_width, base_depth), base, 0.012)
    ink = material("Dark ink", (0.02, 0.06, 0.10), (120, 120, 120), 0.0)
    _draw_finger(d, shift, ink)
    built = []
    for mark, x in (("A", -half - length), ("B", half)):
        tube = cardboard_ring(mark, (0, 0, 0), radius, d["wall"], length, pasta)
        tube.rotation_euler.y = atan(1) * 2
        tube.location = (x, 0, radius + 0.03)
        low, high = mesh_extent(tube, 0)
        check_length(f"Tube {mark}", high - low, length)
        built.append((low, high))
    check_length("Starting gap", built[1][0] - built[0][1], opening)
    box("Tape hinge", (0, -radius, radius + 0.03), (d["tape_length"], 0.055, 0.68), tape, 0.01)
    _drape(-half - length + 0.85, 1.2, radius, tape)
    for mark, x in (("A", -2.6), ("B", 3.3)):
        _letter(mark, x, diameter + 0.04, ink)
    for x in (-half - bumper_length / 2, half + bumper_length / 2):
        for layer in range(d["layers"]):
            y = radius + (layer + 0.5) * bumper_height
            size = (bumper_length, bumper_height - 0.02, bumper_width)
            box("Cardboard stop", (x, y, bumper_width / 2 + 0.05), size, card, 0.018)
        _strap(x, 0.55, radius, (stop_depth, bumper_width), tape)

    arm = half + length
    for size in d["diameters"]:
        bare, stopped = (_contact(size, offset, half) for offset in (0, stop_depth))
        # A hinge at either end of the taut gap gives the extreme angles.
        least_bare = degrees(atan(opening / size))
        most_stopped = degrees(asin(opening / (size + stop_depth)))
        if most_stopped >= least_bare:
            raise ValueError("The stops should meet first wherever the taut tape bends")
        travel = [2 * arm * sin(atan(half / reach)) for reach in (size, size + stop_depth)]
        print(f"Tube diameter {size:.2f} cm: bare {bare:.1f} degrees, stops {stopped:.1f} degrees")
        print(
            f"  travel {travel[0]:.2f} and {travel[1]:.2f} cm, limits {least_bare:.1f} and {most_stopped:.1f} degrees"
        )

    light((-5, -8, 15), (0, 0, 0), 900, 12)
    light((4, 8, 12), (0, 0, 0), 600, 10)
