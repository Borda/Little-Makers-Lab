"""Construct the stair-light model on card and verify its two pinned switches.

Purpose: Give the publication an editable tabletop model with two switch strips on split pins and a circuit
    printed over a staircase.
Scope: Dimensions are in centimetres. The card parts model an ideal two-way circuit. They do not model real wiring or
    lamp behaviour. Each strip turns on its shared contact and bridges it with exactly one of two alternate
    contact marks.
Usage: Run make model stair-light or make render stair-light from the repository root.
Outputs: Populate the Blender scene, report pointer fit and check all four circuit states and all one-switch changes.
Failure: Raise ValueError when a strip misses the intended contact, touches the unselected contact, or the circuit
    states do not switch as intended.
Used by: Standalone, chapter and book publication rendering via tools/studio.py.
"""

from itertools import product
from math import cos, hypot, isclose, sin, tau

import bpy
from geometry import plan_stroke
from studio import box, dimensions, light, material


def _label(text: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Place a polarity or path label on the printed board."""
    curve = bpy.data.curves.new(f"Printed {text}", "FONT")
    curve.body = text
    curve.size = 1.2
    curve.align_x = "CENTER"
    curve.materials.append(ink)
    label = bpy.data.objects.new(f"Printed {text}", curve)
    bpy.context.scene.collection.objects.link(label)
    label.location = (x, y, z)


def _check_switches(
    commons: tuple[tuple[float, float], ...],
    contacts: tuple[tuple[tuple[float, float], ...], ...],
    pointer_width: float,
    dot_spacing: float,
) -> None:
    """Check that the two pointer poses fit and that their path opens or closes on a single change."""
    for common, choices in zip(commons, contacts, strict=True):
        for selected, other in (choices, choices[::-1]):
            dx, dy = selected[0] - common[0], selected[1] - common[1]
            if not isclose(hypot(dx, dy), dot_spacing, abs_tol=0.01):
                raise ValueError("The pointer dots must align with the common and selected contacts")
            # This perpendicular distance is a lower bound for clearance from the finite strip.
            clearance = abs(dx * (other[1] - common[1]) - dy * (other[0] - common[0])) / dot_spacing
            if clearance <= pointer_width / 2:
                raise ValueError("The strip must clear the unselected contact")
    paths = {}
    for left, right in product(range(2), repeat=2):
        selected_left, selected_right = contacts[0][left], contacts[1][right]
        paths[left, right] = any((selected_left, selected_right) == wire for wire in zip(*contacts, strict=True))
    for (left, right), closed in paths.items():
        if paths[1 - left, right] == closed or paths[left, 1 - right] == closed:
            raise ValueError("Either strip must reverse the state of the complete path")
    print(f"Checked both {dot_spacing:g} cm pointer paths per switch and all four states: {paths}")


def _pin_strips(
    d: dict,
    commons: tuple[tuple[float, float], ...],
    contacts: tuple[tuple[tuple[float, float], ...], ...],
    colours: tuple[bpy.types.Material, ...],
) -> None:
    """Pin each strip by its outer dot and leave it between both lines, so the opening shows no result."""
    yellow, kraft, ink, brass = colours
    length, strip_width, inset = d["pointer_length"], d["pointer_width"], d["point_inset"]
    paper, card, radius = d["paper_thickness"], d["card_thickness"], d["pin_head"] / 2
    reach = length - 2 * inset
    if radius >= strip_width / 2 or d["pin_leg"] >= d["common_inset"]:
        raise ValueError("The pin must stay within the strip and within the board")
    for (x, y), choices in zip(commons, contacts, strict=True):
        side = 1 if x < 0 else -1
        tip = (x + side * reach, y)
        nearest = min(hypot(tip[0] - cx, tip[1] - cy) for cx, cy in choices)
        if nearest <= strip_width / 2 + inset:
            raise ValueError("The parked strip must leave both lines free")
        middle = x + side * reach / 2
        box("Card of the switch strip", (middle, y, paper + card / 2), (length, strip_width, card), kraft, 0)
        box("Paper switch strip", (middle, y, 1.5 * paper + card), (length, strip_width, paper), yellow, 0)
        top = 2 * paper + card
        plan_stroke("Switch line", (x, y), tip, top + 0.006, ink)
        box("Switch end dot", (*tip, top + 0.006), (0.25, 0.25, 0.012), ink, 0.004)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=radius, location=(x, y, top))
        head = bpy.context.object
        head.name = "Split pin head"
        head.scale.z = 0.4
        head.data.materials.append(brass)
        for face in head.data.polygons:
            face.use_smooth = True
        box("Split pin legs", (x, y, -card - 0.02), (2 * d["pin_leg"], 0.3, 0.03), brass, 0)
    print(
        f"Parked strips end {nearest:.2f} cm from the nearest line; pin head {2 * radius:.2f} cm on a {strip_width} cm strip"
    )


def assemble() -> None:
    """Draw the printed contacts and paths and pin both strips halfway between the lines."""
    d = dimensions()
    width, height, thick = d["board_width"], d["board_height"], d["paper_thickness"]
    pivot_y = height / 2 - 4
    pivot_x = width / 2 - d["common_inset"]
    branch_x = pivot_x - d["branch_run"]
    rise = d["branch_rise"]
    commons = ((-pivot_x, pivot_y), (pivot_x, pivot_y))
    contacts = (
        ((-branch_x, pivot_y + rise), (-branch_x, pivot_y - rise)),
        ((branch_x, pivot_y + rise), (branch_x, pivot_y - rise)),
    )
    length, strip_width, inset = d["pointer_length"], d["pointer_width"], d["point_inset"]
    _check_switches(commons, contacts, strip_width, length - 2 * inset)

    paper = material("Cream paper", (0.96, 0.89, 0.71), (14, 17, 18), 0.006)
    yellow = material("Golden pointer", (0.98, 0.60, 0.11), (11, 12, 15), 0.003)
    ink = material("Black pencil", (0.024, 0.05, 0.08), (11, 12, 14), 0.003)
    blue = material("Blue line", (0.015, 0.25, 0.52), (11, 12, 14), 0.003)
    rust = material("Brown line", (0.55, 0.11, 0.052), (11, 12, 14), 0.003)
    table = material("Blue tabletop", (0.21, 0.45, 0.49), (13, 14, 16), 0.01)
    box("Table", (0, 0, -1 - d["card_thickness"] - 0.06), (120, 120, 2), table, 0.05)
    card = d["card_thickness"]
    kraft = material("Cardboard backing", (0.50, 0.31, 0.16), (36, 36, 10), 0.004)
    brass = material("Brass split pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.004)
    box("Card backing", (0, 0, -card / 2), (width, height, card), kraft, 0)
    box("Circuit board", (0, 0, thick / 2), (width, height, thick), paper, 0)
    stairs = material("Pale staircase", (0.88, 0.74, 0.47), (14, 17, 18), 0.006)
    foot, tread = pivot_y - rise - 0.6, 1.6
    for i in range(5):
        tall = 1.2 * (i + 1)
        box("Printed stair", (-4 + tread * (i + 0.5), foot + tall / 2, thick + 0.002), (tread, tall, 0.003), stairs, 0)
    z = thick + 0.006
    for (left, right), colour in zip(zip(*contacts, strict=True), (blue, rust), strict=True):
        plan_stroke("Traveller path", left, right, z, colour, 0.16)
        for x, y in (left, right):
            box("Alternate contact", (x, y, z), (0.31, 0.31, 0.012), colour, 0.004)
    _label("A", 0, pivot_y + rise - 1.15, z, blue)
    _label("B", 0, pivot_y - rise + 0.25, z, rust)
    y = -height / 2 + 2
    _label("−", -5.45, y + 0.45, z, ink)
    _label("+", -3.4, y + 0.45, z, ink)
    for x, dot_y in commons:
        plan_stroke("Outer return path", (x, dot_y), (x, y), z, ink)
        box("Shared contact", (x, dot_y, z), (0.31, 0.31, 0.012), ink, 0.004)
    for start, end in ((-pivot_x, -4.7), (-4.05, 1.2), (2.8, pivot_x)):
        plan_stroke("Return path", (start, y), (end, y), z, ink)
    for x, h in ((-4.7, 0.9), (-4.05, 1.7)):
        plan_stroke("Cell plate", (x, y - h / 2), (x, y + h / 2), z, ink)
    outline = [(2 + 0.8 * cos(tau * i / 16), y + 0.8 * sin(tau * i / 16)) for i in range(16)]
    for start, end in zip(outline, outline[1:] + outline[:1], strict=True):
        plan_stroke("Lamp symbol", start, end, z, ink)
    for sign in (-1, 1):
        plan_stroke("Lamp cross", (1.55, y - sign * 0.45), (2.45, y + sign * 0.45), z, ink)
    _pin_strips(d, commons, contacts, (yellow, kraft, ink, brass))
    light((-12, -9, 20), (0, 0, 0), 2400, 14)
    light((10, 10, 14), (0, 0, 0), 900, 12)
