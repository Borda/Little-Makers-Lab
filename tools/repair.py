"""Repair faults that need no judgement, so that nobody spends time or tokens on them.

Usage: repair.py <lab or chapter> ...

Sets the label font, cuts dashed strokes into real segments and puts the right picture before each supply in every
language. Skips a stroke it cannot follow exactly, such as an arc, and names it. Run `artwork.py check` afterwards.
"""

import math
import re
import sys
from itertools import pairwise

import artwork
from typeset import MARKS

NUMBER = r"-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?"
NEED = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Q": 4, "Z": 0}


def curve(points: list[tuple[float, ...]]) -> list[tuple[float, ...]]:
    """Sample a quadratic or cubic Bezier curve."""
    rows = []
    for i in range(1, 25):
        level, t = points, i / 24
        while len(level) > 1:
            level = [tuple(a + (b - a) * t for a, b in zip(p, q, strict=True)) for p, q in pairwise(level)]
        rows.append(level[0])
    return rows


def lines(d: str) -> list[list[tuple[float, ...]]]:
    """Turn path data into polylines.

    Raise ValueError for a command that is not covered.
    """
    if re.search(r"[^MLHVCQZmlhvcqz\d\s,.e+-]", d):
        raise ValueError("unsupported command")
    out: list[list[tuple[float, ...]]] = []
    at: tuple[float, ...] = (0.0, 0.0)
    start: tuple[float, ...] = (0.0, 0.0)
    for command, body in re.findall(r"([MLHVCQZmlhvcqz])([^MLHVCQZmlhvcqz]*)", d):
        kind, relative = command.upper(), command.islower()
        values = [float(v) for v in re.findall(NUMBER, body)]
        need = NEED[kind]
        if kind == "Z":
            out[-1].append(start)
            at = start
            continue
        if not values or len(values) % need:
            raise ValueError("odd numbers")
        for i in range(0, len(values), need):
            v = values[i : i + need]
            ox, oy = at if relative else (0.0, 0.0)
            if kind == "H":
                points = [(v[0] + ox, at[1])]
            elif kind == "V":
                points = [(at[0], v[0] + oy)]
            else:
                points = [(v[j] + ox, v[j + 1] + oy) for j in range(0, need, 2)]
            if kind == "M" and i == 0:
                at = start = points[0]
                out.append([at])
                continue
            if not out or out[-1][-1] != at:
                out.append([at])
            out[-1] += curve([at, *points]) if kind in "CQ" else points
            at = points[-1]
    return out


def segments(row: list[tuple[float, ...]], on: float, off: float) -> str:
    """Cut one polyline into real dashes that start and end on its ends."""
    total = sum(math.dist(a, b) for a, b in pairwise(row))
    if total <= on:
        return "M" + "L".join(f"{x:.4g} {y:.4g}" for x, y in row)
    count = max(2, round((total + off) / (on + off)))
    scale = total / (count * on + (count - 1) * off)
    on, off = on * scale, off * scale
    parts, run = [], 0.0
    spans = [(i * (on + off), i * (on + off) + on) for i in range(count)]
    walked: list[tuple[float, float, tuple[float, ...], tuple[float, ...]]] = []
    for a, b in pairwise(row):
        walked.append((run, run + math.dist(a, b), a, b))
        run = walked[-1][1]

    def point(s: float) -> tuple[float, ...]:
        for low, high, a, b in walked:
            if s <= high + 1e-6 and high > low:
                t = min(1, max(0, (s - low) / (high - low)))
                return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        return row[-1]

    for low, high in spans:
        inner = [b for _, end, _, b in walked if low + 1e-6 < end < high - 1e-6]
        parts.append("M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in [point(low), *inner, point(high)]))
    return "".join(parts)


def attribute(tag: str, name: str, default: str = "0") -> str:
    """Read one attribute of a tag."""
    found = re.search(rf'(?<![\w-]){name}="([^"]*)"', tag)
    return found[1] if found else default


def shape(tag: str) -> str:
    """Return path data with the outline of a line, polyline, rectangle or path."""
    kind = tag[1:].split(None, 1)[0]
    if kind == "path":
        return attribute(tag, "d", "")
    if kind == "line":
        return "M{} {}L{} {}".format(*(attribute(tag, n) for n in ("x1", "y1", "x2", "y2")))
    if kind in ("polyline", "polygon"):
        return "M" + attribute(tag, "points", "") + ("Z" if kind == "polygon" else "")
    if kind == "rect" and not float(attribute(tag, "rx")):
        x, y, w, h = (float(attribute(tag, n)) for n in ("x", "y", "width", "height"))
        return f"M{x} {y}H{x + w}V{y + h}H{x}Z"
    if kind == "circle":
        x, y, r = (float(attribute(tag, n)) for n in ("cx", "cy", "r"))
        ring = [(x + r * math.cos(k * math.pi / 36), y + r * math.sin(k * math.pi / 36)) for k in range(73)]
        return "M" + "L".join(f"{a:.3f} {b:.3f}" for a, b in ring)
    raise ValueError(kind)


def dashes(tag: str) -> str:
    """Replace one dashed element by its fill, if any, and real segments."""
    pattern = [float(v) for v in re.findall(NUMBER, attribute(tag, "stroke-dasharray", ""))]
    if not pattern:
        raise ValueError("no pattern")
    on, off = pattern[0], pattern[1] if len(pattern) > 1 else pattern[0]
    if len(pattern) > 2:
        raise ValueError("long pattern")
    d = "".join(segments(row, on, off) for row in lines(shape(tag)) if len(row) > 1)
    keep = [
        f'{name}="{attribute(tag, name, "")}"'
        for name in ("stroke", "stroke-width", "transform", "opacity", "stroke-opacity", "data-map", "class", "id")
        if attribute(tag, name, "")
    ]
    line = f'<path d="{d}" fill="none" stroke-linecap="butt" ' + " ".join(keep) + "/>"
    fill = attribute(tag, "fill", "inherit")
    if fill in ("none", "inherit"):
        return line
    body = re.sub(r'\s(?:stroke[\w-]*|id)="[^"]*"', "", tag)
    return body.replace("/>", ' stroke="none"/>') + "\n" + line


def font(match: re.Match[str]) -> str:
    """Give a label the font the printed book uses."""
    if "Noto Sans" in match[0]:
        return match[0]
    tag = re.sub(r'\sfont-family="[^"]*"', "", match[0])
    return tag.replace("<text", '<text font-family="Noto Sans, sans-serif"', 1)


def drawing(source: str, name: str = "") -> str:
    """Repair the fonts and dashes of one SVG."""

    def stroke(match: re.Match[str]) -> str:
        try:
            return dashes(match[0])
        except (ValueError, IndexError) as error:
            print("SKIP", name, error, match[0][:70])
            return match[0]

    source = re.sub(r"<text\b[^>]*>", font, source)
    return re.sub(r"<(?:path|line|rect|circle|polyline|polygon)\b[^>]*stroke-dasharray=[^>]*/>", stroke, source)


def _picture(words: str) -> list[str]:
    """Return the pictures that suit the first known word."""
    words = artwork.PORTION.sub("", words)
    hits = [(found.start(), mark) for stem, mark in artwork._supplies() if (found := stem.search(words))]
    return [mark for start, mark in hits if start == min(hits)[0]]


def pictures(texts: dict[str, str], source: str = "cs") -> dict[str, str]:
    """Correct the picture before each supply in the source text and at the same place in every translation."""
    marks = re.compile(
        "|".join(sorted(map(re.escape, set(MARKS.values()) - {MARKS["actions/adult"]}), key=len, reverse=True))
    )
    lines = {code: text.split("\n") for code, text in texts.items()}
    rows = {code: [i for i, line in enumerate(text) if re.match(r"\s*- item: ", line)] for code, text in lines.items()}
    if len({len(found) for found in rows.values()}) != 1:
        raise ValueError("the lists differ in length")
    for n, row in enumerate(rows[source]):
        spots = {code: list(marks.finditer(lines[code][rows[code][n]])) for code in lines}
        if len({len(found) for found in spots.values()}) != 1:
            continue  # The check reports this row. Which picture is missing needs judgement.
        ends = [found.start() for found in spots[source][1:]] + [len(lines[source][row])]
        wanted = [_picture(lines[source][row][spot.end() : end]) for spot, end in zip(spots[source], ends, strict=True)]
        for code, found in spots.items():
            line = lines[code][rows[code][n]]
            for spot, old, good in reversed(list(zip(found, spots[source], wanted, strict=True))):
                if good and old[0] not in good:
                    line = line[: spot.start()] + good[0] + line[spot.end() :]
            lines[code][rows[code][n]] = line
    return {code: "\n".join(text) for code, text in lines.items()}


def main() -> None:
    """Repair the named labs and print what changed."""
    for slug in sys.argv[1:]:
        folder = artwork.LABS / slug
        if not folder.is_dir():
            folder = artwork.LABS.parent / "chapters" / slug
        if not folder.is_dir():
            raise SystemExit(f"No lab or chapter named {slug}")
        for path in sorted((folder / "drawings").glob("*.svg")):
            before = path.read_text(encoding="utf-8")
            after = drawing(before, f"{slug}/{path.name}")
            if after != before:
                path.write_text(after, encoding="utf-8")
                print("REPAIRED", f"{slug}/{path.name}")
        paths = {path.stem: path for path in (folder / "langs").glob("*.yaml")}
        texts = {code: path.read_text(encoding="utf-8") for code, path in paths.items()}
        for code, text in pictures(texts).items():
            if text != texts[code]:
                paths[code].write_text(text, encoding="utf-8")
                print("REPAIRED", f"{slug}/langs/{code}.yaml")


if __name__ == "__main__":
    main()
