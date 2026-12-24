"""Model the paper backpack and its counterweight as a tabletop lever.

Purpose: Check the lever contact and the full set of load positions before illustrating the comparison.
Scope: A round marker supports a 30 cm ruler that carries two equal paper strips. One block presses the pack end down.
    The foreground image shows the first load before the test, with the other blocks still on the table.
Usage: Run make model pack-balance or make render pack-balance at the repository root.
Outputs: Populate the shared studio with the measured lever, strips, blocks and work surface.
Failure: A load outside its strip, a lost table contact or an unclear block count stops generation.
Used by: The local Blender model workflow and the illustrated opening for the pack-balance lab.
"""

from math import atan, ceil, cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _counts(loads: list[float], stack: float, tilt: float, half: float, radius: float) -> list[int]:
    """Find the first block count that lifts each load, including the shift of tall stacks on the tilted ruler."""
    counts = []
    for load in loads:
        exact = load / stack
        count = ceil(exact)
        # The stack leans towards the marker as it grows, so its real lever arm is a little shorter.
        arm = stack - (count * half - radius) * tilt
        if min(count - exact, exact - (count - 1)) < 0.2 or count * arm <= load:
            raise ValueError("A load position gives an unclear block count")
        counts.append(count)
    return counts


def assemble() -> None:
    """Check all measured load locations and show the first one before the stack is built."""
    d = dimensions()
    length, width, thickness = d["lever"]
    radius, marker_length, cap = d["pivot_radius"], d["pivot_length"], d["pivot_cap"]
    strip_length, strip_width = d["strip"]
    side, positions, stack = d["load_size"], d["load_positions"], d["counterweight_position"]
    if not width < d["pivot_clear"] < marker_length - cap or not strip_length < length / 2:
        raise ValueError("The ruler needs a clear marker barrel and room for both strips")
    if strip_width > width or side > strip_width:
        raise ValueError("The strips must fit the ruler and carry a whole block")
    if any(not side / 2 <= p <= strip_length - side / 2 for p in [*positions, stack, d["far_stack_position"]]):
        raise ValueError("A load position leaves its strip")
    tilt = 2 * atan(radius / (length / 2))
    counts = _counts(positions, stack, tilt, side / 2, radius)
    _counts([positions[-1]], d["far_stack_position"], tilt, side / 2, radius)
    _counts([2 * positions[0]], stack, tilt, side / 2, radius)

    yellow = material("Yellow ruler", (0.86, 0.58, 0.07), (0.2, 25, 30), 0.006)
    ink = material("Dark marks", (0.05, 0.06, 0.09), (25, 25, 25), 0.002)
    green = material("Green marker barrel", (0.07, 0.34, 0.16), (12, 0.4, 9), 0.003)
    dark = material("Marker cap", (0.025, 0.17, 0.08), (12, 0.4, 9), 0.003)
    paper = material("White paper", (0.9, 0.89, 0.85), (20, 20, 20), 0.003)
    blue = material("Drawn backpack", (0.22, 0.5, 0.8), (20, 20, 20), 0.003)
    navy = material("Backpack outline", (0.03, 0.12, 0.33), (20, 20, 20), 0.003)
    tape = material("Paper tape", (0.86, 0.72, 0.42), (20, 20, 20), 0.004)
    orange = material("Orange wooden block", (0.88, 0.25, 0.04), (12, 3, 12), 0.008)
    teal = material("Teal wooden block", (0.1, 0.5, 0.45), (12, 3, 12), 0.008)

    for name, start, end, finish in (
        ("Marker barrel", -marker_length / 2, marker_length / 2 - cap, green),
        ("Marker cap", marker_length / 2 - cap, marker_length / 2, dark),
    ):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=radius,
            depth=end - start,
            location=(0, (start + end) / 2, radius),
            rotation=(pi / 2, 0, 0),
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(finish)
    for y in (-marker_length / 2 + 0.8, marker_length / 2 - 0.8):
        box("Tape over marker", (0, y, 2 * radius + 0.02), (radius, 1.2, 0.03), tape, 0.01)
        for s in (-1, 1):
            slope = box("Tape slope", (s * 1.02, y, 0.76), (1.7, 1.2, 0.03), tape, 0.01)
            slope.rotation_euler[1] = s * 1.14
            box("Tape on table", (s * 2.1, y, 0.02), (1.6, 1.2, 0.03), tape, 0.01)

    bpy.ops.object.empty_add(location=(radius * sin(tilt), 0, radius * (1 + cos(tilt))))
    lever = bpy.context.object
    ruler = box("30 cm ruler", (0, 0, thickness / 2), (length, width, thickness), yellow, 0.045)
    front = -width / 2 + 0.05 + strip_width / 2
    level = thickness + 0.01
    parts = [ruler]
    for n in range(1, int(length)):
        tall = 0.45 if n % 5 == 0 else 0.3
        parts.append(
            box("Ruler tick", (n - length / 2, width / 2 - tall / 2, thickness), (0.05, tall, 0.012), ink, 0.001)
        )
    for s in (-1, 1):
        parts.append(
            box("Paper strip", (s * strip_length / 2, front, level), (strip_length, strip_width, 0.02), paper, 0.002)
        )
        parts.append(box("Strip tape", (s * strip_length, front, level + 0.04), (2, 2, 0.02), tape, 0.002))
    for x, y, long, wide, up, finish in (
        (4.65, 0, 8.6, 2.4, 0.015, navy),
        (4.65, 0, 8.4, 2.2, 0.02, blue),
        (9.95, -0.375, 2, 1.65, 0.015, navy),
        (9.95, -0.375, 1.8, 1.45, 0.02, blue),
        (5.2, 0.7, 0.1, 0.9, 0.025, navy),
        (7.05, 0.25, 3.75, 0.1, 0.025, navy),
    ):
        parts.append(box("Backpack drawing", (x, front + y, level + up), (long, wide, 0.01), finish, 0.001))
    for x in (*positions, -stack):
        parts.append(box("Distance mark", (x, front, level + 0.035), (0.11, strip_width, 0.01), ink, 0.001))
    parts.append(box("Backpack load", (positions[0], front, level + 0.04 + side / 2), (side, side, side), orange, 0.08))
    for part in parts:
        part.parent = lever
    lever.rotation_euler[1] = tilt
    bpy.context.view_layer.update()
    low = min((ruler.matrix_world @ Vector(corner)).z for corner in ruler.bound_box)
    if not isclose(low, 0, abs_tol=0.01):
        raise ValueError("The pack end does not rest on the table")
    high = max((ruler.matrix_world @ Vector((-length / 2, 0, -thickness / 2))).z, 0)

    for x, y in ((-14, -6.9), (-11, -6.6), (-7.6, -7.2), (-4.4, -6.4), (6.4, -6.8)):
        box("Block for the stack", (x, y, side / 2), (side, side, side), teal, 0.08)
    worktop = material("Pale clay worktop", (0.71, 0.62, 0.47), (15, 15, 10), 0.007)
    box("Worktop", (0, 0, -0.75), (120, 110, 1.5), worktop, 0.12)
    light((-20, -13, 31), (0, 0, 2), 9600, 22)
    light((19, 12, 28), (0, 0, 2), 4900, 22)
    print(f"Loads {positions} cm, stack {stack:g} cm, first lift at {counts} blocks, raised end {high:.2f} cm")
