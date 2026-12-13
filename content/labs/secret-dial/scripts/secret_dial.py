"""Build two concentric alphabet discs for a fixed letter shift.

Purpose: Show the letter pairs on a paper cipher wheel.
Scope: Dimensions are in centimetres. The upper card rests freely on the lower card.
Usage: Run make model secret-dial or make render secret-dial.
Outputs: Provide two labelled discs, their measured fit and studio lighting.
Failure: Raise ValueError if card diameters, contact or letter alignment do not match the design.
Used by: The shared Blender studio for this lab. The visible scene shows the starting position so the two
    alphabets can be copied without revealing the results of the comparison. The fit check first aligns the
    letters at the requested offset, checks representative pairs and then restores the starting position.
"""

from math import cos, isclose, sin, tau
from string import ascii_uppercase

import bpy
from mathutils import Matrix
from studio import box, dimensions, light, material


def _disc(name, diameter, bottom, thickness, color, shift, ink):
    """Place equal angular letters at the edge of a paper disc."""
    radius = diameter / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=104, radius=radius, depth=thickness, location=(0, 0, bottom + thickness / 2)
    )
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(color)
    labels = {}
    for index, letter in enumerate(ascii_uppercase):
        angle = tau / 4 - (index - shift) * tau / len(ascii_uppercase)
        x, y = (radius - 0.8) * cos(angle), (radius - 0.8) * sin(angle)
        bpy.ops.object.text_add(location=(x, y, bottom + thickness + 0.001), rotation=(0, 0, angle - tau / 4))
        label = bpy.context.object
        label.name = f"{name} {letter}"
        label.data.body = letter
        label.data.size = 0.83
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.materials.append(ink)
        labels[letter] = label
    return disc, labels


def assemble() -> None:
    """Check disc contact and the +3 alignment across the wraparound."""
    d = dimensions()
    yellow = material("Golden card", (0.91, 0.60, 0.12), (18, 19, 20), 0.009)
    blue = material("Blue card", (0.09, 0.48, 0.60), (18, 19, 20), 0.009)
    ink = material("Indigo ink", (0.018, 0.028, 0.057), (19, 18, 19), 0.001)
    thickness = d["card_thickness"]
    outer, originals = _disc("Lower disc", d["outer_diameter"], 0, thickness, yellow, 0, ink)
    inner, secret = _disc("Upper disc", d["inner_diameter"], thickness, thickness, blue, d["shift"], ink)
    bpy.context.view_layer.update()
    rim = (outer.dimensions.x - inner.dimensions.x) / 2
    if (
        not all(
            isclose(disc.dimensions.x, d[key], abs_tol=0.00001)
            for disc, key in [(outer, "outer_diameter"), (inner, "inner_diameter")]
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
    reset = -d["shift"] * tau / len(ascii_uppercase)
    rotation = Matrix.Rotation(reset, 3, "Z")
    for label in secret.values():
        label.location = rotation @ label.location
        label.rotation_euler.z += reset
    backdrop = material("Slate desktop", (0.125, 0.145, 0.19), (9, 14, 14), 0.025)
    box("Table", (0, 0, -0.5), (125, 125, 1), backdrop, 0)
    light((-16, -10, 28), (0, 0, 0), 11500, 25)
    light((14, 14, 21), (0, 0, 0), 3100, 16)
