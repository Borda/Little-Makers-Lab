"""Stage the three tape samples against the white display.

Purpose: Check the dimensions for moving three separate patches behind one lens.
Scope: Draw the nominal tabletop setup in centimetres, without predicting its hues.
Usage: Run make model colours-in-clear-tape or make render colours-in-clear-tape.
Outputs: Draw a clear film strip with stacked tape on the white LCD.
Failure: Raise ValueError if any of the patches cannot be read with one lens.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import hypot, pi

import bpy
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the numbered patches remain separate and coverable by one lens."""
    d = dimensions()
    fw, fh, ft = (d[f"film_{axis}"] for axis in ("width", "height", "thickness"))
    tw, th, tt = (d[f"tape_{axis}"] for axis in ("width", "height", "thickness"))
    sw, sh, lw, lh = (d[key] for key in ("screen_width", "screen_height", "lens_width", "lens_height"))
    pitch, gap = d["patch_pitch"], d["view_gap"]
    if not (tw < pitch and 2 * pitch + tw < fw and th < fh and hypot(tw, th) < min(lw, lh) and hypot(fw, fh) < sh < sw):
        raise ValueError("Each tape patch must fit behind the lens and within the screen.")
    print(f"Patch centres {pitch:g} cm apart; whole patch diagonal {hypot(tw, th):.2f} cm; stacks 0, 1 and 3.")

    teal = material("Dusty teal table", (0.075, 0.18, 0.22), (12, 12, 15), 0.007)
    screen = material("White display face", (0.88, 0.89, 0.91), (9, 9, 9), 0)
    frame = material("Dark display chassis", (0.042, 0.071, 0.088), (12, 12, 12), 0.002)
    lens = bpy.data.materials.new("Tinted sunglass lens")
    lens.use_nodes = True
    liquid(lens, (0.46, 0.52, 0.51), index=1.5, ripple=0)
    film = bpy.data.materials.new("Clear carrier")
    film.use_nodes = True
    clear_wall(film)
    strip = bpy.data.materials.new("Clear tape")
    strip.use_nodes = True
    clear_wall(strip)
    box("Table", (0, 0, -1), (64, 64, 2), teal, 0.05)
    box("LCD case", (0, 0, sh / 2 + 0.65), (sw + 0.55, 0.64, sh + 0.55), frame, 0.17)
    box("LCD foot", (0, -0.5, 0.17), (8, 3.5, 0.34), frame, 0.06)
    box("White display", (0, -0.33, sh / 2 + 0.65), (sw, 0.06, sh), screen, 0)
    z = sh / 2 + 0.65
    y = -1.15
    parts = [box("Clear sample film", (0, y, z), (fw, ft, fh), film, 0)]
    for x, count in ((0, 1), (pitch, 3)):
        for layer in range(count):
            face = y - ft / 2 - (layer + 0.5) * tt
            parts.append(box("Tape layer", (x, face, z), (tw, tt, th), strip, 0))
    # Rotate the carrier and every parallel tape layer together.
    bpy.ops.object.empty_add(location=(0, y, z))
    pivot = bpy.context.object
    for part in parts:
        part.parent = pivot
        part.matrix_parent_inverse = pivot.matrix_world.inverted()
    pivot.rotation_euler.y = pi / 4

    for lx in (-lw - 1.2, 0):
        box("Sunglass lens", (lx, -gap, z), (lw, 0.16, lh), lens, 0.07)
        for side in (-1, 1):
            box("Horizontal rim", (lx, -gap, z + side * (lh + 0.13) / 2), (lw + 0.34, 0.29, 0.19), frame, 0.08)
            box("Vertical rim", (lx + side * (lw + 0.13) / 2, -gap, z), (0.19, 0.29, lh), frame, 0.08)
        box("Folded arm", (lx - 0.12, -gap + 0.24, z + lh * 0.38), (lw, 0.24, 0.20), frame, 0.08)
    box("Glasses bridge", (-(lw + 1.2) / 2, -gap, z), (1.3, 0.37, 0.30), frame, 0.12)
    light((-8, -10, 17), (0, 0, 4), 1080, 13)
    light((10, 5, 15), (0, 0, 4), 720, 15)
