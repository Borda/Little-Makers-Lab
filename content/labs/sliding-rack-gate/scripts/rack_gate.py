"""Build and check the flat cardboard rack gate.

Purpose: Reuse the matching involute gear profile and check one full turn for both pinions.
Scope: Clearances are rigid, planar measurements in centimetres. The cut and guide tolerances
    describe the modeled limits, while friction, paper fibre and wear require a physical trial.
Usage: Run make model sliding-rack-gate.
Outputs: Model the assembled gate and print clearance and travel evidence.
Failure: Invalid dimensions or tooth interference prevent publication geometry checks.
Used by: The Blender studio and the local drawing generator.
"""

from itertools import pairwise, product
from math import cos, pi, radians, sin, sqrt, tan
from pathlib import Path
from runpy import run_path
from typing import Any

Point = tuple[float, float]
Dimensions = dict[str, Any]
# Blender loads the model from the canonical lab path, as does the generator.
_profile = run_path(str(Path(__file__).resolve().parents[2] / "gear-direction" / "scripts" / "gear_direction.py"))[
    "tooth_outline"
]


def pinion(d: Dimensions, teeth: int, phase: float = -pi / 2, trim: float = 0) -> list[Point]:
    """Return one wheel outline with the marked tooth pointing toward the rack at rest."""
    radius = teeth * d["pitch"] / (2 * pi)
    data = {
        "teeth": teeth,
        "pitch_radius": radius,
        "pressure_degrees": d["pressure_degrees"],
        "pitch_tooth_width": d["pitch_tooth_width"] - 2 * trim,
        "root_radius": radius + d["wheel_root"] - trim,
        "tip_radius": radius + d["wheel_tip"] - trim,
    }
    return _profile(data, phase)


def rack(d: Dimensions, trim: float = 0) -> list[Point]:
    """Return the rack perimeter from the straight back to the matching trapezoid teeth."""
    pitch, length = d["pitch"], d["rack_teeth"] * d["pitch"]
    half_width = d["pitch_tooth_width"] / 2 - trim
    slope = tan(radians(d["pressure_degrees"]))
    root, tip = d["rack_root"] - trim, d["rack_tip"] - trim
    edge = [(0.0, root)]
    for index in range(d["rack_teeth"]):
        centre = (index + 0.5) * pitch
        edge.extend(
            (centre + sign * (half_width - y * slope), y) for y, sign in [(root, -1), (tip, -1), (tip, 1), (root, 1)]
        )
    return [(0, d["rack_back"]), (length, d["rack_back"]), (length, root), *reversed(edge)]


def cross(a: Point, b: Point, p: Point) -> float:
    """Return the signed area used to distinguish sides of a tooth edge."""
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _check_mesh(d: Dimensions, teeth: int) -> None:
    """Check tooth overlap and edge clearance at nominal and perturbed positions."""
    pitch, trim = d["pitch"], d["profile_tolerance"]
    angle = radians(d["pressure_degrees"])
    radius = teeth * pitch / (2 * pi)
    base = radius * cos(angle)
    root_gap = min(-d["rack_root"] - d["wheel_tip"], -d["wheel_root"] - d["rack_tip"])
    max_shift = d["guide_slack"] + d["bore_radius"] - d["shaft_radius"]
    overlap = (
        sqrt((radius + d["wheel_tip"] - trim) ** 2 - base**2)
        - radius * sin(angle)
        + (d["rack_tip"] - trim - max_shift) / sin(angle)
    ) / (pitch * cos(angle))
    if overlap <= 1 or root_gap <= 2 * trim + max_shift:
        raise ValueError(f"{teeth}-tooth wheel has too little mesh overlap or root clearance")
    for shift, cutting in [(0, 0), *product((-max_shift, max_shift), (-trim, trim))]:
        for index in range(101):
            phase = 2 * pi * index / (100 * teeth)
            offset = radius * phase - d["start_tooth_gap"] * pitch
            wheel = [(x, y + radius + shift) for x, y in pinion(d, teeth, phase - pi / 2, cutting)]
            rack_edge = [(x + offset, y) for x, y in rack(d, cutting)]
            wheel_edges = [
                edge for edge in pairwise(wheel + wheel[:1]) if min(edge[0][1], edge[1][1]) <= d["rack_tip"] + trim
            ]
            rack_edges = [
                edge
                for edge in pairwise(rack_edge[3:])
                if min(edge[0][0], edge[1][0]) <= 3 and max(edge[0][0], edge[1][0]) >= -3
            ]
            for (a, b), (c, e) in product(wheel_edges, rack_edges):
                if cross(a, b, c) * cross(a, b, e) < 0 and cross(c, e, a) * cross(c, e, b) < 0:
                    raise ValueError(f"{teeth} teeth interfere at pose {index}, shift {shift:g}, trim {cutting:g}")
    print(
        f"{teeth} teeth: {teeth * pitch:.1f} cm travel per turn, {overlap:.2f} worst modeled contact ratio,"
        f" 101 sampled phases at nominal and four perturbation corners"
    )


def _solid(name: str, outline: list[Point], z: float, thickness: float, finish: Any) -> Any:
    """Extrude a flat unperforated cardboard profile."""
    from geometry import mesh_object

    count = len(outline)
    vertices = [(x, y, height) for height in (z, z + thickness) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
    return mesh_object(name, vertices, faces, finish)


def _wheel(d: Dimensions, teeth: int, centre: float, finish: Any) -> Any:
    """Extrude the wheel around its measured concentric bore."""
    from math import hypot

    from geometry import mesh_object

    board, bore = d["board"], d["bore_radius"]
    outer = pinion(d, teeth)
    inner = [(bore * x / hypot(x, y), bore * y / hypot(x, y)) for x, y in outer]
    borders = [outer, inner, inner, outer]
    heights = [board, board, 2 * board, 2 * board]
    vertices = [(x, y + centre, z) for border, z in zip(borders, heights, strict=True) for x, y in border]
    count = len(outer)
    faces: list[tuple[int, int, int, int]] = []
    for layer in range(4):
        here, there = layer * count, (layer + 1) % 4 * count
        faces.extend((here + (i + 1) % count, here + i, there + i, there + (i + 1) % count) for i in range(count))
    return mesh_object(f"{teeth}-tooth cardboard wheel", vertices, faces, finish)


def assemble() -> dict[str, float]:
    """Check the swept rack and both axle stations, then render the small wheel at the start."""
    from geometry import check_length, mesh_extent, smooth_cylinder
    from studio import box, dimensions, material

    d = dimensions()
    pitch, board = d["pitch"], d["board"]
    size_x, size_y = d["base_size"]
    base, back = d["base_thickness"], d["rack_back"]
    start, length = d["start_tooth_gap"] * pitch, d["rack_teeth"] * pitch
    low, high = min(d["wheels"]), max(d["wheels"])
    end = high * pitch - start
    if not -size_x / 2 <= -start < end < -3 or not 3 < length - start + low * pitch < length + end <= size_x / 2:
        # The right end is intentionally close to the axle at the initial tooth gap.
        raise ValueError("Rack endpoints fall outside the guides or leave too few teeth engaged")
    centre = high * pitch / (2 * pi)
    if centre - d["wheel_tip"] <= d["platform_front"] or centre * 2 + d["wheel_tip"] >= size_y / 2 + d["base_centre_y"]:
        raise ValueError("The large wheel or its axle support crosses the base boundary")
    for teeth in d["wheels"]:
        _check_mesh(d, teeth)

    kraft = material("Corrugated base", (0.66, 0.43, 0.24), (25, 30, 65), 0.01)
    guide = material("Guide card", (0.66, 0.50, 0.30), (10, 55, 60), 0.009)
    blue = material("Blue cardboard gear", (0.11, 0.34, 0.66), (38, 45, 37), 0.006)
    green = material("Green cardboard gear", (0.11, 0.43, 0.28), (38, 45, 37), 0.006)
    yellow = material("Yellow sliding gate", (0.77, 0.51, 0.11), (20, 33, 72), 0.006)
    white = material("Cream start marks", (0.96, 0.91, 0.76), (12, 14, 14), 0.004)
    box("Base", (0, d["base_centre_y"], -base / 2), (size_x, size_y, base), kraft, 0.02)

    platform_back = size_y / 2 + d["base_centre_y"]
    platform_width = platform_back - d["platform_front"]
    box("Wheel pad", (0, platform_back - platform_width / 2, board / 2), (size_x, platform_width, board), guide, 0.01)
    rail = d["rail_width"]
    for rail_y in (back - rail / 2, back + d["spine_width"] + d["guide_slack"] + rail / 2):
        box("Fixed rail", (0, rail_y, board / 2), (size_x, rail, board), guide, 0.01)
    spine = box(
        "Slider under toothed strip",
        (length / 2 - start, back + d["spine_width"] / 2, board / 2),
        (length, d["spine_width"], board),
        yellow,
        0.01,
    )
    moving_gate = _solid("Toothed strip", [(x - start, y) for x, y in rack(d)], board, board, yellow)
    radius = low * pitch / (2 * pi)
    wheel = _wheel(d, low, radius, blue)
    spare = _wheel(d, high, 3.4, green)
    spare.location.x = 12.2
    shaft = d["shaft_length"]
    smooth_cylinder("Blunt removable axle", (0, radius, shaft / 2 - base), d["shaft_radius"], shaft, kraft, sides=32)
    box("Rail start line", (0, back - rail / 2, board + 0.002), (0.1, rail, 0.004), white, 0)
    box("Strip start line", (0, back + 0.3, 2 * board + 0.002), (0.1, 0.6, 0.004), white, 0)
    box("Marked tooth line", (0, 0.9, 2 * board + 0.002), (0.1, 0.75, 0.004), white, 0)
    box("Spare wheel start line", (12.2, 0.8, 2 * board + 0.002), (0.1, 0.75, 0.004), white, 0)

    check_length("Spine", mesh_extent(spine, 0)[1] - mesh_extent(spine, 0)[0], length)
    check_length("Matched mesh plane", mesh_extent(wheel, 2)[1], mesh_extent(moving_gate, 2)[1])
    print(f"Rack {length:g} cm; {end:.1f} cm left end at maximum travel; guide allowance {d['guide_slack']:.2f} cm.")
    return {"rack_length": length, "large_wheel_travel": high * pitch}
