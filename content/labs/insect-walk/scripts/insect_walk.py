"""Build the six-legged cardboard beetle and check its tabletop supports.

Purpose: Model the strip folds and static footprints before producing the opening picture.
Scope: Read centimetres from the prepared geometry and compare two alternating support triangles with the three feet
    on a single side. The body stays level in the reference scene to expose the contact geometry.
Usage: Run make model insect-walk or make render insect-walk from the repository root.
Outputs: Populate the shared Blender scene with the tabletop beetle in position A and print measured support checks.
Failure: Raise an error on inconsistent strip dimensions, contacts or support footprints.
Used by: The shared Blender studio when building the insect gait lab.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _leg(name, x, side, d, ink, lifted):
    """Fold a strip at the side of the beetle and return its last two foot vertices."""
    edge = d["body_width"] / 2
    toe = d["leg_length"] - d["tab"] - d["reach"] - d["drop"]
    if min(toe, d["tab"], d["reach"], d["drop"]) <= 0:
        raise ValueError("The folds must leave material for the attachment and foot")
    profile = [(-d["tab"], 0), (0, 0), (d["reach"], 0), (d["reach"], -d["drop"]), (d["reach"] + toe, -d["drop"])]
    # Rotate the free part of the strip around the body edge without changing its length.
    if lifted:
        profile[2:] = [(-z, y) for y, z in profile[2:]]
    positions = [edge + y for y, _ in profile]
    heights = [d["drop"] + z for _, z in profile]
    vertices = [
        (x + dx, side * y, z)
        for y, z in zip(positions, heights)
        for dx in (-0.5 * d["leg_width"], 0.5 * d["leg_width"])
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, 8, 2)])
    mesh.update()
    leg = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(leg)
    mesh.materials.append(ink)
    return leg


def _supports_origin(feet):
    """Test whether a nondegenerate support triangle surrounds the body's centre."""
    crosses = [x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(feet, feet[1:] + feet[:1])]
    return all(value > 0 for value in crosses) or all(value < 0 for value in crosses)


def assemble() -> None:
    """Check all three contact arrangements and keep A visible in the studio scene."""
    d = dimensions()
    length, width, thickness, height = (d[key] for key in ("body_length", "body_width", "body_thickness", "drop"))
    if d["leg_offset"] + d["leg_width"] / 2 > length / 2:
        raise ValueError("A leg tab extends beyond the body")
    card = material("Leaf green cardboard", (0.15, 0.41, 0.09), (4, 4, 16), 0.011)
    blue = material("Blue paper", (0.025, 0.38, 0.65), (8, 8, 16), 0.007)
    gold = material("Amber paper", (0.91, 0.40, 0.05), (8, 8, 16), 0.007)
    black = material("Pencil marks", (0.04, 0.05, 0.03), (9, 9, 9), 0.001)
    box("Cardboard body", (0, 0, height + thickness / 2), (length, width, thickness), card, 0.06)
    top = height + thickness
    box("Pencil wing line", (-0.9, 0, top + 0.004), (length * 0.66, 0.10, 0.008), black, 0)
    for side in (-1, 1):
        box("Pencil eye", (length * 0.39, side * width * 0.28, top + 0.004), (0.32, 0.34, 0.008), black, 0)
    positions = [(x, s) for s in (-1, 1) for x in (-d["leg_offset"], 0, d["leg_offset"])]
    first = {0, 2, 4}
    for label, down in (("B", {1, 3, 5}), ("same side", {0, 1, 2}), ("A", first)):
        feet = []
        for i, (x, side) in enumerate(positions):
            leg = _leg(f"Leg {i + 1}", x, side, d, blue if i in first else gold, i not in down)
            vertices = [vertex.co for vertex in leg.data.vertices]
            # Only the selected legs may touch the reference plane in the level pose.
            low = min(vertex.z for vertex in vertices)
            if (i in down and not isclose(low, 0, abs_tol=1e-6)) or (i not in down and low < height):
                raise ValueError(f"{label}: wrong ground contact for leg {i + 1}")
            if i in down:
                feet.append((x, vertices[-1].y))
            if label != "A":
                bpy.data.objects.remove(leg, do_unlink=True)
            else:
                surface = leg.modifiers.new("Paper thickness", "SOLIDIFY")
                surface.thickness = d["leg_thickness"]
        if _supports_origin(feet) != (label != "same side"):
            raise ValueError(f"{label}: unexpected support about the centre")
        print(f"{label}: three feet at {feet}, attachment {height:g} cm above the table")
    table = material("Neutral tabletop", (0.75, 0.68, 0.57), (3, 5, 5), 0.005)
    box("Table", (0, 0, -0.5), (90, 90, 1), table, 0.1)
    light((-12, -9, 19), (0, 0, 3), 2800, 12)
    light((10, 10, 15), (0, 0, 3), 1800, 12)
