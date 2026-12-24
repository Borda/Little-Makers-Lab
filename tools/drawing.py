"""Compose step pictures from shared symbols and simple marks.

Emits plain SVG that stays easy to edit by hand.
A short script imports this module, draws and saves:

    from drawing import dim, panel, save, sym
    save("ruler-seesaw", "build-1", 400, 220, "Balance", [panel(0, 0, 400, 220), sym("hands/press", 200, 90)])
"""

import math

import artwork
from repair import lines, segments

INK, TEAL, GOLD, BLUE, RED, PANEL, TABLE = "#153449", "#066E69", "#FAC151", "#1C62A4", "#BC3B25", "#EFF6F9", "#B9CDD5"
CARD, WHITE = "#E9C08A", "#FFFFFF"


def sym(name, x, y, s=1.0, r=0, flip=False):
    """Place a shared symbol.

    A hand or tool lands with its contact point on x, y.
    """
    turn = f" rotate({r:g})" if r else ""
    size = f" scale({-s if flip else s:g} {s:g})" if flip or s != 1 else ""
    return f'<g data-symbol="{name}" transform="translate({x:g} {y:g}){turn}{size}">\n<!-- end {name} -->\n</g>'


# The tip of each writing tool from the point its symbol is placed by, and how far up the tool the fingers move.
TOOLS = {
    "supplies/pencil": ((0, 0), 0),
    "scene/pencil-red": ((0, 0), 0),
    "scene/pencil-blue": ((0, 0), 0),
    "supplies/pen": ((-27, 26), 4),
    "supplies/crayon": ((-26, 25), 2),
    "supplies/paintbrush": ((-28, 27), 17),
    "scene/paintbrush": ((0, 0), 17),
}


def place(x, y, turn, size, flip):
    """Write one placement of a symbol."""
    return f"translate({x:.5g} {y:.5g}) rotate({turn:.4g}) scale({-size if flip else size:.3g} {size:.3g})"


def moved(x, y, turn, size, flip):
    """Mirror, scale and turn an offset."""
    x, y, a = (-x if flip else x) * size, y * size, math.radians(turn)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def write(x, y, s=0.9, lean=0, flip=False, tool="supplies/pencil"):
    """Draw a hand that writes with its tip at x, y.

    lean turns hand and tool. flip brings the arm from the left.
    """
    offset, up = TOOLS[tool]
    small = 0.8 * s
    dx, dy = moved(*offset, lean, small, flip)
    ux, uy = moved(0.707 * up * small, -0.707 * up * small, lean, 1, flip)
    # The drawn tool leans by 45 degrees and the hand holds it at 48.
    hand = place(x + ux, y + uy, lean - 3 if flip else lean + 3, s, flip)
    layers = (("hands/write", hand), (tool, place(x - dx, y - dy, lean, small, flip)), ("hands/write-front", hand))
    return "\n".join(f'<g data-symbol="{name}" transform="{spot}">\n<!-- end {name} -->\n</g>' for name, spot in layers)


def held(pose, things, x, y, s=1.0, r=0, flip=False):
    """Draw the things between the back and the front layer of a hand: grip, grab or edge."""
    front = {"grip": "grip-fingers", "grab": "grab-front", "edge": "edge-front"}[pose]
    return [sym(f"hands/{pose}", x, y, s, r, flip), *things, sym(f"hands/{front}", x, y, s, r, flip)]


def step(n, x, y):
    """Place the numbered mark of a step."""
    return sym(f"step/{n}", x, y)


def path(d, stroke=INK, w=3, fill="none", dash="", extra=""):
    """Draw one path.

    A dash such as 6 5 cuts it into real segments.
    """
    if dash:
        on, off = map(float, dash.split())
        d = "".join(segments(row, on, off) for row in lines(d))
        extra += ' stroke-linecap="butt"'
    line = f' stroke="{stroke}" stroke-width="{w:g}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{line}{extra}/>'


def rect(x, y, w, h, fill, r=0, stroke=INK, sw=3):
    """Draw a rectangle."""
    line = f' stroke="{stroke}" stroke-width="{sw:g}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"{line}/>'


def circle(x, y, r, fill, stroke=INK, sw=3):
    """Draw a circle."""
    line = f' stroke="{stroke}" stroke-width="{sw:g}"' if stroke else ""
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}"{line}/>'


def panel(x, y, w, h):
    """Draw the light background of one picture."""
    return rect(x, y, w, h, PANEL, 10, None)


def text(x, y, value, role="", size=29, anchor="middle", fill=INK):
    """Print a number with its role: measure, count, reading or part."""
    tag = f' data-role="{role}"' if role else ""
    return (
        f'<text{tag} x="{x:g}" y="{y:g}" text-anchor="{anchor}" fill="{fill}" font-family="Noto Sans, sans-serif" '
        f'font-weight="bold" font-size="{size:g}">{value}</text>'
    )


def dim(x1, y1, x2, y2, value, tx, ty, size=29, anchor="middle", tick=6):
    """Draw a length: a blue line with two ends and its number."""
    a = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
    dx, dy = tick * math.cos(a), tick * math.sin(a)
    d = (
        f"M{x1:.4g} {y1:.4g}L{x2:.4g} {y2:.4g}M{x1 - dx:.4g} {y1 - dy:.4g}L{x1 + dx:.4g} {y1 + dy:.4g}"
        f"M{x2 - dx:.4g} {y2 - dy:.4g}L{x2 + dx:.4g} {y2 + dy:.4g}"
    )
    return group([path(d, BLUE, 3), text(tx, ty, value, "measure", size, anchor, BLUE)], ' data-role="dimension"')


def arrow(x1, y1, x2, y2, stroke=TEAL, w=5, head=11):
    """Draw a movement arrow."""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 - head * math.cos(a + k), y2 - head * math.sin(a + k)) for k in (0.6, -0.6)]
    return path(
        f"M{x1:.4g} {y1:.4g}L{x2:.4g} {y2:.4g}M{p[0][0]:.4g} {p[0][1]:.4g}L{x2:.4g} {y2:.4g}L{p[1][0]:.4g} {p[1][1]:.4g}",
        stroke,
        w,
    )


def group(lines, attrs=""):
    """Join items into one group."""
    body = "\n".join("  " + row for item in lines for row in item.splitlines())
    return f"<g{attrs}>\n{body}\n</g>"


def at(x, y, lines, s=1.0, r=0):
    """Place a finished scene again, for example small in the walkthrough."""
    extra = (f" rotate({r:g})" if r else "") + (f" scale({s:g})" if s != 1 else "")
    return group(lines, f' transform="translate({x:g} {y:g}){extra}"')


def svg(w, h, title, lines):
    """Return a whole picture with current shared symbols."""
    body = "\n".join("  " + row for item in lines for row in item.splitlines())
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" stroke-linecap="round" stroke-linejoin="round">'
    )
    return artwork.synced(f"{head}\n  <title>{title}</title>\n{body}\n</svg>\n")


def save(slug, name, w, h, title, lines):
    """Write one drawing of a lab."""
    (artwork.LABS / slug / "drawings" / f"{name}.svg").write_text(svg(w, h, title, lines), encoding="utf-8")
