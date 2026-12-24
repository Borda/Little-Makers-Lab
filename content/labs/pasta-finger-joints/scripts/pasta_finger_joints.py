"""Model whole pasta tubes joined by a tape hinge and stopped by rim contact.

Purpose: Check the effect of removable card stops on the closing angle at one tabletop joint.
Scope: Treat the tubes as straight open cylinders and tape as an ideal in-plane hinge at the outer edge.
    The dimensions cover the stated diameter range. Ignore tape migration, crushed rims and variation in cut ends.
Usage: Run make model pasta-finger-joints or make render pasta-finger-joints from the repository root.
Outputs: Draw the straight control joint and unmounted card stops. Print the angle and the travel of the free
    end at first ideal contact with and without stops for each checked diameter.
Failure: Raise ValueError if the tape cannot span the opening, the stops touch in the starting position or
    the calculated contact points fail to coincide. Also raise it if a hinge anywhere along the
    taut tape could hide the effect of the stops.
Used by: The shared Blender studio for illustrated lab, chapter and book openings.
"""

from math import acos, asin, atan, cos, degrees, hypot, pi, sin

import bpy
from geometry import cardboard_ring, check_length, mesh_extent, mesh_object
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
    paper = material("White paper", (0.94, 0.95, 0.92), (150, 200, 150), 0.03)
    card = material("Card stops", (0.48, 0.25, 0.12), (185, 140, 180), 0.10)
    tape = material("Blue tape", (0.18, 0.40, 0.70), (145, 145, 120), 0.03)
    wood = material("Tabletop", (0.50, 0.35, 0.24), (4, 20, 6), 0.03)
    box("Table", (0, 0, -0.5), (35, 30, 1), wood, 0)
    box("Paper", (0, 0, 0.015), (20, 14, 0.03), paper, 0)

    diameter = d["diameters"][1]
    radius = diameter / 2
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
    ink = material("Dark ink", (0.02, 0.06, 0.10), (120, 120, 120), 0.0)
    for mark, x in (("A", -2.2), ("B", 2.7)):
        _letter(mark, x, diameter + 0.04, ink)
    for x in (-half - bumper_length / 2, half + bumper_length / 2):
        for layer in range(d["layers"]):
            y = 1.9 + (layer - (d["layers"] - 1) / 2) * bumper_height
            size = (bumper_length, bumper_height - 0.02, bumper_width)
            box("Loose cardboard stop", (x, y, bumper_width / 2 + 0.03), size, card, 0.018)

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
