"""Draw the full-size template of the rack gate from the checked tooth geometry.

Purpose: Keep the printed gate, both wheels and gauge G identical to the measured model.
Scope: Source dimensions are in centimetres and converted to millimetres for SVG output. The other drawings are edited by hand.
Usage: Run make lab sliding-rack-gate.
Outputs: Write the A4 sheet in drawings/generated.
Failure: Missing dimensions or invalid model geometry stops artwork generation.
Used by: Standalone, chapter and book typesetting.
"""

import json
from math import pi
from pathlib import Path

from rack_gate import Dimensions, Point, pinion, rack

INK = "#153449"
CUT = "#BC3B25"
GOLD = "#FAC151"
BLUE = "#7DBDF0"
GREEN = "#8FD08A"
CREAM = "#FFFAEF"


def polygon(points: list[Point], fill: str) -> str:
    """Draw a closed tooth profile with a red cutting line."""
    vertices = " ".join(f"{10 * x:.3f},{-10 * y:.3f}" for x, y in points)
    return f'<polygon points="{vertices}" fill="{fill}" stroke="{CUT}" stroke-width="0.5"/>\n'


def rect(x: float, y: float, width: float, height: float, fill: str, stroke: str) -> str:
    """Draw one rectangular outline."""
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="0.5"/>\n'
    )


def label(x: float, y: float, mark: str) -> str:
    """Write a part mark or measurement centred at its anchor."""
    return (
        f'<text x="{x:g}" y="{y:g}" text-anchor="middle" fill="{INK}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="7">{mark}</text>\n'
    )


def wheel(d: Dimensions, teeth: int, fill: str) -> str:
    """Draw a wheel with its centre, the mark behind one tooth and a spot for the turning finger."""
    rim = 10 * teeth * d["pitch"] / (2 * pi)
    return (
        polygon(pinion(d, teeth), fill)
        + f'<circle r="1" fill="{INK}" stroke="none"/>\n'
        + f'<path d="M0 {rim - 10:.3f}v7.5" stroke="{INK}" stroke-width="1.8"/>\n'
        + f'<circle cy="-11" r="4.2" fill="{CREAM}" stroke="{INK}" stroke-width="0.4"/>\n'
    )


def gauge(d: Dimensions) -> str:
    """Draw gauge G.

    Its lower edge meets the rail and its right edge marks the start of the gate.
    """
    half = 10 * d["pitch"]
    top, bottom = -10 * d["gauge_top"], -10 * d["rack_back"]
    dots = "".join(
        f'<circle cy="{-10 * teeth * d["pitch"] / (2 * pi):.3f}" r="1" fill="{INK}" stroke="none"/>\n'
        for teeth in d["wheels"]
    )
    return rect(-half, top, 2 * half, bottom - top, CREAM, CUT) + dots + label(0, 8, "G")


def draw(d: Dimensions) -> None:
    """Lay out the gate, both wheels, gauge G and the calibration square on one A4 sheet."""
    groups = [
        ("translate(190 11) rotate(90)", polygon(rack(d), GOLD)),
        ("translate(49 67)", wheel(d, 12, BLUE)),
        ("translate(50 145)", wheel(d, 16, GREEN)),
        ("translate(122 96)", gauge(d)),
        ("translate(25 205)", rect(0, 0, 50, 50, "none", INK) + label(25, 28, "5 × 5 cm")),
    ]
    body = "".join(f'<g transform="{place}">\n{part}</g>\n' for place, part in groups)
    Path("drawings/generated/template.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" '
        f'stroke-linejoin="round">\n{body}</svg>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    draw(json.loads(Path("out/geometry.json").read_text(encoding="utf-8")))
