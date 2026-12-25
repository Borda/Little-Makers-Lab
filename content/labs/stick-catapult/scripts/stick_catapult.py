"""Check the bent-stick catapult with its stack of sticks on both marks.

Purpose: Check the rest pose, the press, the clearances and the band that holds the cap.
Scope: Dimensions are centimetres. Straight sticks define the rest pose. A beam
estimate for birch gives the press, the bending strain and the stored energy.
It does not predict the direction, the speed or the length of a flight.
Usage: Run make model stick-catapult or make render stick-catapult in the repository root.
Outputs: Add the catapult on mark A, its floor tape, the zero line, a tape measure and the pom-pom.
Failure: Raise ValueError if parts collide, the finger has no room or the stick bends too far.
Used by: The shared Blender studio for this lab's fit check and illustrated opening.
"""

from math import atan2, cos, degrees, hypot, sin

import bpy
from geometry import cardboard_ring, flat_disc, mesh_object
from studio import box, dimensions, light, material

BIRCH_MODULUS = 1.2e6  # N/cm2, a usual textbook value for bending along the grain
STRAIN_LIMIT = 0.006
WALL = 0.12  # cm, the wall and the floor of a bottle cap


def rest_tilt(d: dict, mark: float) -> float:
    """Return the tilt of the upper stick, which lifts off at the tie and lies on the near edge of the stack."""
    return atan2(d["stack"] * d["stick"][2], mark - d["tie"])


def check_mark(d: dict, mark: float) -> None:
    """Check one position of the stack and print the pose with a beam estimate of the press."""
    length, width, thick = d["stick"]
    rise = d["stack"] * thick
    far_edge = mark + width
    cap_start = length - d["cap_gap"] - d["cap"][0]
    if mark - d["tie"] < 1 or far_edge > cap_start:
        raise ValueError("The stack must fit between the tie and the bottle cap")
    tilt = rest_tilt(d, mark)
    gap = rise * (length - d["tie"]) / (mark - d["tie"])
    # The upper stick is held at the tie, propped by the far edge of the stack and pressed at its tip.
    held, free = far_edge - d["tie"], length - far_edge
    drop = rise * (length - d["tie"]) / held
    stiffness = 3 * BIRCH_MODULUS * width * thick**3 / 12 / (free**2 * (held + free))
    strain = 3 * drop * (thick / 2) / (free * (held + free))
    if strain > STRAIN_LIMIT:
        raise ValueError("Pressing the stick down would bend it too far")
    print(
        f"Stack at {mark:g} cm: tilt {degrees(tilt):.1f} degrees, tip gap {gap:.1f} cm, press about "
        f"{stiffness * drop:.1f} N, strain {100 * strain:.2f} %, stored energy about "
        f"{5 * stiffness * drop**2:.0f} mJ (no flight prediction)"
    )


def check_strap(d: dict) -> None:
    """Check that the two holes clear the stick and the cap wall and that the small band is stretched but fits."""
    across, along, hole = d["holes"]
    flat, thick = d["strap"]
    inner = d["cap"][0] / 2 - WALL
    if across + hole / 2 - d["stick"][1] / 2 < 2 * thick - 1e-9:
        raise ValueError("Both strands of the band must pass between the stick and the outer edge of the hole")
    if hypot(across, along) + hole / 2 > inner:
        raise ValueError("The holes must lie inside the wall of the cap")
    around = 2 * (d["stick"][1] + d["stick"][2]) + 2 * (across - d["stick"][1] / 2)
    path = 2 * 2 * hypot(across, along) + 4 * WALL + 2 * around
    stretch = path / (2 * flat) - 1
    if not 0.15 <= stretch <= 1:
        raise ValueError("The small band must be stretched by 15 to 100 % in place")
    print(
        f"Cap band: two holes {2 * hypot(across, along):.1f} cm apart, supports {2 * along:g} cm apart under the cap, "
        f"path {path:.1f} cm, a band {flat:g} cm flat is stretched by {100 * stretch:.0f} % (desk estimate of the hold)"
    )


def add_catapult(d: dict, mark: float) -> None:
    """Lay the tied pair over the stack with its tied end on the zero line."""
    length, width, thick = d["stick"]
    rise, tie, tilt = d["stack"] * thick, d["tie"], rest_tilt(d, mark)
    wood = material("Birch sticks", (0.84, 0.59, 0.32), (3, 10, 11), 0.01)
    red = material("Rubber bands", (0.80, 0.10, 0.07), (8, 8, 8), 0.01)
    tape = material("Yellow tape", (0.95, 0.75, 0.20), (8, 8, 8), 0.006)
    ink = material("Dark ink", (0.03, 0.07, 0.12), (8, 8, 8), 0)
    blue = material("Blue plastic", (0.10, 0.42, 0.78), (8, 8, 8), 0)

    def spot(along: float, above: float) -> tuple[float, float, float]:
        """Place a point by its distance from the tied end and its height over the lower face of the upper stick."""
        away = along - tie
        return (-(tie + away * cos(tilt) - above * sin(tilt)), 0, thick + away * sin(tilt) + above * cos(tilt))

    def lean(part: bpy.types.Object) -> None:
        part.rotation_euler.y = tilt

    box("Lower stick", (-length / 2, 0, thick / 2), (length, width, thick - 0.01), wood, 0.05)
    lean(box("Upper stick", spot((tie + length) / 2, thick / 2), (length - tie, width, thick - 0.01), wood, 0.05))
    box("Tied end", (-tie / 2 - 0.1, 0, 1.5 * thick), (tie + 0.2, width, thick - 0.01), wood, 0.05)
    box("Tie band", (-tie, 0, thick), (0.5, width + 0.16, 2 * thick + 0.16), red, 0.05)
    middle = -(mark + width / 2)
    for i in range(d["stack"]):
        box("Stack stick", (middle, 0, (i + 1.5) * thick), (width, length, thick - 0.01), wood, 0.05)
    for side in (-1, 1):
        band = (width + 0.14, 0.35, rise + 0.14)
        box("Stack band", (middle, side * (length / 2 - 3), thick + rise / 2), band, red, 0.05)
        y = side * (length / 2 - 1)
        top = thick + rise + 0.03
        points = [(middle - 3, 0.02), (middle - width / 2 - 0.2, 0.02), (middle - width / 2, top)]
        points += [(middle + width / 2, top), (middle + width / 2 + 0.2, 0.02), (middle + 3, 0.02)]
        vertices = [(x, y + edge, z) for edge in (-0.6, 0.6) for x, z in points]
        mesh_object("Floor tape", vertices, [(i, i + 1, i + 7, i + 6) for i in range(5)], tape)
    box("Floor tape at zero", (-0.45, 0, 2 * thick + 0.02), (1.1, 1.9, 0.03), tape, 0)
    for side in (-1, 1):
        box("Floor tape at zero", (-0.45, side * 2.2, 0.03), (1.1, 2.6, 0.03), tape, 0)
    for line in d["marks"]:
        lean(box("Pen mark", spot(line, thick + 0.006), (0.12, width - 0.1, 0.012), ink, 0))

    across, tall = d["cap"]
    centre = length - d["cap_gap"] - across / 2
    band = d["strap"][1]
    seat = thick + band  # The cap rests on one strand of each loop.
    ring = cardboard_ring("Bottle cap", (0, 0, 0), across / 2, WALL, tall, blue)
    ring.rotation_euler.y = tilt
    ring.location = spot(centre, seat)
    lean(flat_disc("Bottle cap floor", spot(centre, seat + 0.06), across / 2 - 0.05, 0.1, blue))
    lean(box("Pen mark", spot(length - d["cap_gap"], thick + 0.006), (0.12, width - 0.1, 0.012), ink, 0))
    out, off, _ = d["holes"]
    strap = box("Cap band", spot(centre, seat + WALL + band / 2), (0.3, 2 * hypot(out, off), band), red, 0.05)
    strap.rotation_euler = (0, tilt, atan2(off, out))
    for side in (-1, 1):
        along = centre + side * off
        for above in (thick + band / 2, -band / 2):
            lean(box("Cap band", spot(along, above), (0.3, width + 2 * band, band), red, 0.05))
        for edge in (-1, 1):
            x, _, z = spot(along, thick / 2)
            lean(box("Cap band", (x, edge * (width + band) / 2, z), (0.3, band, thick + 2 * band), red, 0.05))
    wool = material("Soft pom-pom", (0.83, 0.13, 0.09), (39, 38, 40), 0.075)
    radius = d["pom"] / 2
    bpy.ops.mesh.primitive_ico_sphere_add(
        subdivisions=5, radius=radius, location=spot(centre, seat + WALL + band + radius)
    )
    bpy.context.object.name = "Pom-pom"
    bpy.context.object.data.materials.append(wool)


def assemble() -> None:
    """Check both marks and stage the catapult on mark A at the start of the lane."""
    d = dimensions()
    if d["cap"][0] - 0.24 <= d["pom"] or d["cap_gap"] < 1.5:
        raise ValueError("The pom-pom must lie loosely in the cap and a finger needs room at the tip")
    check_strap(d)
    for mark in d["marks"]:
        check_mark(d, mark)
    add_catapult(d, d["marks"][0])
    floor = material("Wooden floor", (0.60, 0.42, 0.26), (3, 10, 12), 0.01)
    box("Floor", (5, 0, -0.5), (150, 120, 1), floor, 0)
    line = material("White tape", (0.93, 0.94, 0.92), (8, 8, 8), 0.004)
    box("Zero line", (0.9, 0, 0.015), (0.9, 22, 0.02), line, 0)
    yellow = material("Yellow tape measure", (0.96, 0.78, 0.15), (8, 8, 8), 0)
    ink = material("Scale ink", (0.03, 0.07, 0.12), (8, 8, 8), 0)
    box("Tape measure", (35, -8, 0.03), (70, 1.8, 0.04), yellow, 0)
    for i in range(70):
        tall = 1.1 if i % 10 == 0 else 0.5
        box("Scale tick", (i + 0.05, -8.9 + tall / 2, 0.055), (0.07, tall, 0.01), ink, 0)
    for position, power in [((-22, -26, 34), 5200), ((26, 14, 32), 4200)]:
        light(position, (0, 0, 1), power, 22)
