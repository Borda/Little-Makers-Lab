"""Model the card tank with its water slider, mark strips and pump lever.

Purpose: Show a dry model of a tank. A tall blue card slides inside a folded
    sleeve and its top edge is the water level. A strip with marks hangs
    beside the tank and a lever on a split pin shows the state of the pump.
Scope: Dimensions are in centimetres. The sleeve lies flat with the fold on
    the left. The origin of the plan is the lower end of the fold. Printed
    lines are guides. The layers are stacked without glue or tape.
Usage: Run make model tank-level-switch or make render tank-level-switch
    at the repository root.
Outputs: Add the table, the tank, both strips and the lever to the shared
    studio. Print the play, the reach and the clearances before rendering.
Failure: Raise ValueError if the parts do not fit the two sheets, the water
    leaves its guides, a strip misses its strap or the lever meets a part.
Used by: The standalone lab preview and the chapter and book render workflow.
"""

import bpy
from geometry import evaluated_box_bounds, flat_disc, mesh_object, plan_stroke
from studio import box, dimensions, light, material

SHIFT = (-9.2, -4.6)
READINGS = (8, 6, 4, 6, 4, 6, 2, 4, 6, 8)


def _slab(name: str, outline: list, low: float, thick: float, card: bpy.types.Material) -> bpy.types.Object:
    """Cut one flat part from card along an outline given in the plan of the sleeve."""
    count = len(outline)
    points = [(x + SHIFT[0], y + SHIFT[1], z) for z in (low, low + thick) for x, y in outline]
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    return mesh_object(name, points, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *sides], card)


def _piece(name: str, x: tuple, y: tuple, low: float, thick: float, card: bpy.types.Material) -> bpy.types.Object:
    """Cut one rectangular part."""
    return _slab(name, [(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])], low, thick, card)


def _label(text: str, x: float, y: float, z: float, size: float, ink: bpy.types.Material) -> None:
    """Place marker lettering flat on the visible face of the card."""
    curve = bpy.data.curves.new(f"Printed {text}", "FONT")
    curve.body = text
    curve.size = size
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.materials.append(ink)
    label = bpy.data.objects.new(f"Printed {text}", curve)
    bpy.context.collection.objects.link(label)
    label.location = (x + SHIFT[0], y + SHIFT[1], z)


def _line(name: str, a: tuple, b: tuple, z: float, ink: bpy.types.Material, width: float) -> None:
    """Draw one marker line in the plan of the sleeve."""
    start, end = ((x + SHIFT[0], y + SHIFT[1]) for x, y in (a, b))
    plan_stroke(name, start, end, z, ink, width)


def _need(fits: bool, message: str) -> None:
    """Stop when one part of the design does not fit."""
    if not fits:
        raise ValueError(message)


def _check_sheets(d: dict) -> None:
    """Fit every part on one pale and one blue A4 sheet."""
    row = d["band_length"] + d["strap_length"] + d["lever_length"]
    rest = d["sheet_width"] - d["sleeve_height"]
    _need(d["strip_length"] <= d["sheet_length"], "Each strip needs its own row")
    _need(row <= d["sheet_length"], "Band, strap and lever need to fit in one row")
    _need(2 * d["strip_width"] + d["band_height"] <= rest, "Three rows need to fit on the rest of the pale sheet")
    _need(d["water_width"] + d["spacer_width"] <= d["sheet_width"], "The water and the spacer need one blue sheet")


def _check_water(d: dict, front: float) -> None:
    """Keep the water behind both walls and its lower end within reach at every reading."""
    channel = front - d["spacer_width"]
    play = channel - d["water_width"]
    left, right = d["wall_margin"], d["wall_margin"] + d["tank_width"]
    cover = min(left - play, d["water_width"] - right)
    top = d["floor_height"] + d["scale_top"]
    handle = d["water_length"] - top
    _need(play > 0.1, "The water needs play beside the spacer")
    _need(cover >= 0.5, "The water needs to stay behind both walls of the tank")
    _need(top <= d["sleeve_height"] - d["band_height"], "The band hides the top of the scale")
    _need(handle >= 3, "The lower end of the water needs to reach out of the sleeve")
    print(f"Water: {play:.2f} cm side play, at least {cover:.2f} cm behind each wall")
    for level in sorted(set(READINGS)):
        print(f"  reading {level}: {d['water_length'] - d['floor_height'] - level:.1f} cm of the water stands out")


def _check_strip(d: dict) -> float:
    """Hang the strip from the top edge into its strap and return its left edge."""
    wall = d["wall_margin"] + d["tank_width"]
    gap = (d["strap_left"] + d["strap_glue"], d["strap_left"] + d["strap_length"] - d["strap_glue"])
    spare = min(wall - gap[0], gap[1] - wall - d["strip_width"])
    lower = d["sleeve_height"] - (d["strip_length"] - d["strip_hook"])
    tucked = d["strap_floor"] + d["band_height"] - lower
    _need(spare > 0.2, "The strap needs to let the strip through beside the wall")
    _need(tucked >= 0.5 and lower >= d["strap_floor"], "The lower end of the strip needs to stay under the strap")
    _need(d["strap_floor"] + d["band_height"] < d["floor_height"], "The strap hides the lowest field")
    print(f"Strip: {spare:.2f} cm spare on each side under the strap, {tucked:.2f} cm tucked in")
    return wall


def _check_lever(d: dict, front: float) -> None:
    """Turn the lever from 0 to I past the strip, the band and the strap."""
    reach = d["lever_length"] - d["lever_tail"]
    x, y = d["pivot_from_fold"], d["pivot_height"]
    strip_right = d["strap_left"] + d["strap_length"] - d["strap_glue"]
    side = x - d["lever_width"] / 2 - strip_right
    above = d["sleeve_height"] - d["band_height"] - (y + reach)
    below = y - reach - (d["strap_floor"] + d["band_height"])
    backing = min(x - (front - d["spacer_width"]), front - x)
    _need(side > 0.2, "The lever meets the strip")
    _need(above > 1.2 and below > 1.2, "The lever hides its two signs")
    _need(backing > 1, "The split pin needs card on all sides")
    print(f"Lever: {side:.2f} cm to the strip, tip {reach:.1f} cm from the pin, pin backed by {backing:.2f} cm of card")


def assemble() -> None:
    """Place the lab in its reset state and check every setting of the test."""
    d = dimensions()
    front, high, t = d["sheet_length"] / 2, d["sleeve_height"], d["card_thickness"]
    left, floor = d["wall_margin"], d["floor_height"]
    right = left + d["tank_width"]
    _check_sheets(d)
    _check_water(d, front)
    strip_left = _check_strip(d)
    _check_lever(d, front)

    table = material("Teal tabletop", (0.046, 0.23, 0.21), (1.2, 13, 16), 0.012)
    paper = material("Pale card", (0.94, 0.87, 0.7), (15, 15, 15), 0.003)
    cream = material("Cream card", (0.93, 0.6, 0.2), (15, 15, 15), 0.003)
    blue = material("Blue card", (0.035, 0.44, 0.67), (15, 15, 15), 0.003)
    red = material("Red card", (0.72, 0.1, 0.05), (15, 15, 15), 0.003)
    brass = material("Brass pin", (0.75, 0.48, 0.12), (12, 12, 12), 0.002)
    ink = material("Dark marker", (0.018, 0.025, 0.039), (12, 12, 12), 0.002)
    marks = material("Brown marker", (0.34, 0.09, 0.025), (12, 12, 12), 0.002)

    box("Table", (0, 0, -1), (160, 160, 2), table, 0.2)
    base = 2 * t  # The hook of the strip and the legs of the pin lie under the sleeve.
    _piece("Back of the sleeve", (0, front), (0, high), base, t, paper)
    _piece("Fold of the sleeve", (-t, 0), (0, high), base, 3 * t, paper)
    _piece("Spacer", (front - d["spacer_width"], front), (0, high), base + t, t, blue)
    level = READINGS[0]
    top = floor + level
    water = _piece("Water", (0.1, 0.1 + d["water_width"]), (top - d["water_length"], top), base + t, t, blue)
    outline = [(0, 0), (front, 0), (front, high), (right, high), (right, floor), (left, floor), (left, high), (0, high)]
    _slab("Front of the sleeve", outline, base + 2 * t, t, paper)
    face = base + 3 * t

    for a, b in (((left, high), (left, floor)), ((left, floor), (right, floor)), ((right, floor), (right, high))):
        _line("Tank wall", a, b, face + 0.006, ink, 0.12)
    for tick in range(0, d["scale_top"] + 1, d["scale_interval"]):
        _line("Scale mark", (left - 0.6, floor + tick), (left, floor + tick), face + 0.007, ink, 0.08)
        if tick % 2 == 0:
            _label(str(tick), left - 1.5, floor + tick, face + 0.008, 1.7, ink)

    _piece("Band", (0.1, 0.1 + d["band_length"]), (high - d["band_height"], high), face, t, paper)
    ends = (d["strap_left"], d["strap_left"] + d["strap_length"])
    strap_y = (d["strap_floor"], d["strap_floor"] + d["band_height"])
    for a, b in ((ends[0], ends[0] + d["strap_glue"]), (ends[1] - d["strap_glue"], ends[1])):
        _piece("Glued end of the strap", (a, b), strap_y, face, 2 * t, paper)
    _piece("Strap", ends, strap_y, face + 2 * t, t, paper)

    hang = d["strip_length"] - d["strip_hook"]
    for name, x, levels, fields in (
        ("with one mark", strip_left, (5,), (("I", 2.6), ("0", 7))),
        ("with two marks", front + 3, (3, 7), (("I", 1.7), ("0", 8.2))),
    ):
        worn = x < front
        low = face + t if worn else 0
        strip = _piece(f"Strip {name}", (x, x + d["strip_width"]), (high - hang, high), low, t, cream)
        if worn:
            _piece("Fold of the hook", (x, x + d["strip_width"]), (high, high + t), base - t, low + 2 * t - base, cream)
            _piece("Hook", (x, x + d["strip_width"]), (high - d["strip_hook"], high), base - t, t, cream)
        else:
            _piece("Open hook", (x, x + d["strip_width"]), (high, high + d["strip_hook"]), 0, t, cream)
        for sign, spot in fields:
            _label(sign, x + d["strip_width"] / 2, floor + spot, low + t + 0.008, 1.7, ink)
        for mark in levels:
            spot = floor + mark
            _line("Mark", (x, spot), (x + d["strip_width"], spot), low + t + 0.007, marks, 0.14)
        bpy.context.view_layer.update()
        _need(evaluated_box_bounds(strip)[0][0] >= right + SHIFT[0] - 1e-5, "The strip hides a part of the water")

    x, y = d["pivot_from_fold"], d["pivot_height"]
    half, tip, tail = d["lever_width"] / 2, y + d["lever_length"] - d["lever_tail"], y - d["lever_tail"]
    arrow = [(x - half, tail), (x + half, tail), (x + half, tip - half), (x, tip), (x - half, tip - half)]
    _slab("Pump lever", arrow, face + t / 2, t, red)
    flat_disc("Head of the split pin", (x + SHIFT[0], y + SHIFT[1], face + 2.5 * t), 0.42, 0.08, brass)
    _label("0", x, d["sleeve_height"] - d["band_height"] - 1, face + 0.008, 1.7, ink)
    _label("I", x, d["strap_floor"] + d["band_height"] + 1, face + 0.008, 1.7, ink)

    bpy.context.view_layer.update()
    edge = evaluated_box_bounds(water)[1][1] - SHIFT[1]
    _need(abs(edge - top) < 1e-5, "The top edge of the water misses its reading")
    light((-16, -12, 37), (0, 0, 0), 11000, 25)
    light((24, 12, 26), (0, 0, 0), 7000, 23)
