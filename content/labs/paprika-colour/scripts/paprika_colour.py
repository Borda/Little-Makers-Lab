"""Build the three matching cups for the paprika colour test.

Purpose: Check that the same volume fits each cup in front of a folded white viewing sheet.
Scope: Shape the cups, liquids, sheet, supporting box and bowl of paprika in centimetres from
    dimensions.yaml. The view shows the start, before the paprika goes in. It does not
    calculate settling, colour or pigment concentration.
Usage: Run make model paprika-colour at the repository root, or build the default
    standalone card to render the opening image.
Outputs: Add the setup and lighting to the studio scene. Print the sample volume, depth
    and the clearances to the rim and above the cups.
Failure: Raise ValueError when the cup, sheet or box cannot hold or back the samples.
Used by: tools/studio.py during model preparation and illustrated builds.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _vessel(name, x, profile, finish, *, capped=False, y=0, z=0):
    """Turn a radial profile into a smooth cup shell or a capped liquid column."""
    sides = 128
    angles = [tau * index / sides for index in range(sides)]
    points = [(x + radius * cos(a), y + radius * sin(a), z + height) for radius, height in profile for a in angles]
    faces = []
    limit = len(points) - sides if capped else len(points)
    for i in range(limit):
        j = i + 1 if (i + 1) % sides else i + 1 - sides
        faces.append((i, j, (j + sides) % len(points), (i + sides) % len(points)))
    if capped:
        faces.extend([tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return mesh.vertices


def _bowl(x, y, radius, china, spice):
    """Shape a small footed bowl with a low mound of ground paprika inside."""
    inner = [(0.02, 0.6), (0.55, 0.65), (0.82, 1.5), (0.94, 2.9)]
    outer = [(1, 2.9), (0.89, 1.4), (0.6, 0.35), (0.5, 0), (0.02, 0)]
    shell = [(share * radius, z) for share, z in inner + outer]
    mound = [(0.84 * radius, 1.8), (0.78 * radius, 2.05), (0.5 * radius, 2.75), (0.2 * radius, 3.45), (0.02, 3.7)]
    _vessel("Bowl", x, shell, china, y=y)
    _vessel("Paprika mound", x, mound, spice, capped=True, y=y)


def _sheet(d, back):
    """Fold the white sheet into a lying and a standing half and lean it on a box."""
    width, half, thick = d["sheet_width"], d["sheet_half"], d["sheet_thickness"]
    across, deep, tall = d["box"]
    if tall <= half:
        raise ValueError("The box must be taller than the standing half of the sheet")
    paper = material("White paper", (0.8, 0.82, 0.8), (9, 9, 9), 0.001)
    carton = material("Brown cardboard", (0.55, 0.33, 0.15), (3, 3, 9), 0.004)
    oak = material("Honey oak", (0.74, 0.43, 0.18), (0.32, 8, 4), 0.009)
    box("Table", (0, 0, -1), (250, 250, 2), oak, 0)
    box("Lying half of the sheet", (0, back - half / 2, thick / 2), (width, half, thick), paper, 0)
    box("Standing half of the sheet", (0, back + thick / 2, half / 2), (width, thick, half), paper, 0)
    box("Supporting box", (0, back + thick + deep / 2, tall / 2), (across, deep, tall), carton, 0.1)


def _letter(sign, x, y, z, ink):
    """Write one large letter on the lying half of the sheet."""
    curve = bpy.data.curves.new(f"Letter {sign}", "FONT")
    curve.body = sign
    curve.size = 2.6
    curve.align_x = "CENTER"
    curve.materials.append(ink)
    obj = bpy.data.objects.new(f"Letter {sign}", curve)
    obj.location = (x, y, z)
    bpy.context.collection.objects.link(obj)


def assemble() -> None:
    """Place and measure the three equal samples before the paprika goes in."""
    d = dimensions()
    r, wall, base, rim = d["cup_inner_radius"], d["cup_wall"], d["cup_base"], d["cup_height"]
    spacing, volume, half, thick = d["centre_spacing"], d["sample_ml"], d["sheet_half"], d["sheet_thickness"]
    outer = r + wall
    if not 0 < wall < r or not 0 < base < rim or spacing <= 2 * outer:
        raise ValueError("Keep the equal samples in separate cups")
    # The cups stand near the fold, so the letters stay visible in front of them.
    back = outer + 1.2
    if d["sheet_width"] / 2 - spacing <= outer or half <= rim:
        raise ValueError("The folded white sheet must reach beyond the cups")

    glass = material("Clear reusable cups", (0.97, 0.99, 1), (2, 2, 2), 0, 0.09)
    water = material("Water", (0.91, 0.96, 1), (1, 1, 1), 0, 0.06)
    oil = material("Light cooking oil", (1, 0.82, 0.29), (1, 1, 1), 0, 0.08)
    clear_wall(glass)
    liquid(water, (0.62, 0.86, 0.97))
    liquid(oil, (1.0, 0.74, 0.16), index=1.46)
    spice = material("Red paprika powder", (0.55, 0.045, 0.005), (9, 9, 9), 0.09, 1)
    china = material("Teal china bowl", (0.02, 0.3, 0.29), (2, 2, 2), 0, 0.2)
    _sheet(d, back)

    core = 0.002
    profile = [(core, 0), (outer, 0), (outer, rim), (r, rim), (r, base), (core, base)]
    # A hair of clearance stops the liquid and the cup wall sharing one transparent surface.
    film = 0.01
    column = volume / (pi * (r - film) ** 2)
    for name, x, finish in (("Water", -spacing, water), ("Oil", 0, oil), ("Plain oil", spacing, oil)):
        cup = _vessel(f"{name} cup", x, profile, glass, z=thick)
        section = [(r - film, base + film), (r - film, base + film + column)]
        sample = _vessel(f"{name} column", x, section, finish, capped=True, z=thick)
        measured_radius = max(abs(v.co.x - x) for v in sample)
        depth = max(v.co.z for v in sample) - min(v.co.z for v in sample)
        gap = max(v.co.z for v in cup) - max(v.co.z for v in sample)
        if not isclose(pi * measured_radius**2 * depth, volume, abs_tol=0.0001) or gap <= 0:
            raise ValueError("The sample mesh must hold the specified volume below the cup rim")
        if min(v.co.y for v in cup) <= back - half or max(v.co.y for v in cup) >= back:
            raise ValueError("Every cup must stand on the lying half in front of the fold")
    ink = material("Black ink", (0.02, 0.03, 0.05), (1, 1, 1), 0)
    for sign, x in (("A", -spacing), ("B", 0), ("C", spacing)):
        _letter(sign, x, -outer - 2.3, thick + 0.01, ink)
    _bowl(d["sheet_width"] / 2 + 1.2 + d["bowl_radius"], -3, d["bowl_radius"], china, spice)
    print(
        f"Each sample {volume:g} mL, depth {depth:.2f} cm, headroom {gap:.2f} cm, "
        f"rim gap {spacing - 2 * outer:.2f} cm, white sheet {half - rim - thick:.2f} cm above the rims"
    )
    light((-14, -16, 26), (0, 0, 2), 2700, 10)
    light((18, -10, 20), (0, 0, 2), 900, 8)
