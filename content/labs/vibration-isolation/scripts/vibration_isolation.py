"""Check how a small lidded box sits on a table with and without a sponge.

Purpose: Give the illustrator the same tap target and tabletop reference for the two support conditions.
Scope: Read centimetres from the prepared lab geometry. Model the outer surfaces of a closed carton and an
    uncompressed sponge. Check room for a fingertip at each distance without drawing the child's hands.
Usage: Run make model vibration-isolation or make render vibration-isolation from the project root.
Outputs: Populate the shared Blender studio with the padded trial, a pencil cross and a blue wooden table.
Failure: Raise ValueError before saving if a contact, alignment or clearance check fails.
Used by: The model and illustrated lab builds in tools/build.py through tools/studio.py.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _bounds(part):
    """Measure the bevelled mesh in world coordinates."""
    mesh = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, table, body, lid, sponge=None):
    """Keep the tap over the same spot and the sensing finger clear of the support."""
    base = _bounds(body)
    cover = _bounds(lid)
    desk = _bounds(table)
    support = _bounds(sponge) if sponge else desk
    height = d["sponge_height"] if sponge else 0
    if sponge and not isclose(support[2][0], desk[2][1], abs_tol=1e-5):
        raise ValueError("The sponge must rest on the table")
    for part, z, expected in (
        ("Tabletop", desk[2][1], 0),
        ("Support surface", support[2][1], height),
        ("Box base", base[2][0], support[2][1]),
        ("Lid seat", cover[2][0], base[2][1]),
        ("Tap target", cover[2][1], height + d["box_height"]),
    ):
        if not isclose(z, expected, abs_tol=1e-5):
            raise ValueError(f"{part} at {z:g} cm, expected {expected:g} cm")
    for axis, span in enumerate((d["box_width"], d["box_depth"])):
        if not isclose(base[axis][1] - base[axis][0], span, abs_tol=1e-5):
            raise ValueError("Check the box footprint")
        for part in (base, cover, support):
            if not isclose(sum(part[axis]), 0, abs_tol=1e-5):
                raise ValueError("Keep the box, lid and support centred")
        if not (support[axis][0] < base[axis][0] and base[axis][1] < support[axis][1]):
            raise ValueError("The support must extend beyond the box on all sides")
    for distance in d["finger_distances"]:
        fingertip = base[0][0] - distance
        if fingertip <= desk[0][0] or (sponge and fingertip >= support[0][0]):
            raise ValueError("Rest the fingertip on bare wood, clear of the sponge")
        print(f"Box base {base[2][0]:g} cm, lid top {cover[2][1]:g} cm, finger {distance:g} cm from box")


def assemble() -> None:
    """Check direct contact first, then raise the same carton onto a foam pad."""
    d = dimensions()
    wood = material("Blue stained wood", (0.038, 0.145, 0.33), (0.4, 9, 8), 0.011)
    paper = material("Kraft card", (0.64, 0.33, 0.13), (12, 12, 12), 0.013)
    wrap = material("Turquoise paper", (0.022, 0.58, 0.55), (12, 12, 12), 0.008)
    foam = material("Golden sponge", (1, 0.57, 0.032), (7, 7, 7), 0.19)
    graphite = material("Pencil", (0.018, 0.024, 0.031), (20, 20, 20), 0.001)
    table = box("Table", (0, 0, -1), (100, 80, 2), wood, 0.1)
    width, depth = d["box_width"], d["box_depth"]
    rim = d["lid_height"]
    height = d["box_height"] - rim
    body = box("Carton", (0, 0, height / 2), (width, depth, height), paper, 0.045)
    lid = box("Lid", (0, 0, height + rim / 2), (width + 0.16, depth + 0.16, rim), wrap, 0.045)
    _check_fit(d, table, body, lid)
    pad = d["sponge_height"]
    sponge = box("Sponge", (0, 0, pad / 2), (d["sponge_width"], d["sponge_depth"], pad), foam, 0.16)
    body.location.z += pad
    lid.location.z += pad
    _check_fit(d, table, body, lid, sponge)
    for angle in (-pi / 4, pi / 4):
        mark = box("Pencil stroke", (0, 0, pad + d["box_height"] + 0.001), (1.3, 0.085, 0.002), graphite, 0)
        mark.rotation_euler.z = angle
    light((-12, -9, 17), (0, 0, 2), 3300, 12)
    light((10, 4, 13), (0, 0, 2), 2100, 9)
