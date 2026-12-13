"""Model the centre grip, rim seal and release tab of a suction cup.

Purpose: Give the illustrator the same soft cup under each pull condition and verify the interface with its tray.
Scope: Dimensions in centimetres define the complete cup and its suction surface. The lifted tab is a posed
    configuration. Neither air flow nor deformation under a particular load is simulated.
Usage: Run make model suction-cup or make lab suction-cup from the project root.
Outputs: Add the reusable equipment to the shared studio and report the seal, release opening and grip heights.
Failure: Raise ValueError if the closed rim does not touch the tray, the released edge crosses it or the cup overhangs.
Used by: The Blender studio for the standalone lab, the air chapter and the illustrated book.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cup(d, finish, *, released):
    """Make one continuous rubber shell with a broad lip and a local pull tab."""
    sides = 96
    radius, seal_width = d["radius"], d["seal_width"]
    profile = [
        (0.03, 0.5),
        (0.55, 0.49),
        (1.03, 0.36),
        (1.38, 0.17),
        (radius - seal_width, 0),
        (radius, 0),
        (radius, 0.08),
        (1.53, 0.15),
        (1.24, 0.29),
        (0.92, 0.48),
        (0.62, 0.6),
        (0.36, 0.73),
        (0.29, 0.83),
        (0.29, 1.21),
        (0.48, 1.26),
        (0.53, 1.37),
        (0.51, 1.53),
        (0.42, d["grip_height"]),
    ]
    spread = radians(d["tab_half_angle"])
    angles = [2 * pi * i / sides for i in range(-sides // 2, sides // 2)]
    vertices = []
    for r, z in profile:
        # Draw the tab out of the lip itself. The rest of the cup stays centred when it is lifted.
        lip = max(0, min(1, (r - 1.25) / (radius - 1.25)))
        for angle in angles:
            tab = max(0, 1 - (angle / spread) ** 2) ** 0.55
            span = r + d["tab_extension"] * lip * tab
            lift = d["tab_lift"] * lip * tab if released else 0
            vertices.append((span * cos(angle), span * sin(angle), z + lift))
    faces = [tuple(reversed(range(sides)))]
    for level in range(len(profile) - 1):
        for i in range(sides):
            a = level * sides + i
            b = level * sides + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    faces.append(tuple(range(len(vertices) - sides, len(vertices))))
    mesh = bpy.data.meshes.new("Suction cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.999
    obj = bpy.data.objects.new("Suction cup", mesh)
    obj.location.z = d["tray_floor"]
    bpy.context.collection.objects.link(obj)
    return obj


def _check_fit(d, tray, cup, release):
    """Check that the closed lip meets the tray and the lifted lip makes a local opening."""
    bpy.context.view_layer.update()
    deck = max((tray.matrix_world @ p.co).z for p in tray.data.vertices)
    for obj, mode in ((cup, "closed"), (release, "open")):
        points = [obj.matrix_world @ p.co for p in obj.data.vertices]
        x = max(p.x for p in points)
        tab_gap = min(p.z - deck for p in points if abs(p.x - x) < 0.00001)
        lowest = min(p.z for p in points)
        top = max(p.z for p in points)
        if not isclose(lowest, deck, abs_tol=0.00001) or not isclose(top - deck, d["grip_height"], abs_tol=0.00001):
            raise ValueError(f"{mode}: expected a rim seat and the central grip at full height")
        if x >= d["tray_width"] / 2 - 0.5 or max(abs(p.y) for p in points) >= d["tray_depth"] / 2 - 0.5:
            raise ValueError(f"{mode}: the tray must support the whole lip")
        if not isclose(tab_gap, d["tab_lift"] if mode == "open" else 0, abs_tol=0.00001):
            raise ValueError(f"{mode}: unexpected tab-to-tray gap {tab_gap:g}")
        # Measure a continuous ring of contact, and then the gap through that same ring at the tab.
        outer_ring = points[5 * 96 : 6 * 96]
        if mode == "closed" and any(not isclose(p.z, deck, abs_tol=0.00001) for p in outer_ring):
            raise ValueError("The closed lip leaves an opening")
        inner_gap = min(p.z - deck for p in points[4 * 96 : 5 * 96] if abs(p.y) < 0.00001 and p.x > 0)
        if (mode == "open") != (inner_gap > 0.00001):
            raise ValueError(f"{mode}: the centre of the release path is blocked")
        print(
            f"{mode}: nominal cup {2 * d['radius']:g} cm, tab gap {tab_gap:.2f} cm, "
            f"inner lip gap {inner_gap:.2f} cm, grip rise {top - deck:.2f} cm"
        )


def assemble() -> None:
    """Seat the cup on its flat tray and show the closed configuration."""
    d = dimensions()
    if not 0 < d["seal_width"] < d["radius"] - 1.25 or min(d["tab_lift"], d["tab_extension"]) <= 0:
        raise ValueError("A positive rim width and release tab must fit the cup profile")
    rubber = material("Tangerine rubber", (0.94, 0.24, 0.035), (29, 29, 29), 0.002, 0.44)
    blue = material("Ocean blue tray", (0.022, 0.24, 0.34), (11, 11, 11), 0.004, 0.36)
    width, depth, deck = d["tray_width"], d["tray_depth"], d["tray_floor"]
    tray = box("Tray floor", (0, 0, deck / 2), (width, depth, deck), blue, 0.14)
    for sign in (-1, 1):
        box("Tray long lip", (0, sign * (depth / 2 - 0.24), deck + 0.14), (width - 0.46, 0.45, 0.5), blue, 0.16)
        box("Tray short lip", (sign * (width / 2 - 0.24), 0, deck + 0.14), (0.45, depth, 0.5), blue, 0.16)
    cup = _cup(d, rubber, released=False)
    release = _cup(d, rubber, released=True)
    _check_fit(d, tray, cup, release)
    bpy.data.objects.remove(release, do_unlink=True)
    limestone = material("Cream laminate", (0.76, 0.68, 0.57), (12, 12, 12), 0.008)
    box("Table", (0, 0, -0.5), (140, 140, 1), limestone, 0)
    for pos, power, size in [((-8, -9, 15), 6200, 10), ((10, 4, 12), 3150, 9)]:
        light(pos, Vector((0, 0, 0.7)), power, size)
