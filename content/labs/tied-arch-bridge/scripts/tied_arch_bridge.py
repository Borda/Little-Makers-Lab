"""Check the nominal construction of the folded tied-arch model.

Purpose: Build the arch folded from one card strip, its inward feet and the string tie used in the two-setting test.
Scope: Dimensions are in centimetres. The card profile uses ideal sharp folds. The checks cover the fold
    marks, the room for the feet to slide, the clear path of the string and the seat of the block.
    Sliding friction, crease stiffness, sideways sway, tape grip and the load that produces a visible
    change require a physical trial.
Usage: Run make model tied-arch-bridge or make render tied-arch-bridge from the repository root.
Outputs: Populate the Blender scene and report fold marks, the nominal crown rise, sliding travel and string grip.
Failure: Raise ValueError when the panels, feet or tie do not fit their stated starting positions.
Used by: The shared Blender studio for the lab's opening and model checks.
"""

from math import hypot, pi, sqrt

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
    strip = bpy.data.objects.new("Arch with inward feet", mesh)
    bpy.context.collection.objects.link(strip)
    strip.data.materials.append(card)
    solid = strip.modifiers.new("Card thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0


def assemble() -> None:
    """Check that the folded arch stands on both inward feet at the starting marks."""
    d = dimensions()
    crown, slope, tab = d["crown"], d["sloped_panel"], d["tab"]
    half, width, thickness, block = d["initial_gap"] / 2, d["width"], d["card_thickness"], d["block"]
    run = half - crown / 2
    if not 0 < run < slope:
        raise ValueError("The starting gap must leave a rising arch")
    travel = crown + 2 * slope - 2 * half
    if travel < 2:
        raise ValueError("The feet need at least 2 cm of sliding travel for a readable result")
    if 2 * block > min(crown, width):
        raise ValueError("Four blocks must fit side by side on the deck")

    rise = sqrt(slope**2 - run**2)
    board = 0.6
    height = board + thickness / 2
    profile = [
        (-half + tab, height),
        (-half, height),
        (-crown / 2, height + rise),
        (crown / 2, height + rise),
        (half, height),
        (half - tab, height),
    ]
    pieces = (tab, slope, crown, slope, tab)
    for (x1, z1), (x2, z2), length in zip(profile[:-1], profile[1:], pieces, strict=True):
        check_length("Fold-to-fold span", hypot(x2 - x1, z2 - z1), length)

    # Each string end lies on the upper face of a foot, inside the arch, so the string never crosses the card.
    grip = d["tie_cut"] / 2 - (half - tab)
    if not 2 <= grip < tab:
        raise ValueError("Each string end needs at least 2 cm on its foot and must stop before the outer fold")
    tie_radius = 0.08
    tie_height = height + thickness / 2 + tie_radius
    clearance = (half - d["tie_cut"] / 2) * rise / run - (tie_height + tie_radius - height)
    if clearance <= 0:
        raise ValueError("The string ends must stay clear of the sloping sides")
    marks = (tab, tab + slope, tab + slope + crown, tab + 2 * slope + crown)
    print("Fold marks: " + ", ".join(f"{mark:g}" for mark in marks) + f" cm on a {sum(pieces):g} cm strip")
    print(f"Crown rise {rise:.2f} cm. Starting gap {2 * half:g} cm. Sliding travel {travel:g} cm")
    print(f"String grip {grip:g} cm per foot. Clearance under the side {clearance:.2f} cm")

    card = material("Cereal-box card", (0.68, 0.42, 0.22), (14, 24, 21), 0.005)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    red = material("Red cotton string", (0.55, 0.05, 0.03), (30, 30, 30), 0.015)
    blue = material("Blue painted wood block", (0.05, 0.28, 0.62), (6, 20, 20), 0.004)
    wood = material("Smooth craft board", (0.65, 0.68, 0.62), (0.5, 23, 22), 0.003)
    table = material("Pale wooden table", (0.71, 0.63, 0.48), (0.5, 14, 14), 0.005)
    box("Table", (0, 0, -0.5), (80, 80, 1), table, 0)
    box("Smooth board", (0, 0, board / 2), (30, 18, board), wood, 0.1)
    _folded_strip(profile, width, thickness, card)
    for sign in (-1, 1):
        x = sign * (half - tab + 0.75)
        box("Tape over string", (x, 0, tie_height + tie_radius), (1.5, 2, 0.03), tape, 0.012)
        box("Starting mark tape", (sign * half, -width / 2 - 1.7, board + 0.015), (1.3, 2, 0.03), tape, 0.012)
        box("Starting mark line", (sign * half, -width / 2 - 1.7, board + 0.035), (0.08, 2, 0.01), blue, 0)

    tie = smooth_cylinder("Tie", (0, 0, tie_height), tie_radius, d["tie_cut"], red, sides=32)
    tie.rotation_euler[1] = pi / 2
    box("Light block", (0, 0, height + rise + thickness / 2 + block / 2), (block,) * 3, blue, 0.1)
    light((-12, -16, 25), (0, 0, 2), 2400, 14)
    light((15, 15, 20), (0, 0, 2), 1100, 12)
