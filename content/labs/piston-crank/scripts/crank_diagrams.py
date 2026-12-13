"""Draw the crank parts at print scale and show their order at each joint.

Purpose: Give the child a matching set of part outlines, full assembly views and trial positions.
Scope: Read centimetres from out/geometry.json and work in millimetres. Use the same crank
    angle and pin coordinates as the Blender model on the opening. The separated layers in the
    two joint drawings show insertion order with extra space between the layers for clarity.
Usage: The builder runs this script in a temporary working copy before model and PDF creation.
Outputs: Write SVG artwork to drawings/generated in the working copy only.
Failure: Let missing measurements, impossible geometry and file failures reach the builder.
Used by: Both languages and both editions of the piston and crank construction guide.
"""

import json
from math import atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path

d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
folder = Path("drawings/generated")
folder.mkdir(parents=True, exist_ok=True)
ink = "#153449"
navy = "#1C62A4"
gold = "#FAC151"
card = "#F2D39F"
teal = "#41B6AC"
poppy = "#F4704E"
sky = "#68AEF1"
cream = "#FFFAEF"
cut = "#BC3B25"
hole_colours = {"O": "#1C62A4", "A": "#066E69", "B": "#94335F"}
W, H = [10 * i for i in d["board"]]
C, R, P, G = [(10 * x, 10 * y) for x, y in (d["crank"], d["rod"], d["piston"], d["rail"])]
S = 10 * d["spacer"]
O = 10 * d["origin"]
A, B = [10 * i for i in d["offsets"]]
gap = 5 * d["channel"]
inset = 10 * d["rod_inset"]
length = R[0] - 2 * inset
pin = 10 * d["piston_inset"]
fish_mark = W - 10 * d["fish_from_right"]


def _save(name, w, h, body, weight=1.6):
    """Match the A4 outline dimensions and preserve the aspect of step artwork."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" '
        f'fill="none" stroke="{ink}" stroke-width="{weight}" stroke-linejoin="round" stroke-linecap="round">{body}</svg>\n'
    )
    (folder / f"{name}.svg").write_text(svg, encoding="utf-8")


def _text(x, y, label, size=17, colour=navy):
    """Set each label in the same print family even in the standalone template."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{colour}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{label}</text>'
    )


def _path(line, colour=ink, weight=1.6):
    """Use a separate stroke for each measured span and extension line."""
    return f'<path d="{line}" stroke="{colour}" stroke-width="{weight}"/>'


def _part(x, y, size, fill, holes=(), edge=ink):
    """Place a whole part by its left edge and centreline and mark its punch points."""
    w, h = size
    face = f'<rect x="{x}" y="{y - h / 2}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}"/>'
    for pos in holes:
        face += f'<circle cx="{x + pos}" cy="{y}" r="1.6" fill="{ink}" stroke="none"/>'
    return face


def _head(x, y):
    """Show the gold dome of a fastener with a small highlight."""
    return (
        f'<circle cx="{x}" cy="{y}" r="4.3" fill="{gold}" stroke-width="1.2"/>'
        f'<circle cx="{x - 1.1}" cy="{y - 1.2}" r="1.35" fill="white" stroke="none"/>'
    )


def _rim(x, y, mark, radius=5.8, weight=1.8):
    """Keep the original centre or rivet head inside its matching reference ring."""
    return (
        f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="white" stroke-width="{weight * 1.65}"/>'
        f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="{hole_colours[mark]}" stroke-width="{weight}"/>'
    )


def _left_mark(x, y, mark, label_x, label_y, size=17):
    """Connect a mark outside the part to the actual hole, even when the holes are close."""
    colour = hole_colours[mark]
    return (
        _rim(x, y, mark)
        + _path(f"M{label_x + size * 0.43} {label_y - size / 3}L{x - 6} {y}", colour, 1.25)
        + _text(label_x, label_y, mark, size, colour)
    )


def _hand(x, y, scale=1, sleeve="#FF7C15"):
    """Give adult assembly an orange sleeve and child movement a teal sleeve."""
    return (
        f'<g transform="translate({x} {y}) scale({scale})" stroke-width="1.7">'
        f'<path d="M37 -16l-12 2 -1 15 13 3Z" fill="{sleeve}"/>'
        '<path d="M25 -12C18 -15 13 -15 8 -11L0 -5C-3 -3 -1 1 2 0L10 -5 '
        '3 2C0 5 4 8 7 6L14 0C18 4 22 3 26 0Z" fill="#FFCE91"/>'
        '<path d="M30 -12l-1 12" stroke="#FFF1DA"/></g>'
    )


def _parts(sheet):
    """Arrange seven pieces on the template and repeat the same order in the tracing step."""
    edge = cut
    crank = _part(0, 0, C, cream if sheet else poppy, (C[0] / 2, C[0] / 2 + A, C[0] / 2 + B), edge)
    art = crank
    for mark, offset in zip("OAB", (0, A, B)):
        x = C[0] / 2 + offset
        art += _text(x, -14, mark, 5 if sheet else 14.5, hole_colours[mark])
        art += _rim(x, 0, mark, 3.5, 0.65 if sheet else 1.8)
    art += _part(0, 36, R, cream if sheet else gold, (inset, R[0] - inset), edge)
    art += _part(0, 79, P, cream if sheet else sky, (pin,), edge)
    for i in (0, 1):
        art += _part(85 + 28 * i, 79, (S, S), cream if sheet else card, (S / 2,), edge)
        art += _part(0, 121 + 30 * i, G, cream if sheet else teal, (), edge)
    if sheet:
        for x, y, shape in [(25, 2, C), (60, 38, R), (44, 81, P), (75, 123, G), (75, 153, G)]:
            art += _text(x, y, f"{shape[0] / 10:g} × {shape[1] / 10:g} cm", 5)
        art += _text(107, 95, "1,5 × 1,5 cm", 5)
        art += _text(122, -5, "OA = 1,5 cm", 5) + _text(122, 5, "OB = 3 cm", 5)
    return art


_save(
    "template",
    210,
    297,
    '<g transform="translate(30 53)">'
    + _parts(True)
    + "</g>"
    + _part(80, 245, (50, 50), "none")
    + _text(105, 247, "5 × 5 cm", 5),
    0.45,
)
# The punch is held only over the workpiece. Tracing and labelling remain separate actions.
punch = (
    '<g transform="translate(130 30)">'
    '<path d="M0 26h46v10H0Z" fill="#AD7955"/>'
    '<path d="M3 20h40v6H3Z" fill="#F2D39F"/>'
    '<ellipse cx="22" cy="21" rx="3.3" ry="1.5" fill="#153449"/>'
    '<path d="M20 0h4v13l-2 7 -2 -7Z" fill="#C5D8E6"/>'
    '<rect x="17" y="-16" width="10" height="21" rx="3" fill="#6BA7D5"/>' + _hand(24, -4, 0.58) + "</g>"
)
_save("parts", 199, 190, '<g transform="translate(18 24)">' + _parts(False) + punch + "</g>")


def _board(rails=True):
    """Align the two strips on the right, with tape only along their outside edges."""
    art = _part(0, 0, (W, H), card, (O,)) + _path(f"M0 0H{W}", ink, 0.7)
    if rails:
        for sign in (-1, 1):
            art += _part(W - G[0], sign * (gap + G[1] / 2), G, teal)
            art += _part(W - G[0] + 1, sign * (gap + G[1]), (G[0] - 2, 14), gold)
    return art


def _joint(radius, angle):
    """Project the far end of the fixed-length rod onto the horizontal centre line."""
    x, y = O + radius * cos(radians(angle)), -radius * sin(radians(angle))
    return x, y, x + sqrt(length**2 - y**2)


def _crocodile(edge):
    """Keep the snout on the measured edge and the rest of the face clear of the joint."""
    return (
        f'<g transform="translate({edge} 0)" stroke-width="1.25">'
        '<path d="M-46 9V-5Q-43 -17 -35 -16Q-30 -16 -27 -10L-7 -10Q0 -10 0 -3V1'
        'L-27 4L-1 7Q0 15 -7 16H-35Q-44 15 -46 9Z" fill="#89C364"/>'
        '<path d="M-18 3l2 4 3 -5m4 0 2 4 2 -5" fill="#FFFAEF" stroke-width=".8"/>'
        '<ellipse cx="-35" cy="-7" rx="5.5" ry="6.3" fill="#FFFAEF"/>'
        f'<ellipse cx="-33.3" cy="-6.9" rx="2.1" ry="3.1" fill="{ink}" stroke="none"/>'
        f'<circle cx="-5.5" cy="-4.5" r="1.6" fill="{ink}" stroke="none"/>'
        "</g>"
    )


def _fish():
    """Set a fish beside the target tick and leave the upper rail clear for the trial."""
    return (
        f'<g transform="translate({fish_mark} {gap})" stroke-width="1.5">'
        '<path d="M0 1v18"/>'
        '<path d="M-8 9Q-14 3 -21 8l-5 -3v9l5 -3q7 5 13 -2Z" fill="#F4704E"/>'
        f'<circle cx="-11.7" cy="8.5" r="1.05" fill="{ink}" stroke="none"/>'
        "</g>"
    )


def _train(radius, angle, mounted=True):
    """Use one plan view throughout installation, trials and the vector opening."""
    x, y, joint = _joint(radius, angle)
    crank = _part(-C[0] / 2, 0, C, poppy, (C[0] / 2, C[0] / 2 + A, C[0] / 2 + B))
    piston = _part(joint - pin, 0, P, sky)
    rod = _part(-inset, 0, R, gold)
    tilt = degrees(atan2(-y, joint - x))
    face = (
        f'<g transform="translate({O} 0) rotate({-angle})">{crank}</g>'
        + (_head(O, 0) if mounted else "")
        + piston
        + _crocodile(joint - pin + P[0])
        + f'<g transform="translate({x} {y}) rotate({tilt})">{rod}</g>'
        + _head(x, y)
        + _head(joint, 0)
    )
    return face


base = _board(False)
base += _path(f"M0 -76V-90 M0 -84H{W} M{W} -90V-76 M-7 -70H-18 M-13 -70V70 M-7 70H-18", navy)
base += _text(W / 2, -90, "26 cm", 18) + f'<g transform="translate(-20 0) rotate(-90)">{_text(0, 0, "14 cm", 18)}</g>'
base += _path(f"M0 -6V-32 M0 -27H{O} M{O} -6V-32", navy)
base += _text(O / 2, -33, "6 cm", 18) + _rim(O, 0, "O") + _text(O, 21, "O", 18, hole_colours["O"])
_save("board", 307, 196, f'<g transform="translate(40 112)">{base}</g>')
rails = _board()
rails += _path(f"M90 -{gap}H107 M90 {gap}H107 M96 -{gap}V{gap}", navy)
rails += _text(46, 20, "4,2 cm")
rails += _part(158, 0, P, sky, (pin,)) + _path("M182 0H220 M212 -6L220 0L212 6", ink, 3)
_save("rails", 270, 150, f'<g transform="translate(5 75)">{rails}</g>')
_save("cover", 275, 154, '<g transform="translate(7 77)">' + _board() + _fish() + _train(B, 30) + "</g>")


def _layers(first):
    """Align the whole pieces below the adult-held rivet and label the exposed crank holes."""
    x, _, joint = _joint(A, 90)
    centre = joint if first else x
    if first:
        x = joint - length
    # Draw the complete loose parts in a flat oblique projection, with one common pin axis.
    if first:
        lower = _part(joint - pin, 0, P, sky, (pin,))
    else:
        lower = _part(-C[0] / 2, 0, C, poppy, (C[0] / 2, C[0] / 2 + A, C[0] / 2 + B))
        lower = f'<g transform="translate({x} {A}) rotate(-90)">{lower}</g>'

    # Once the right pin is fitted, pivot the complete piston assembly up with the rod.
    upper = _part(x - inset, 0, R, gold, (inset, R[0] - inset))
    if not first:
        upper = _part(x + length - pin, 0, P, sky) + upper + _head(x + length, 0)
    washer = _part(centre - S / 2, 0, (S, S), card, (S / 2,))
    art = ""
    for level, shape in [(101, lower), (65, washer), (34, upper)]:
        art += f'<g transform="translate(0 {level}) matrix(1 0 .36 .62 0 0)">{shape}</g>'
    art += f'<path d="M{centre} 18V101" stroke="{navy}" stroke-dasharray="3 3"/>'
    art += _part(centre - 1.6, 12, (3.2, 15), gold) + _head(centre, 5)
    art += _hand(centre + 1, 7, 0.62)
    art += _path(f"M{centre - 15} 8v15m-5 -5l5 5 5 -5", navy, 2.4)
    if not first:
        # Match the rim centres to the same oblique projection as the exploded strip.
        for mark, delta, label_y in [("B", A - B, 97), ("A", 0, 111), ("O", A, 125)]:
            art += _left_mark(x + 0.36 * delta, 101 + 0.62 * delta, mark, x - 25, label_y, 15)
    return art


_save("piston", 210, 140, '<g transform="translate(-29 6)">' + _layers(True) + "</g>")
_save("crank", 223, 151, '<g transform="translate(-24 5)">' + _layers(False) + "</g>")
assembly = _board() + _fish() + _train(A, 90)
assembly += _left_mark(O, -B, "B", O - 24, -32)
assembly += _left_mark(O, -A, "A", O - 24, -10)
assembly += _left_mark(O, 0, "O", O - 24, 12)
# Once O is fastened, the child moves A. Keep the fingertip and arc clear of the fixed bearing.
assembly += _hand(O + 4, -A + 1, 1.15, sleeve=teal)
assembly += _path(f"M{O + A} 0a{A} {A} 0 0 1 -{A} {A} m5 -5l-5 5 5 5", hole_colours["A"], 2.8)
_save("mount", 270, 150, f'<g transform="translate(5 75)">{assembly}</g>')

# Show each extreme against the same measuring marks on the fixed upper guide.
one, two = (_joint(A, angle)[2] + P[0] - pin for angle in [180, 0])
marks = _path(f"M{one} -36V-21M{two} -36V-21", ink, 2.5)
poses = ""
for row, angle in [(48, 180), (157, 0)]:
    active, _, _ = _joint(A, angle)
    frame = _board() + _fish() + _train(A, angle) + marks + _rim(active, 0, "A")
    frame += _text(active, 35, "A", 21, hole_colours["A"])
    poses += f'<g transform="translate(5 {row}) scale(1 .64)">{frame}</g>'
poses += _path(f"M{one + 5} 82v29M{two + 5} 82v29M{one + 5} 96H{two + 5}", navy, 2)
poses += _text(one - 17, 104, "?", 16)
_save("stroke", 270, 205, poses)
outer = _train(B, 90, False)
outer += _left_mark(O, -B, "B", O - 23, -29)
outer += _left_mark(O, -A, "A", O - 23, -7)
outer += _left_mark(O, 0, "O", O - 23, 16)
outer += _path(f"M{O - 40} -8v-25m-5 5l5 -5 5 5", navy, 2.6)
# A and O are exposed after removal. The adult holds the new rivet at B.
outer += _hand(O + 1, -32, 0.91)
_save("outer", 244, 110, f'<g transform="translate(-2 55)">{outer}</g>')
