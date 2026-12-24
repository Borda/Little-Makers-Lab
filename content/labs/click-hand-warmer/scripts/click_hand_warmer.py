"""Build the hand warmer on its pencil outline and check how every part fits.

Purpose: Check the pad, its metal disc, the outline sheet, the cloth wrap, the ruler and the stopwatch.
Scope: Work in centimetres from the prepared geometry. The pad is a flat soft box. Its metal disc is drawn as a thin
    silver circle on the film, as a child sees it through the clear plastic. The view freezes the start before the
    click. It does not simulate crystals, heat or the stretch of the film.
Usage: Run make model click-hand-warmer or make render click-hand-warmer from the project root.
Outputs: Print measurements and leave the pad on its outline in the shared Blender studio.
Failure: Reject a disc too near the pad edge, an outline that does not frame the pad, a pad too near the sheet edge,
    a cloth too small to wrap the pad or a ruler shorter than the pad.
Used by: The studio for the click hand warmer card and the chapter preview.
"""

from geometry import check_length, flat_disc, mesh_bounds, plan_stroke
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _pad(d, top):
    """Lay the pad on the sheet and check that its disc sits inside the film with a margin."""
    film = material("Clear blue film", (0.06, 0.36, 0.72), (30, 30, 30), 0.002, 0.22)
    steel = material("Steel disc", (0.72, 0.74, 0.76), (40, 40, 40), 0.001, 0.25)
    z = top + d["pad_thick"] / 2
    pad = box("Warmer pad", (d["pad_x"], 0, z), (d["pad_length"], d["pad_width"], d["pad_thick"]), film, d["pad_edge"])
    (x0, x1), (y0, y1), (z0, z1) = mesh_bounds(pad)
    check_length("Pad length", round(x1 - x0, 4), d["pad_length"])
    check_length("Pad width", round(y1 - y0, 4), d["pad_width"])
    check_length("Pad thickness", round(z1 - z0, 4), d["pad_thick"])
    cx = x0 + d["disc_from_end"]
    disc = flat_disc(
        "Metal disc", (cx, 0, z1 + d["disc_thick"] / 2 - 0.02), d["disc_diameter"] / 2, d["disc_thick"], steel
    )
    (a0, a1), (b0, b1), _ = mesh_bounds(disc)
    check_length("Disc diameter", round(a1 - a0, 4), d["disc_diameter"])
    ends = a0 - x0
    sides = min(b0 - y0, y1 - b1)
    flat = d["pad_edge"] + 0.5
    if ends < flat or sides < flat:
        raise ValueError("Keep the disc clear of the rounded edge of the pad")
    print(f"Pad {d['pad_length']:g} x {d['pad_width']:g} x {d['pad_thick']:g} cm, disc {d['disc_diameter']:g} cm")
    print(f"Disc {ends:.2f} cm from the end and {sides:.2f} cm from the long sides")
    return x0, x1, y0, y1


def _outline(d, top, bounds):
    """Draw the pencil outline around the pad, one gap wider on every side."""
    x0, x1, y0, y1 = bounds
    gap, line = d["outline_gap"], d["outline_line"]
    pencil = material("Pencil line", (0.12, 0.12, 0.14), (12, 12, 12), 0.001, 0.45)
    ox0, ox1, oy0, oy1 = x0 - gap, x1 + gap, y0 - gap, y1 + gap
    z = top + 0.01
    corners = [(ox0, oy0), (ox1, oy0), (ox1, oy1), (ox0, oy1)]
    for start, end in zip(corners, corners[1:] + corners[:1], strict=True):
        plan_stroke("Outline", start, end, z, pencil, line)
    print(f"Outline {ox1 - ox0:g} x {oy1 - oy0:g} cm, {gap:g} cm clear of the pad")


def _sheet(d, bounds):
    """Lay the A4 sheet on the mat and check the margin around the outline."""
    paper = material("White paper", (0.97, 0.97, 0.95), (30, 30, 30), 0.001, 0.85)
    sheet = box("A4 sheet", (0, 0, 0.03), (d["sheet_long"], d["sheet_short"], 0.06), paper, 0.01)
    (s0, s1), (t0, t1), (_, top) = mesh_bounds(sheet)
    x0, x1, y0, y1 = bounds
    margin = min(x0 - s0, s1 - x1, y0 - t0, t1 - y1)
    if margin < d["sheet_margin_min"] - d["outline_gap"] - 1e-6:
        raise ValueError("Leave room around the pad for the pencil marks of the front")
    print(f"Sheet {d['sheet_long']:g} x {d['sheet_short']:g} cm, {margin:.2f} cm clear of the pad on the tightest side")
    return top, (s0, s1, t0, t1)


def _tools(d, top, sheet):
    """Add the stopwatch and pencil on the sheet and the ruler beside it."""
    s0, s1, t0, t1 = sheet
    steel = material("Teal case", (0.03, 0.36, 0.33), (30, 30, 30), 0.001, 0.3)
    face = material("Watch face", (0.95, 0.95, 0.92), (30, 30, 30), 0.001, 0.5)
    watch = flat_disc(
        "Stopwatch", (d["stop_x"], d["stop_y"], top + d["stop_depth"] / 2), d["stop_radius"], d["stop_depth"], steel
    )
    flat_disc(
        "Watch face", (d["stop_x"], d["stop_y"], top + d["stop_depth"] + 0.01), d["stop_radius"] - 0.4, 0.04, face
    )
    box(
        "Watch button",
        (d["stop_x"], d["stop_y"] + d["stop_radius"] + 0.3, top + d["stop_depth"] - 0.4),
        (0.9, 0.7, 0.7),
        steel,
        0.1,
    )
    (a0, a1), (b0, b1), _ = mesh_bounds(watch)
    if a1 > s1 or a0 < s0 or b1 > t1 or b0 < t0:
        raise ValueError("Keep the stopwatch on the sheet")
    wood = material("Yellow lacquer", (0.92, 0.52, 0.04), (20, 20, 20), 0.002, 0.5)
    pen = box(
        "Pencil",
        (4, d["pencil_y"], top + d["pencil_radius"]),
        (d["pencil_length"], 2 * d["pencil_radius"], 2 * d["pencil_radius"]),
        wood,
        0.1,
    )
    (p0, p1), (q0, q1), _ = mesh_bounds(pen)
    if p1 > s1 or p0 < s0 or q0 < t0 or q1 > t1:
        raise ValueError("Keep the pencil on the sheet")
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    clear = material("Clear ruler", (0.8, 0.88, 0.95), (20, 20, 20), 0.001, 0.2)
    ruler = box(
        "Ruler",
        (0, d["ruler_y"], d["ruler_thick"] / 2),
        (d["ruler_length"], d["ruler_width"], d["ruler_thick"]),
        clear,
        0.05,
    )
    left = -d["ruler_length"] / 2
    for cm in range(int(d["ruler_length"]) + 1):
        tall = 1.2 if cm % 5 == 0 else 0.7
        box(
            "Tick",
            (left + cm, d["ruler_y"] + d["ruler_width"] / 2 - tall / 2, d["ruler_thick"] + 0.005),
            (0.06, tall, 0.01),
            ink,
            0,
        )
    (r0, r1), _, _ = mesh_bounds(ruler)
    check_length("Ruler length", round(r1 - r0, 4), d["ruler_length"])
    return top


def _cloth(d):
    """Fold the cloth beside the sheet and check that opened out it can wrap the pad."""
    need_round = 2 * (d["pad_width"] + d["pad_thick"]) + d["cloth_overlap"]
    need_along = d["pad_length"] + d["cloth_overlap"]
    if d["cloth"] < need_round or d["cloth"] < need_along:
        raise ValueError("The cloth must wrap round the pad with an overlap")
    if d["ruler_length"] < d["pad_length"]:
        raise ValueError("The ruler must be longer than the pad")
    side = d["cloth"] / d["cloth_fold"]
    wool = material("Coral wool cloth", (0.8, 0.16, 0.1), (60, 60, 60), 0.02, 0.9)
    x = d["mat_width"] / 2 - side / 2 - 1
    cloth = box("Folded cloth", (x, 0, d["cloth_thick"] / 2), (side, side, d["cloth_thick"]), wool, 0.3)
    (c0, c1), _, _ = mesh_bounds(cloth)
    if c1 > d["mat_width"] / 2 or c0 < d["sheet_long"] / 2:
        raise ValueError("Keep the folded cloth on the mat beside the sheet")
    print(f"Cloth {d['cloth']:g} cm square wraps the pad: needs {need_round:g} cm round and {need_along:g} cm along")
    print(f"Ruler {d['ruler_length']:g} cm covers the {d['pad_length']:g} cm pad")


def assemble() -> None:
    """Check the pad, outline, sheet and tools, then keep them for the opening view."""
    d = dimensions()
    sheet_top = 0.06
    bounds = _pad(d, sheet_top)
    _outline(d, sheet_top, bounds)
    top, sheet = _sheet(d, bounds)
    _tools(d, top, sheet)
    _cloth(d)
    mat = material("Sand mat", (0.62, 0.42, 0.24), (30, 30, 30), 0.004, 0.8)
    kitchen_table(d["mat_width"], d["mat_depth"], mat)
    light((-25, -45, 55), (0, 0, 1), 17500, 40)
    light((35, -20, 45), (0, 0, 1), 10500, 35)
