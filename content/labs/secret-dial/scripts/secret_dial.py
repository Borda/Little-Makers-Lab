"""Build two pinned alphabet discs for a fixed letter shift.

Purpose: Show the letter pairs on a card cipher wheel that turns around a split pin.
Scope: Dimensions are in centimetres. The small disc carries a paper circle and one card tab folded upright.
    Friction, wear of the holes and the feel of the turn need a real build.
Usage: Run make model secret-dial or make render secret-dial.
Outputs: Provide two labelled discs, their pin, the measured fit and studio lighting.
Failure: Raise ValueError if card diameters, contact, pin, tab or letter alignment do not match the design.
Used by: The shared Blender studio for this lab. The visible scene shows the starting position so the two
    alphabets can be copied without revealing the results of the comparison. The fit check first aligns the
    letters at the requested offset, checks representative pairs and then restores the starting position.
"""

from math import cos, isclose, pi, sin, tau
from string import ascii_uppercase

import bpy
from mathutils import Matrix
from studio import box, dimensions, light, material

PITCH = tau / len(ascii_uppercase)
#: The tab stands at the left fold end, halfway between the lines of T and U.
TAB_PLACE = 19.5
LETTER_SIZE = 0.83
LETTER_INSET = 0.8
LINE_OUTSIDE = 0.6
LINE_INSIDE = 0.35
LINE_WIDTH = 0.06


def _angle(place):
    """Return the direction of a place counted clockwise from the top line."""
    return tau / 4 - place * PITCH


def _round(name, radius, bottom, thickness, finish):
    """Add one flat round part."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=208, radius=radius, depth=thickness, location=(0, 0, bottom + thickness / 2)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    return part


def _letters(name, radius, top, shift, ink):
    """Place equal angular letters at the edge of a disc."""
    labels = {}
    for index, letter in enumerate(ascii_uppercase):
        angle = _angle(index - shift)
        place = radius - LETTER_INSET
        bpy.ops.object.text_add(
            location=(place * cos(angle), place * sin(angle), top + 0.001), rotation=(0, 0, angle - tau / 4)
        )
        label = bpy.context.object
        label.name = f"{name} {letter}"
        label.data.body = letter
        label.data.size = LETTER_SIZE
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.materials.append(ink)
        labels[letter] = label
    return labels


def _lines(name, start, end, top, shift, ink):
    """Draw one half of the 26 lines that cross the edge of the small disc."""
    marks = []
    for index in range(len(ascii_uppercase)):
        angle = _angle(index - shift)
        middle = (start + end) / 2
        mark = box(
            f"{name} line {index + 1}",
            (middle * cos(angle), middle * sin(angle), top + 0.001),
            (end - start, LINE_WIDTH, 0.002),
            ink,
            0,
        )
        mark.rotation_euler.z = angle
        marks.append(mark)
    return marks


def _tab(d, bottom, shift, card):
    """Stand the folded tab on the edge of the small disc, clear of every line and letter."""
    radius, thickness = d["inner_diameter"] / 2, d["card_thickness"]
    angle = _angle(TAB_PLACE - shift)
    middle = radius + thickness / 2
    tab = box(
        "Card tab",
        (middle * cos(angle), middle * sin(angle), bottom + d["tab_length"] / 2),
        (thickness, d["tab_width"], d["tab_length"]),
        card,
        0,
    )
    tab.rotation_euler.z = angle
    line_gap = radius * sin(PITCH / 2) - LINE_WIDTH / 2 - d["tab_width"] / 2
    letter_gap = d["outer_diameter"] / 2 - LETTER_INSET - LETTER_SIZE / 2 - radius - thickness
    if line_gap < 0.1 or letter_gap < 0.5:
        raise ValueError("The folded tab must stand between two lines and clear of the outer letters")
    if radius + d["tab_length"] >= d["outer_diameter"] / 2:
        raise ValueError("The flat tab must stay inside the big disc")
    print(f"Tab: {line_gap:.2f} cm to the nearest line, {letter_gap:.2f} cm to the outer letters.")
    return tab


def _pin(d, stack):
    """Pin the discs through their middles and tape both open legs underneath."""
    stem, hole, head = d["pin_radius"], d["hole_radius"], d["head_radius"]
    leg = d["pin_length"] - stack
    if not 0 < stem < hole < head or not head < leg < min(d["tape_length"], d["inner_diameter"]) / 2:
        raise ValueError("Allow a turning gap, a head wider than the hole and tape beyond both legs")
    # A hole beside the middle moves the small rim by at most twice the error, over half a turn.
    drift = 2 * d["centre_error"]
    at_shift = drift * sin(d["shift"] * PITCH / 2)
    half_gap = d["inner_diameter"] / 2 * PITCH / 2
    if drift >= half_gap:
        raise ValueError("A hole this far from the middle would point between two letters")
    brass = material("Brass split pin", (0.95, 0.48, 0.045), (9, 9, 9), 0.002, 0.24)
    tape = material("Paper tape", (1, 0.82, 0.35), (20, 20, 20), 0.003)
    _round("Pin shank", stem, 0, stack, brass)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=head, location=(0, 0, stack + 0.09))
    cap = bpy.context.object
    cap.name = "Pin head"
    cap.scale.z = 0.09 / head
    cap.data.materials.append(brass)
    bpy.ops.object.shade_smooth()
    for side in (-1, 1):
        box("Pin leg", (side * leg / 2, 0, -0.015), (leg, 2 * stem, 0.03), brass, 0)
    box("Tape under the legs", (0, 0, -0.035), (d["tape_length"], 1.5, 0.01), tape, 0)
    print(
        f"Pin: stack {stack:g} cm, play {hole - stem:.2f} cm, legs {leg:.2f} cm under {d['tape_length']:g} cm of tape. "
        f"Hole {d['centre_error']:g} cm off: lines miss by {at_shift:.2f} cm at the test shift, {drift:.2f} cm at most, "
        f"half a gap is {half_gap:.2f} cm."
    )


def assemble() -> None:
    """Check disc contact, the pin, the tab and the +3 alignment across the wraparound."""
    d = dimensions()
    card = material("Kraft cereal card", (0.62, 0.43, 0.24), (18, 19, 20), 0.009)
    blue = material("Blue paper", (0.16, 0.50, 0.66), (18, 19, 20), 0.006)
    ink = material("Indigo ink", (0.018, 0.028, 0.057), (19, 18, 19), 0.001)
    crease = material("Paper crease", (0.09, 0.34, 0.47), (18, 19, 20), 0.002)
    thickness, shift = d["card_thickness"], d["shift"]
    big, small = d["outer_diameter"] / 2, d["inner_diameter"] / 2
    stack = 2 * thickness + d["paper_thickness"]
    outer = _round("Lower disc", big, 0, thickness, card)
    inner = _round("Upper disc", small, thickness, thickness, card)
    paper = _round("Paper circle", small, 2 * thickness, d["paper_thickness"], blue)
    originals = _letters("Lower disc", big, thickness, 0, ink)
    secret = _letters("Upper disc", small, stack, shift, ink)
    _lines("Lower disc", small, small + LINE_OUTSIDE, thickness, 0, ink)
    turning = [*secret.values(), *_lines("Upper disc", small - LINE_INSIDE, small, stack, shift, ink)]
    for turn in (0, tau / 4):
        fold = box("Fold", (0, 0, stack + 0.0005), (2 * small - 0.02, 0.03, 0.001), crease, 0)
        fold.rotation_euler.z = turn + shift * PITCH
        turning.append(fold)
    turning.append(_tab(d, thickness, shift, card))
    _pin(d, stack)
    bpy.context.view_layer.update()
    rim = (outer.dimensions.x - inner.dimensions.x) / 2
    if (
        not all(
            isclose(disc.dimensions.x, d[key], abs_tol=0.00001)
            for disc, key in [(outer, "outer_diameter"), (inner, "inner_diameter"), (paper, "inner_diameter")]
        )
        or rim <= 1.4
        or not isclose(
            inner.location.z - inner.dimensions.z / 2, outer.location.z + outer.dimensions.z / 2, abs_tol=0.00001
        )
    ):
        raise ValueError("Both discs must meet flat and leave space to read the outer rim.")
    pairs = {"A": "D", "W": "Z", "X": "A", "Z": "C"}
    for plain, coded in pairs.items():
        a = originals[plain].location.xy.normalized()
        b = secret[coded].location.xy.normalized()
        if (a - b).length > 0.00001:
            raise ValueError(f"{plain} must meet {coded} on the same radial line")
    print(f"Discs {outer.dimensions.x:g}/{inner.dimensions.x:g} cm; clear rim {rim:g} cm; pairs {pairs}.")
    # Show the zero-shift starting position after checking the test setting.
    reset = -shift * PITCH
    rotation = Matrix.Rotation(reset, 3, "Z")
    for part in turning:
        part.location = rotation @ part.location
        part.rotation_euler.z += reset
    if not isclose(abs(turning[-1].rotation_euler.z) % tau, pi, abs_tol=0.00001):
        raise ValueError("The tab must start at the left end of the fold")
    backdrop = material("Slate desktop", (0.125, 0.145, 0.19), (9, 14, 14), 0.025)
    box("Table", (0, 0, -0.545), (125, 125, 1), backdrop, 0)
    light((-16, -10, 28), (0, 0, 0), 11500, 25)
    light((14, 14, 21), (0, 0, 0), 3100, 16)
