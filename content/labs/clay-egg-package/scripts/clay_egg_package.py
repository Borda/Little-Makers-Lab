"""Build the clay-egg landing spot and check three wrapped eggs against the table edge.

Purpose: Check the egg width, the wrap square, the stalk tape, the landing board and the drop height.
Scope: Work in centimetres from the prepared geometry. The egg is a sphere. Each wrap is a thin shell around it with a
    tuft where the rest of the square stands above the tape. Paper, cloth and bubble wrap differ in thickness. The view freezes the
    packages before the drop. It does not simulate the impact, the squashing of the wrap or the flat spot on the clay.
Usage: Run make model clay-egg-package or make render clay-egg-package from the project root.
Outputs: Print measurements and leave the three packages on the landing board in the shared Blender studio.
Failure: Reject a wrap square too small to cover the egg, a tape strip too short for the stalk, a board too small for
    the packages or a drop lower than the table top.
Used by: The studio for the clay egg package card and the chapter preview.
"""

from math import cos, pi, sin, sqrt

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from playroom import floorboards
from studio import box, dimensions, light, material


def _sphere(name, centre, radius, surface, segments=48):
    """Add a smooth sphere and return it."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=segments // 2, radius=radius, location=centre)
    body = bpy.context.object
    body.name = name
    body.data.materials.append(surface)
    for face in body.data.polygons:
        face.use_smooth = True
    return body


def _close(label, measured, expected, tolerance=0.01):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _check_wrap(d):
    """Check that one square gathers over the egg and that one tape strip closes the stalk."""
    radius = d["ball"] / 2
    reach = d["wrap_side"] / sqrt(2)
    need = pi * radius + d["overlap"]
    if reach < need:
        raise ValueError(f"A {d['wrap_side']:g} cm square reaches {reach:.1f} cm, the egg needs {need:.1f} cm")
    ring = 2 * pi * d["stalk_radius"] + d["tape_overlap"]
    if d["tape_length"] < ring:
        raise ValueError(f"Tape {d['tape_length']:g} cm is shorter than the {ring:.1f} cm round the stalk")
    print(
        f"Square {d['wrap_side']:g} cm: corner reach {reach:.1f} cm, need {need:.1f} cm; "
        f"tape {d['tape_length']:g} cm round a {ring:.1f} cm stalk"
    )


def _stalk(kind, x, y, top, d, surface, tape):
    """Gather the rest of the square into an open tuft with four corners above the egg and tape its neck."""
    r = d["stalk_radius"]
    around = pi * d["ball"] / 2
    corner, side = d["wrap_side"] / sqrt(2) - around, d["wrap_side"] / 2 - around
    steps, verts, faces = 64, [], []
    for i in range(steps):
        angle = 2 * pi * i / steps
        tall = side + (corner - side) * abs(cos(2 * angle)) ** 1.5
        pleat = 1 + 0.12 * cos(8 * angle)
        for part, wide in ((-0.06, 1.5), (0.1, 1), (0.3, 1), (0.65, 1.7), (1, 2.6)):
            ring = r * wide * (pleat if part > 0.3 else 1)
            verts.append((x + ring * cos(angle), y + ring * sin(angle), top + tall * part))
    for i in range(steps):
        a, b = 5 * i, 5 * ((i + 1) % steps)
        faces += [(a + j, b + j, b + j + 1, a + j + 1) for j in range(4)]
    mesh = bpy.data.meshes.new(f"{kind} stalk")
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(surface)
    for face in mesh.polygons:
        face.use_smooth = True
    bpy.context.collection.objects.link(bpy.data.objects.new(f"{kind} stalk", mesh))
    beveled_cylinder(f"{kind} tape", (x, y, top + 0.6), r + 0.06, d["tape_width"] / 2, tape)
    print(f"{kind.capitalize()} stalk: corners {corner:.1f} cm and sides {side:.1f} cm above the egg")


def _bubbles(d, x, y, zc, shell):
    """Dot the film with bubbles so that their tops lie at the outer wrap radius."""
    bubble = material("Bubble", (0.78, 0.92, 0.97), (6, 6, 6), 0.002, 0.2)
    radius = d["bubble_width"] / 2
    ring_r = shell - radius
    count = round(4 * pi * ring_r**2 / d["bubble_pitch"] ** 2)
    for i in range(count):
        z = 1 - 2 * (i + 0.5) / count
        around = sqrt(1 - z * z) * ring_r
        angle = i * pi * (3 - sqrt(5))
        _sphere("Bubble", (x + around * cos(angle), y + around * sin(angle), zc + ring_r * z), radius, bubble, 16)
    print(f"Bubble wrap: {count} bubbles of {d['bubble_width']:g} cm, {d['bubble_height']:g} cm high")


def _package(d, kind, x, y, z0, surface, tape):
    """Build one wrapped egg resting on the board at height z0 and return its outer diameter."""
    r = d["ball"] / 2
    clay = material("Orange clay", (0.9, 0.38, 0.1), (3, 3, 3), 0.01, 0.72)
    thickness = {"paper": d["paper_thickness"], "cloth": d["cloth_thickness"], "bubble": d["bubble_height"]}[kind]
    zc = z0 + r + thickness
    egg = _sphere(f"Clay egg {kind}", (x, y, zc), r, clay)
    (x0, x1), _, (c0, c1) = mesh_bounds(egg)
    _close("Egg width", x1 - x0, d["ball"])
    _close("Egg height", c1 - c0, d["ball"])
    # The film lies on the egg and only the bubbles reach the outer width.
    film = d["film_thickness"] if kind == "bubble" else thickness
    shell = _sphere(f"{kind} wrap", (x, y, zc), r + film, surface)
    if kind == "bubble":
        _bubbles(d, x, y, zc, r + thickness)
    _stalk(kind, x, y, zc + r + thickness, d, surface, tape)
    (b0, b1), _, (z_0, _) = mesh_bounds(shell)
    _close(f"{kind} wrap width", b1 - b0, 2 * (r + film))
    _close(f"{kind} package on the board", z_0 - thickness + film, z0)
    outer = 2 * (r + thickness)
    print(f"{kind.capitalize()} package: {outer:.2f} cm wide, egg {c1 - c0:.2f} cm, resting on the board")
    return outer


def _table(d):
    """Add the table top beyond the left edge of the board and its front leg."""
    maple = material("Maple", (0.72, 0.48, 0.27), (0.2, 9, 6), 0.009)
    top, thick, edge = d["table_top"], d["table_thickness"], d["table_edge"]
    box("Table top", (edge - 60, 0, top - thick / 2), (120, 90, thick), maple, 0.3)
    box("Table leg", (edge - 6, -40, (top - thick) / 2), (5, 5, top - thick), maple, 0.3)


def _ruler(d, centre, top):
    """Lay a 30 cm ruler along the front of the board for the flat-spot reading."""
    ruler = material("Ruler", (0.98, 0.78, 0.1), (20, 20, 20), 0.003, 0.4)
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    ry = -d["board_depth"] / 2 + 1.8
    length = d["ruler_length"] - 1
    box("Ruler", (centre, ry, top + 0.15), (length, 2.5, 0.3), ruler, 0.04)
    for cm in range(int(length) + 1):
        tall = cm % 5 == 0
        box("Tick", (centre - length / 2 + cm, ry - 0.45, top + 0.32), (0.1, 1.2 if tall else 0.7, 0.04), ink, 0)
    check_length("Ruler on board", length, 29)


def assemble() -> None:
    """Check the wrap, the board and the drop height, then leave the packages on the board."""
    d = dimensions()
    _check_wrap(d)
    wood = material("Beech board", (0.82, 0.6, 0.35), (0.3, 10, 6), 0.01)
    plain = material("White paper", (0.92, 0.92, 0.9), (30, 30, 30), 0.002, 0.8)
    cloth = material("Blue cloth", (0.2, 0.38, 0.72), (60, 60, 60), 0.02, 0.9)
    film = material("Clear film", (0.7, 0.88, 0.95), (12, 12, 12), 0.001, 0.15)
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    centre = d["table_edge"] + d["board_width"] / 2
    top = d["board_height"]
    box("Landing board", (centre, 0, top / 2), (d["board_width"], d["board_depth"], top), wood, 0.2)
    widest = 0
    for i, (kind, surface) in enumerate((("paper", plain), ("cloth", cloth), ("bubble", film))):
        widest = max(widest, _package(d, kind, centre + (i - 1) * d["spacing"], 0, top, surface, tape))
    footprint = 2 * d["spacing"] + widest
    if footprint >= d["board_width"] or widest >= d["board_depth"]:
        raise ValueError("The landing board must hold every package with room to spare")
    drop = d["table_top"] - top
    if drop < 70:
        raise ValueError("Release at the table top gives a drop of at least 70 cm")
    print(
        f"Board {d['board_width']:g} × {d['board_depth']:g} cm holds {footprint:.1f} cm of packages; drop {drop:g} cm"
    )
    _table(d)
    _ruler(d, centre, top)
    floorboards(0)
    light((-30, -120, 120), (10, 0, 5), 120000, 90)
    light((70, 40, 90), (10, 0, 5), 60000, 80)
