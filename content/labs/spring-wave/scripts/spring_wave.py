"""Model the toy spring and the close spacing of neighbouring turns.

Purpose: Show the toy spring standing in an arch between its floor marks, and check static compression
    within the fixed distance between its end turns.
Scope: Read centimetres from out/geometry.json. The ribbon follows a continuous helix with an
    optional shorter spacing over several turns. Each configuration is a still illustration. The three
    stretched layouts are measured and removed, because nothing in the scene could hold their ends.
Usage: Run make model spring-wave or make render spring-wave from the repository root.
Outputs: Add the spring, floor markers, floor and studio lights to the current Blender scene.
Failure: Raise ValueError before saving if a turn overlaps its successor or the end span changes.
Used by: The shared Blender studio for the spring wave lab and chapter opening.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _ribbon(d, gaps, place, plastic, marker):
    """Sweep a rectangular ribbon along the helix and colour one patch on top of the middle turn as tape."""
    sides = 48
    radius = d["diameter"] / 2
    width = d["ribbon_width"] / 2
    thick = d["ribbon_thickness"] / 2
    vertices = []
    along = 0.0
    for turn, pitch in enumerate([*gaps, 0]):
        steps = sides if turn < len(gaps) else 1
        for step in range(steps):
            angle = tau * step / sides
            advance = along + pitch * step / sides
            for axial, radial in [(-width, -thick), (width, -thick), (width, thick), (-width, thick)]:
                reach = radius + radial
                vertices.append(place(advance + axial, reach * sin(angle), reach * cos(angle)))
        along += pitch
    faces = [(0, 1, 2, 3)]
    for start in range(0, len(vertices) - 4, 4):
        for side in range(4):
            following = (side + 1) % 4
            faces.append((start + side, start + side + 4, start + following + 4, start + following))
    end = len(vertices) - 4
    faces.append((end + 3, end + 2, end + 1, end))
    mesh = bpy.data.meshes.new("Continuous spring ribbon")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    spring = bpy.data.objects.new("Toy spring", mesh)
    bpy.context.collection.objects.link(spring)
    mesh.materials.append(plastic)
    mesh.materials.append(marker)
    patch = 1 + (d["turns"] // 2 * sides - 6) * 4
    for face in mesh.polygons[patch : patch + 48]:
        face.material_index = 1
    return spring


def _stretched(d, gaps, plastic, marker):
    """Lay the spring straight on the floor and measure its span and the gaps between its turns."""
    sides = 48
    width = d["ribbon_width"]
    rise = (d["diameter"] + d["ribbon_thickness"]) / 2
    spring = _ribbon(d, gaps, lambda s, y, z: (s - d["span"] / 2, y, rise + z), plastic, marker)
    mesh = spring.data

    # Compare identical cross sections once per turn, so the extremal mesh width is irrelevant.
    positions = [
        sum(vertex.co.x for vertex in mesh.vertices[i : i + 4]) / 4 for i in range(0, len(mesh.vertices), sides * 4)
    ]
    measured = [right - left for left, right in pairwise(positions)]
    if not (
        isclose(positions[-1] - positions[0], d["span"], abs_tol=0.00002)
        and len(measured) == len(gaps)
        and all(
            isclose(actual, expected, abs_tol=0.00002) and actual > width for actual, expected in zip(measured, gaps)
        )
        and isclose(min(vertex.co.z for vertex in mesh.vertices), 0, abs_tol=0.00002)
    ):
        raise ValueError("Check fixed end span, turn separation and floor contact")
    return spring


def _arched(d, plastic, marker):
    """Stand both end turns flat on the floor, so the middle turn is the highest one."""
    bend = d["arch_radius"]
    inner = pi * (bend - (d["diameter"] + d["ribbon_thickness"]) / 2) / d["turns"]
    if inner <= d["ribbon_width"]:
        raise ValueError("Widen the arch until its turns stay apart on the inside")
    lift = d["ribbon_width"] / 2 * (1 + (d["diameter"] + d["ribbon_thickness"]) / 2 / bend)

    def place(s, y, z):
        turn = pi - s / bend
        return (bend + z) * cos(turn), y, (bend + z) * sin(turn) + lift

    spring = _ribbon(d, [pi * bend / d["turns"]] * d["turns"], place, plastic, marker)
    if not isclose(min(vertex.co.z for vertex in spring.data.vertices), 0, abs_tol=0.02):
        raise ValueError("Stand the end turns of the arch on the floor")
    print(f"Spring arch verified: {inner:.2f} cm between turns on the inside")


def assemble() -> None:
    """Check the even, bunched-right and bunched-left layouts, then show the spring at rest."""
    d = dimensions()
    plastic = material("Teal plastic", (0.008, 0.33, 0.29), (14, 14, 14), 0.002, 0.29)
    marker = material("Yellow masking tape", (0.95, 0.36, 0.004), (9, 9, 11), 0.005)
    turns, bunched = d["turns"], d["bunched_turns"]
    tight = d["bunched_pitch"]
    if not 0 < bunched < turns // 2 or not d["ribbon_width"] < tight < d["span"] / turns:
        raise ValueError("Choose smaller but separated bunch spacing")
    wide = (d["span"] - bunched * tight) / (turns - bunched)
    left = [tight] * bunched + [wide] * (turns - bunched)
    for name, gaps in (
        ("even", [d["span"] / turns] * turns),
        ("bunched right", left[::-1]),
        ("bunched left", left),
    ):
        bpy.data.objects.remove(_stretched(d, gaps, plastic, marker), do_unlink=True)
        print(f"Spring fit verified ({name}): {d['span']:g} cm span, {min(gaps):g} cm minimum pitch")

    _arched(d, plastic, marker)
    for x in (-d["span"] / 2, d["span"] / 2):
        box("Floor tape", (x, -7, 0.01), (2.5, 7, 0.02), marker, 0.005)
    floor = material("Pale clay floor", (0.65, 0.54, 0.41), (4, 4, 6), 0.04)
    box("Floor", (0, 0, -1), (250, 150, 2), floor, 0)
    light((-30, -30, 66), (0, 0, 3), 52000, 50)
    light((40, 35, 40), (0, 0, 3), 28000, 48)
