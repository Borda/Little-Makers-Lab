"""Check the nominal construction of the folded tied-arch model.

Purpose: Build the paper arch, loose sliding feet and string tie used in the two-setting test.
Scope: Dimensions are in centimetres. The card profile uses ideal sharp folds. An unloaded fold
    pattern and an illustrative change of span check that the pieces have room to move.
    Actual sliding friction, tape grip and the load that produces a visible change require a physical trial.
Usage: Run make model tied-arch-bridge or make render tied-arch-bridge from the repository root.
Outputs: Populate the Blender scene and report fold marks, the nominal crown rise and string grip.
Failure: Raise ValueError when the panels, feet or tie do not fit their stated starting positions.
Used by: The shared Blender studio for the lab's opening and model checks.
"""

from math import hypot, sqrt

import bpy
from geometry import check_length, smooth_cylinder
from studio import box, dimensions, light, material


def _folded_strip(profile, width, thickness, card):
    """Make a continuous strip mesh by joining the fold edges across its width."""
    vertices = [(x, y, z) for x, z in profile for y in (-width / 2, width / 2)]
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Folded card strip")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new("Arch with outward tabs", mesh)
    bpy.context.collection.objects.link(strip)
    strip.data.materials.append(card)
    solid = strip.modifiers.new("Card thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 1


def assemble() -> None:
    """Check that the folded arch reaches both free feet at the selected span."""
    d = dimensions()
    crown, slope, tab = d["crown"], d["sloped_panel"], d["tab"]
    half, pad = d["initial_gap"] / 2, d["pad_length"]
    width, thickness = d["width"], d["card_thickness"]
    if not 0 < (half - crown / 2) < slope or not 0 < tab < pad:
        raise ValueError("The feet must receive the tabs and leave enough span for a rising arch")

    rise = sqrt(slope**2 - (half - crown / 2) ** 2)
    height = 0.6 + thickness
    profile = [
        (-half - tab, height),
        (-half, height),
        (-crown / 2, height + rise),
        (crown / 2, height + rise),
        (half, height),
        (half + tab, height),
    ]
    pieces = (tab, slope, crown, slope, tab)
    for (x1, z1), (x2, z2), length in zip(profile[:-1], profile[1:], pieces, strict=True):
        check_length("Fold-to-fold span", hypot(x2 - x1, z2 - z1), length)

    tail = (d["tie_cut"] - 2 * half) / 2
    if not tab < tail < pad:
        raise ValueError("Both string tails need to reach beyond the tab without leaving the foot")
    if 2 * (half + pad) >= 30 or half + 0.2 >= crown / 2 + slope:
        raise ValueError("The two pads must have some sliding travel before the panels are flat")
    print(f"Fold marks: {tab:g}, {tab + slope:g}, {tab + slope + crown:g}, {sum(pieces) - tab:g} cm")
    print(f"Crown rise {rise:.2f} cm. Initial gap {2 * half:g} cm. Tie tail {tail:g} cm per foot")

    card = material("Cereal-box card", (0.68, 0.42, 0.22), (14, 24, 21), 0.005)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    teal = material("Blue cotton tie", (0.02, 0.19, 0.36), (30, 30, 30), 0.015)
    wood = material("Smooth craft board", (0.65, 0.68, 0.62), (0.5, 23, 22), 0.003)
    table = material("Pale wooden table", (0.71, 0.63, 0.48), (0.5, 14, 14), 0.005)
    box("Table", (0, 0, -0.5), (80, 80, 1), table, 0)
    box("Smooth board", (0, 0, 0.3), (30, 15, 0.6), wood, 0.1)
    _folded_strip(profile, width, thickness, card)
    for sign in (-1, 1):
        box("Card foot", (sign * (half + pad / 2), 0, height - thickness / 2), (pad, width, thickness), card, 0.015)
        box("Starting mark", (sign * half, -4.5, 0.605), (0.045, 3, 0.01), teal, 0)
        box("Tape over tie", (sign * (half + tail - 0.35), 0, height + 0.085), (0.7, 1.8, 0.035), tape, 0.012)

    tie = smooth_cylinder("Tie", (0, 0, height + 0.07), 0.06, d["tie_cut"], teal, sides=32)
    tie.rotation_euler[1] = 1.57079632679
    box("Light block", (0, 0, height + rise + thickness + 1), (2, 2, 2), teal, 0.1)
    light((-12, -16, 25), (0, 0, 2), 2400, 14)
    light((15, 15, 20), (0, 0, 2), 1100, 12)
