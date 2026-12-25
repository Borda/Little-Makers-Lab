"""Draw the full-size hand pattern and the opening picture.

Purpose: Keep the outline, folds, pull paths and holes of the finished hand on the full-size
    cutting sheet identical to the parts that the local Blender scene measures.
Scope: Work from the centimetre data of the lab. The x axis follows the ribs of the front layer
    and the y axis follows the fingers. The thumb folds along an oblique line. The drawings of
    the building steps are fixed files beside the generated ones.
Usage: The shared builder runs this script in an isolated copy of the lab before Blender starts.
Outputs: Write the cutting sheet and the opening to drawings/generated and the outlines to
    out/shape.json for the scene.
Failure: Missing dimensions and file errors propagate to the calling build.
Used by: The mechanical hand guide in both editions and the scene in mechanical_hand.py.
"""

import json
from math import cos, hypot, radians, sin
from pathlib import Path

INK = "#153449"
BLUE = "#1C62A4"
RED = "#BC3B25"
TEAL = "#00736D"
VIOLET = "#6D3495"
PAPER = "#FFFAEF"


def _go(point, *moves):
    """Add scaled vectors to a point."""
    x, y = point
    for (dx, dy), size in moves:
        x, y = x + dx * size, y + dy * size
    return x, y


def _soften(points, radii):
    """Replace each corner that has a radius with a short curve made of straight cuts."""
    out = []
    for i, (point, radius) in enumerate(zip(points, radii, strict=True)):
        if not radius:
            out.append(point)
            continue
        ends = []
        for other in (points[i - 1], points[(i + 1) % len(points)]):
            dx, dy = other[0] - point[0], other[1] - point[1]
            ends.append(_go(point, ((dx, dy), min(radius / hypot(dx, dy), 0.5))))
        for k in range(7):
            t = k / 6
            out.append(
                tuple(
                    (1 - t) ** 2 * a + 2 * t * (1 - t) * p + t * t * b
                    for a, p, b in zip(ends[0], point, ends[1], strict=True)
                )
            )
    # Neighbouring curves may meet in one point.
    return [p for p, q in zip(out, [out[-1], *out[:-1]], strict=True) if hypot(p[0] - q[0], p[1] - q[1]) > 1e-6]


def _digit(root, fold, normal, axis, segments, d, corners, tip, exit_at):
    """Describe one digit: two panels, both folds, three straws, the hole and the band ends."""
    slope = axis[0] * normal[0] + axis[1] * normal[1]
    side = (axis[1], -axis[0]) if axis[1] * fold[0] - axis[0] * fold[1] > 0 else (-axis[1], axis[0])
    second = _go(root, (axis, segments[0] / slope))
    end = _go(second, (axis, segments[1] / slope))
    middle = (corners[2] + tip) / 2
    # The second fold stays parallel to the first, so both joints push the same way.
    lean = side[0] * fold[0] + side[1] * fold[1]
    left, right = _go(second, (fold, -middle / 2 / lean)), _go(second, (fold, middle / 2 / lean))
    panels = [
        [corners[0], corners[1], right, left],
        _soften([left, right, _go(end, (side, tip / 2)), _go(end, (side, -tip / 2))], [0, 0, tip * 0.55, tip * 0.55]),
    ]
    stops = [-d["guide_offset"], segments[0] / slope / 2, segments[0] / slope + d["guide_tip"]]
    past = segments[0] / slope + d["anchor"]
    return {
        "root": root,
        "fold": fold,
        "normal": normal,
        "axis": axis,
        "segments": segments,
        "panels": panels,
        "folds": [[corners[0], corners[1]], [left, right]],
        "guides": [_go(root, (axis, s)) for s in stops],
        "hole": _go(root, (axis, -exit_at)),
        "knot": _go(end, (axis, -0.7)),
        "band": [_go(root, (axis, past - d["elastic"])), _go(root, (axis, past))],
    }


def shape(d):
    """Return the palm with its arm and the five digits, thumb first, in the frame of the fingers."""
    half = d["finger"] / 2
    fingers = [
        _digit(
            (x, 0),
            (1, 0),
            (0, 1),
            (0, 1),
            segments,
            d,
            [(x - half, 0), (x + half, 0), d["finger"]],
            d["fingertip"],
            d["exit"],
        )
        for x, *segments in d["fingers"]
    ]
    a, t, lean = (radians(d[key]) for key in ("thumb_fold", "thumb_axis", "lean"))
    fold, normal, axis = (cos(a), -sin(a)), (-sin(a), -cos(a)), (cos(t), sin(t))
    foot = _go(d["centre"], (normal, d["reach"]))
    web, notch = _go(foot, (fold, -d["crease"][0])), _go(foot, (fold, d["crease"][1]))
    root = _go(foot, (fold, (d["crease"][1] - d["crease"][0]) / 2))
    wide, tip = d["thumb_widths"]
    thumb = _digit(root, fold, normal, axis, [d["thumb_segment"]] * 2, d, [web, notch, wide], tip, d["thumb_exit"])
    down, across = (sin(lean), -cos(lean)), (cos(lean), sin(lean))
    wrist = _go(notch, (across, d["arm"]))
    edge = d["fingers"][-1][0] + half
    palm = _soften(
        [
            (-edge, 0),
            (edge, 0),
            (edge + 0.35, -2),
            (edge + 0.15, -5),
            wrist,
            _go(wrist, (down, d["arm_length"])),
            _go(notch, (down, d["arm_length"])),
            notch,
            web,
            (-edge - 0.15, -2.6),
        ],
        [0, 0, 1.5, 1, 1.2, 0.95, 0.95, 0, 0, 2.2],
    )

    def strip(low, high, left, right):
        """Return a rectangle along the arm, measured down from the notch and across from the thumb side."""
        return [_go(notch, (down, s), (across, t)) for s, t in ((low, left), (low, right), (high, right), (high, left))]

    broad, long = d["brace"]
    bottom, side = d["arm_length"] - d["brace_end"], d["arm"] - broad
    half = d["wrap_tape"] / 2
    reach, tall = d["end_tape"]
    return {
        "palm": palm,
        "digits": [thumb, *fingers],
        "brace": strip(bottom - long, bottom, side, d["arm"]),
        "wraps": [strip(s - half, s + half, 0, d["arm"]) for s in d["wraps"]],
        "end_tape": strip(bottom - long - tall / 2, bottom - long + tall / 2, side - 0.3, side - 0.3 + reach),
    }


def outline(form):
    """Join the palm and the digits into the single line that the scissors follow."""
    palm = form["palm"]
    thumb, *fingers = form["digits"]
    path = []
    for finger in fingers:
        first, second = finger["panels"]
        path += [first[0], first[3], *reversed(second[2:]), first[2], first[1]]
    path += palm[2:]
    at = path.index(thumb["folds"][0][1])
    first, second = thumb["panels"]
    return path[: at + 1] + [first[2], *second[2:], first[3]] + path[at + 1 :]


class Page:
    """Turn the hand on the page so that its arm points straight down."""

    def __init__(self, d, x, y, scale=10.0, turn=None, mirror=False):
        """Keep the place of the origin of the hand and the millimetres or units per centimetre."""
        angle = radians(d["lean"] if turn is None else turn)
        self.c, self.s = cos(angle), sin(angle)
        self.x, self.y, self.scale, self.side = x, y, scale, -1 if mirror else 1

    def __call__(self, point):
        """Return the place of one point on the page."""
        x, y = point
        return (
            self.x + self.side * self.scale * (x * self.c + y * self.s),
            self.y - self.scale * (y * self.c - x * self.s),
        )

    def line(self, points, close=False):
        """Write a polyline."""
        return "M" + "L".join("{:.2f} {:.2f}".format(*self(p)) for p in points) + ("Z" if close else "")

    def strip(self, start, end, width):
        """Write a rectangle around the line between two points of the hand."""
        length = hypot(end[0] - start[0], end[1] - start[1])
        side = ((start[1] - end[1]) / length, (end[0] - start[0]) / length)
        corners = [_go(p, (side, k * width / 2)) for p, k in ((start, 1), (end, 1), (end, -1), (start, -1))]
        return self.line(corners, True)


def ribs(d):
    """Trace three parallel lines with arrowheads that show how the ribs of the front layer run."""
    x, y = d["ribs_mark"]
    lines = [[(x - half, y + step), (x + half, y + step)] for half, step in ((1.3, 0.4), (2, 0), (1.3, -0.4))]
    heads = [[(x + k * 1.65, y + 0.25), (x + k * 2, y), (x + k * 1.65, y - 0.25)] for k in (-1, 1)]
    return lines + heads


def dashes(ends, count):
    """Cut a fold line into separate strokes that survive the conversion to PDF."""
    (ax, ay), (bx, by) = ends
    cuts = [((k + 0.25) / count, (k + 0.75) / count) for k in range(count)]
    return [[(ax + (bx - ax) * t, ay + (by - ay) * t) for t in cut] for cut in cuts]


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
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{label}</text>'
    )


def _path(commands, colour=INK, weight=1, fill="none"):
    """Keep line weight independent of the enclosing group."""
    return f'<path d="{commands}" stroke="{colour}" stroke-width="{weight}" fill="{fill}"/>'


def _hand(d, form, page, sheet):
    """Draw the printed side with folds, straws and holes.

    The opening adds strings and tape.
    """
    result = _path(page.line(outline(form), True), RED, 0.5 if sheet else 1.1, PAPER)
    for digit in form["digits"]:
        for ends in digit["folds"]:
            result += "".join(_path(page.line(cut), INK, 0.5 if sheet else 1) for cut in dashes(ends, 7))
        hole, axis, side = digit["hole"], digit["axis"], (-digit["axis"][1], digit["axis"][0])
        if sheet:
            cross = "".join(page.line([_go(hole, (v, -0.3)), _go(hole, (v, 0.3))]) for v in (axis, side))
            result += _path(cross, INK, 0.45)
        else:
            x, y = page(hole)
            result += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{5 * d["hole"]}" fill="{INK}"/>'
            result += _path(page.line([hole, digit["knot"]]), RED, 2)
        for centre in digit["guides"]:
            ends = [_go(centre, (axis, k * d["guide"] / 2)) for k in (-1, 1)]
            straw = page.strip(*ends, d["diameter"])
            result += _path(straw, TEAL, 0.35 if sheet else 0.9, "#82DFCF" if sheet else "#29BCB1")
            if not sheet:
                ends = [_go(centre, (side, k * 0.7)) for k in (-1, 1)]
                result += _path(page.strip(*ends, 0.48), "#9B630A", 0.6, "#FFCE40")
        if not sheet:
            wide = d["fingertip"] / 2 - 0.05
            ends = [_go(digit["knot"], (side, k * wide)) for k in (-1, 1)]
            result += _path(page.strip(*ends, 0.5), "#9B630A", 0.6, "#FFCE40")
    if not sheet:
        for wrap in form["wraps"]:
            result += _path(page.line(wrap, True), "#9B630A", 0.6, "#FFCE40")
    return result + _path("".join(page.line(row) for row in ribs(d)), INK, 0.6 if sheet else 1.1)


def _sheet(d, form):
    """Lay the hand beside the calibration square and three real-size samples."""
    page = Page(d, 112, 100)
    art = _hand(d, form, page, True)
    art += _path("M27 200h50v50h-50Z", INK, 0.45) + _text(52, 227, "5 × 5 cm", 5.2)
    art += _path(f"M190 48v{10 * d['length']}", RED, d["cord"] * 10) + _text(184, 42, f"{d['length']} cm", 5.1)
    art += _path(f"M176 188v{10 * d['elastic']}", VIOLET, 1.9) + _text(162, 220, f"{d['elastic']} cm", 5.1)
    art += _path("M36 60h10v5h-10Z", TEAL, 0.45, "#82DFCF") + _text(41, 55, "1 cm", 5.1)
    _save("template", art, 210, 297)


def _ball(x, y, size):
    """Draw the irregular silhouette and creases of the crumpled test sheet."""
    return (
        f'<g transform="translate({x} {y}) scale({size})">'
        + _path("M-28 -8L-19 -22 -8 -27 8 -29 18 -22 27 -12 29 5 24 16 11 26 -6 29 -21 20 -29 10Z", INK, 1.2, "#FFFAEF")
        + _path(
            "M-25 -9L-8 -4 1 -18 13 -9 24 -13M-8 -4L-12 9 2 17 10 5 25 12M-12 9L-23 13M8 -27L1 -18M2 17L-5 27M13 -9L10 5",
            "#7992AB",
            1.3,
        )
        + "</g>"
    )


def main() -> None:
    """Prepare the outlines, the opening and the sheet from the same local measurements."""
    d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    form = {**shape(d), "ribs": ribs(d)}
    Path("out/shape.json").write_text(json.dumps(form), encoding="utf-8")
    Path("drawings/generated").mkdir(exist_ok=True)
    _sheet(d, form)
    cover = '<path data-map="hide" d="M0 0H250V175H0Z" stroke="#C8E4F2" stroke-width="0" fill="#C8E4F2"/>'
    # Lay the hand on its side so that the whole arm fits beside the ball.
    page = Page(d, 163, 66, 8.6, d["lean"] + 62)
    # The strings leave the back of the hand, so draw them and their two tabs first.
    long, wide = d["tab_size"]
    for digits, (x, y) in ((form["digits"][1:], (6, -3.4)), (form["digits"][:1], (5.6, -7))):
        cover += "".join(_path(page.line([digit["hole"], (x, y)]), RED, 2) for digit in digits)
        cover += _path(page.strip((x, y), (x + long, y), wide), "#9B630A", 0.8, "#FFCE40")
    cover += _hand(d, form, page, False) + _ball(202, 137, 0.86)
    _save("cover", cover, 250, 175)


if __name__ == "__main__":
    main()
