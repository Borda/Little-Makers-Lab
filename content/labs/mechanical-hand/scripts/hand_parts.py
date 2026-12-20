"""Draw the hand pattern and the actions on each side of the folded card.

Purpose: Align the five pull paths, folds, exit holes and matching tape locations
    in the construction pictures with the full-size cutting sheet.
Scope: Work in millimetres from the same centimetre data as the local Blender scene.
    The two side views show the specified finger angles and one representative
    finger in profile. The pulling arrows are instructions, not simulated forces.
Usage: The shared builder runs this script in an isolated copy of the lab.
Outputs: Write the cutting sheet, cover and measured SVG diagrams to drawings/generated.
Failure: Missing dimensions and file errors propagate to the calling build.
Used by: The mechanical hand guide in both illustrated and vector editions.
"""

import json
from math import cos, radians, sin
from pathlib import Path

D = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
INK = "#153449"
BLUE = "#1C62A4"
RED = "#BC3B25"
KRAFT = "#EBC38D"
TEAL = "#00736D"
VIOLET = "#6D3495"
HALF = 5 * D["palm"]
W = 5 * D["width"]
L = 10 * D["segment"]
F = 5 * D["finger"]
T = 5 * D["thumb"]
PITCH = 10 * D["pitch"]
TIP = HALF + 2 * L
ROWS = [(i - 1.5) * PITCH for i in range(4)]


def _save(name, art, w=220, h=134):
    """Preserve the print scale and allow the shared layout to resize the step figures."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
        f'viewBox="0 0 {w} {h}" stroke="{INK}" stroke-width="1" stroke-linejoin="round" '
        f'stroke-linecap="round" fill="none">{art}</svg>'
    )
    Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")


def _text(x, y, label, size=14, colour=BLUE):
    """Keep dimension text centred in both the SVG and its PDF conversion."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{colour}" stroke="none" '
        f'font-family="Noto Sans" font-weight="bold" font-size="{size}">{label}</text>'
    )


def _path(commands, colour=INK, weight=1, fill="none"):
    """Keep line weight independent of the enclosing group."""
    return f'<path d="{commands}" stroke="{colour}" stroke-width="{weight}" fill="{fill}"/>'


def _hand(stage):
    """Draw the entire hand centred at zero with the broad thumb pointing left."""
    sheet = stage == "sheet"
    pattern = stage in {"sheet", "pattern", "pierce"}
    # One uninterrupted cutting path leaves all five digits attached.
    commands = f"M{-HALF} {-W}"
    for y in ROWS:
        commands += f"H{TIP} V{y + F} H{HALF}"
        if y != ROWS[-1]:
            commands += f"V{y + PITCH - F}"
    commands += f"H{-HALF} V{T} H{-TIP} V{-T} H{-HALF} Z"
    result = _path(commands, RED if pattern else INK, 0.5 if sheet else 1.3, "#FFFAEF" if pattern else KRAFT)
    for sign, rows in [(-1, [0]), (1, ROWS)]:
        half_width = T if sign < 0 else F
        for y in rows:
            result += f'<g transform="translate(0 {y}) scale({sign} 1)">'
            for x in (HALF, HALF + L):
                # Explicit dashes survive conversion to PDF as distinct fold marks.
                dashes = round(half_width / 2)
                for k in range(dashes):
                    top = -half_width + (2 * k + 0.5) * half_width / dashes
                    result += _path(f"M{x} {top}v{half_width / dashes}", INK, 0.5 if sheet else 1)
            exit_x = HALF - D["exit"] * 10
            if pattern:
                result += _path(f"M{exit_x - 3} 0h6M{exit_x} -3v6", INK, 0.45 if sheet else 1.3)
            else:
                result += f'<circle cx="{exit_x}" cy="0" r="{5 * D["hole"]}" fill="#153449"/>'
            if stage == "pierce":
                result += f'<circle cx="{exit_x}" cy="0" r="6" stroke="{BLUE}" stroke-width="1.6"/>'
            if stage in {"thread", "anchor", "cover"}:
                result += _path(f"M{TIP - 4} 0 H{exit_x}", RED, 2)
                result += f'<circle cx="{TIP - 4}" cy="0" r="1.8" fill="{RED}"/>'
            if stage in {"sheet", "guide", "thread", "anchor", "cover"}:
                for n in (-1, 0, 1):
                    x = HALF + L * (n + 0.5)
                    g = 5 * D["guide"]
                    r = 5 * D["diameter"]
                    result += _path(
                        f"M{x - g} {-r}h{2 * g}v{2 * r}h{-2 * g}Z",
                        TEAL,
                        0.35 if sheet else 0.9,
                        "#82DFCF" if sheet else "#29BCB1",
                    )
                    if not sheet:
                        result += _path(f"M{x - g + 1} -1h{2 * g - 2}", "#B9F5EF", 0.9)
                        result += _path(f"M{x - 2.4} -7h4.8v14h-4.8Z", "#9B630A", 0.6, "#FFCE40")
            if stage in {"cover", "anchor"}:
                result += _path(
                    f"M{TIP - 7} {-half_width + 1}h5.5v{2 * half_width - 2}h-5.5Z", "#9B630A", 0.6, "#FFCE40"
                )
            if stage in {"back", "return"}:
                result += _path(f"M{exit_x} 0q-4 3 -8 0", RED, 1.8)
            if stage == "return":
                result += _path(f"M{HALF - L / 2} 0h{10 * D['elastic']}", VIOLET, 2.6)
                for x in [HALF - L / 2, HALF + 1.5 * L]:
                    result += _path(f"M{x - 3} -6h6v12h-6Z", "#9B630A", 0.7, "#FFCE40")
            result += "</g>"
    return result


def _sheet():
    """Lay the card shape beside the calibration square and three real-size samples."""
    art = f'<g transform="translate(80 146) rotate(-90)">{_hand("sheet")}</g>'
    art += _path("M139 57h50v50h-50Z", INK, 0.45) + _text(164, 84, "5 × 5 cm", 5.2)
    art += _path("M28 56v180", RED, D["cord"] * 10) + _text(28, 48, "18 cm", 5.1)
    art += _path("M151 129v60", VIOLET, 1.9) + _text(171, 160, "6 cm", 5.1)
    art += _path("M148.5 215h5v10h-5Z", TEAL, 0.45, "#82DFCF") + _text(171, 222, "1 cm", 5.1)
    art += _text(80, 44, "7,5 cm", 5.1) + _text(80, 252, "19 cm", 5.1)
    art += _path("M42.5 47v-6m0 4h75m0 2v-6M37 51h-4m2 0v190m2 0h-4M35 241v9h34", BLUE, 0.45)
    _save("template", art, 210, 297)


def _ball(x, y):
    """Draw the irregular silhouette and creases of the crumpled test sheet."""
    return (
        f'<g transform="translate({x} {y}) scale({D["ball"] / 6})">'
        + _path("M-28 -8L-19 -22 -8 -27 8 -29 18 -22 27 -12 29 5 24 16 11 26 -6 29 -21 20 -29 10Z", INK, 1.2, "#FFFAEF")
        + _path(
            "M-25 -9L-8 -4 1 -18 13 -9 24 -13M-8 -4L-12 9 2 17 10 5 25 12M-12 9L-23 13M8 -27L1 -18M2 17L-5 27M13 -9L10 5",
            "#7992AB",
            1.3,
        )
        + "</g>"
    )


def _profile(grip):
    """Show the side view of the same palm with a slack or pulled thumb string."""
    art = _path(f"M{-HALF} 0H{HALF}", INK, 3.8) + _path(f"M{-HALF} 0H{HALF}", KRAFT, 2)
    for sign in (-1, 1):
        active = grip == "B" or (grip == "A" and sign == 1)
        art += f'<g transform="scale({sign} 1)">'
        x = HALF
        y = 0
        hole = HALF - 10 * D["exit"]
        path = f"M{hole} -22V2.5" if active else f"M{hole + 15} -12Q{hole} -18 {hole} 2.5"
        path += f"H{HALF - L / 2 + 5}"
        elastic = f"M{HALF - L / 2} -2.7H{HALF}"
        for i, angle in enumerate(D["bend"] if active else [0, 0]):
            tx, ty = cos(radians(angle)), sin(radians(angle))
            for end in (L / 2 - 5, L / 2 + 5):
                path += f"L{x + tx * end - 2.5 * ty} {y + ty * end + 2.5 * tx}"
            anchor = L if i == 0 else L / 2
            elastic += f"L{x + 2.7 * ty} {y - 2.7 * tx}L{x + tx * anchor + 2.7 * ty} {y + ty * anchor - 2.7 * tx}"
            art += f'<g transform="translate({x} {y}) rotate({angle})">'
            art += _path(f"M0 0H{L}", INK, 3.8) + _path(f"M0 0H{L}", KRAFT, 2)
            art += "</g>"
            x += tx * L
            y += ty * L
        path += f"L{x - 4 * tx - ty} {y - 4 * ty + tx}"
        art += _path(path, RED, 1.6) + _path(elastic, VIOLET, 1.6)
        art += _path(f"M{HALF - L / 2 - 5} 3h10", TEAL, 4.2)
        x = HALF
        y = 0
        for angle in D["bend"] if active else [0, 0]:
            art += (
                f'<g transform="translate({x} {y}) rotate({angle})">' + _path(f"M{L / 2 - 5} 3h10", TEAL, 4.2) + "</g>"
            )
            x += cos(radians(angle)) * L
            y += sin(radians(angle)) * L
        if active:
            art += _path("M10 -23v-13m-4 5 4 -5 4 5", BLUE, 2.5)
        art += "</g>"
    return art


def _wrist_grip():
    """Show the taped overlap on the straw side and in profile."""
    wrist = W
    start = wrist - 10 * D["grip_overlap"]
    end = start + 10 * D["grip_length"]
    half_grip = 5 * D["grip_width"]
    half_tape = 5 * D["grip_tape"]
    drawing = _hand("cover")
    drawing += (
        f'<rect x="{-half_grip}" y="{start}" width="{2 * half_grip}" height="{end - start}" '
        f'rx="{half_grip}" fill="#C3834E"/>'
    )
    drawing += _path(f"M{-half_tape} {start}H{half_tape}V{wrist}H{-half_tape}Z", "#9B630A", 0.6, "#FFCE40")
    drawing += _path(f"M-17 {start}h5M-17 {wrist}h5M-14.5 {start}V{wrist}l-9 17", BLUE, 1.4)
    drawing += _text(-32, wrist + 29, "2 cm", 16)
    side = _path("M0 0h33", INK, 3.2) + _path("M0 0h33", KRAFT, 1.8)
    side += _path("M20 3h47", "#C3834E", 4)
    side += _path("M20 -2.5h15v9H20", "#9B630A", 3)
    side += _path("M20 -2.5h15v9H20", "#FFCE40", 1.6)
    _save(
        "wrist-grip",
        f'<g transform="translate(110 45) scale(.8)">{drawing}</g><g transform="translate(151 102)">{side}</g>',
        225,
        150,
    )


def _pull_figures():
    """Show the table corner, equal travel marks and the part that gets swapped."""
    edge_x, edge_y = (10 * value for value in D["pull_corner"])
    table = _path(f"M-106 -53H{edge_x}V{edge_y}H-106Z", "#637889", 1, "#D3E5F0")
    table += _path(f"M-106 {edge_y}H{edge_x}v6H-106Z", "#637889", 1, "#A4C1D4")
    mark = _path(f"M{edge_x - 8} {edge_y - 4}H{TIP + 4}v15H{edge_x - 8}Z", "#846140", 0.8, "#FFF1D6")
    mark += _path(f"M{TIP - 4} {edge_y - 2}h7", BLUE, 1.4)
    layout = table + mark + _hand("return")
    layout += _path(f"M{-HALF - 6} -32h6m0 -5v10M{edge_x - 3} -46v7", BLUE, 2)
    layout += _path(f"M{TIP} -30l9 -9", BLUE, 1.8)
    layout += _path("M-23 -37q0 -8 6 -8h20q6 0 6 6v3q-2 2-5 0l-2 -3h-18q-4 0-5 6", "#806044", 1, "#E4B793")
    _save("pull-setup", f'<g transform="translate(113 66)">{layout}</g>', 230, 126)

    art = _path("M14 75H92v35H14Z", "#637889", 1, "#D3E5F0")
    art += _path("M84 74H198v38H84Z", "#846140", 1, "#FFF1D6")
    art += _path("M190 74h8", BLUE, 1.8)
    finger = "M23 74h87l31 14 29 21"
    art += _path(finger, INK, 3.8) + _path(finger, KRAFT, 2)
    art += _path("M95 69h12l33 14 14 10", VIOLET, 2.2)
    art += _path("M18 18h14v54H18Z", "#637889", 1, "#E6F2F9")
    for y in range(23, 71, 5):
        art += _path(f"M{22 if y % 10 == 3 else 26} {y}h{10 if y % 10 == 3 else 6}", INK, 0.7)
    art += _path("M50 47V27m-4 6 4 -6 4 6M39 47h22M39 27h22", BLUE, 1.6)
    art += _text(97, 33, f"{10 * D['pull_travel']:g} mm", 16)
    art += _path("M66 27v45q0 7 11 7h31l29 15 31 16", RED, 2.2)
    art += _path("M87 79h12M121 86l10 5M147 101l10 7", TEAL, 4)
    art += _path("M170 110H198M183 92v13m-4 -5 4 5 4 -5", BLUE, 1.8)
    _save("string-pull", art, 220, 121)

    art = _path("M25 67H176", INK, 3.8) + _path("M25 67H176", KRAFT, 2)
    art += _path("M92 62H153", VIOLET, 2.2)
    art += _path("M92 57v9m61-9v9", "#FFCE40", 2.7)
    art += _path("M102 60v14m32-14v14", INK, 0.8)
    art += _path("M66 36v28q0 8 11 8H171", VIOLET, 2.2)
    art += _path("M151 72h12M125 72h12M90 72h13", TEAL, 4)
    art += _path("M171 65v9", "#FFCE40", 3)
    art += _path("M30 22q25-9 58 0h83", RED, 2)
    art += _path("M158 19q4-6 10-7l5 4q-5 1-9 6Z", "#9B630A", 0.9, "#FFCE40")
    art += _path("M176 13h20m-6-5 6 5-6 5M194 83h-18m5-5-5 5 5 5", BLUE, 1.7)
    art += _text(118, 107, "Ø ≤ 1 mm", 16)
    _save("elastic-pull", art, 220, 121)


def _steps():
    """Show the front and back before changing to the side view for the lifting test."""
    positions = _path("M15 20v8M15 24H205M205 20v8", BLUE, 1.3) + _text(110, 17, "19 cm")
    _save("pattern", positions + f'<g transform="translate(110 74)">{_hand("pattern")}</g>')
    cross = _text(110, 18, "5 ×   Ø 0,3 cm") + _path("M110 24L100 60", BLUE, 1.3)
    _save("pierce", f'<g transform="translate(110 74)">{_hand("pierce")}</g>' + cross)
    folds = _text(110, 17, "90°") + _path(
        "M202 33Q191 5 176 31l-2 -9m2 9 9 -3M169 33Q161 5 147 31l-2 -9m2 9 9 -3", TEAL, 2.4
    )
    _save("fold", f'<g transform="translate(110 74)">{_hand("fold")}</g>' + folds)
    for stage in ("guide", "thread", "return"):
        art = f'<g transform="translate(110 67)">{_hand(stage)}</g>'
        if stage == "guide":
            art += _path("M130 23V12M145 23V12M130 17H145M145 17H156", BLUE, 1.5) + _text(185, 22, "1,5 cm")
            art += _text(110, 128, "5 × 3", 14, TEAL)
        elif stage == "thread":
            art += _path("M16 20h82l-8 -6m8 6 -8 5M204 20h-83l8 -6m-8 6 8 5", RED, 2.4)
            art += _text(110, 128, "5 ×", 14, RED)
        else:
            art += _path("M130 23V12M190 23V12M130 17H190", BLUE, 1.4) + _text(96, 22, "6 cm")
            art += _path("M130 110v12M145 110v12M130 117H145", BLUE, 1.4) + _text(180, 123, "1,5 cm")
        _save(stage, art)
    flip = f'<g transform="translate(102 34) scale(.8)">{_hand("anchor")}</g><g transform="translate(102 109) scale(.8)">{_hand("back")}</g>'
    flip += _path("M190 30C221 30 221 103 190 103l7 -8m-7 8 9 5", TEAL, 2.7)
    _save("anchor", flip, 220, 146)
    release = f'<g transform="translate(110 33) scale(.8)">{_profile("A")}</g><g transform="translate(110 124) scale(.86)">{_profile("open")}</g>'
    release += _path("M166 64Q203 65 193 104l-6 -9m6 9 9 -6", TEAL, 2.7)
    _save("release", release)
    for stage, grip in [("fingers", "A"), ("opposition", "B")]:
        art = f'<g transform="translate(110 43)">{_ball(0, 10 * D["ball_height"])}{_profile(grip)}</g>'
        art += _path("M12 108H208", INK, 1.6) + _text(21, 27, grip, 18, TEAL)
        art += _path("M194 96V57l-6 7m6 -7 6 7", BLUE, 2.5) + _text(175, 88, "2 cm")
        _save(stage, art, 220, 116)


def main() -> None:
    """Prepare the guides, cover and sheet together using the local measurements."""
    Path("drawings/generated").mkdir(exist_ok=True)
    _sheet()
    _steps()
    _wrist_grip()
    _pull_figures()
    cover = '<path data-map="hide" d="M0 0H250V175H0Z" stroke="#C8E4F2" stroke-width="0" fill="#C8E4F2"/>'
    cover += _path(
        "M115 94Q104 145 52 159M135 64Q141 23 203 15M135 84Q157 28 218 29M135 104Q155 157 199 160M135 124Q145 148 161 162",
        RED,
        2,
    )
    cover += f'<g transform="translate(125 94)">{_hand("cover")}</g>' + _ball(54, 39)
    _save("cover", cover, 250, 175)


if __name__ == "__main__":
    main()
