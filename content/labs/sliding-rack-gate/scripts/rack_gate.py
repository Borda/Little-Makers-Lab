"""Build and check the flat cardboard rack gate.

Purpose: Reuse the matching involute gear profile and check one full turn for both pinions,
    then check that the folded gate leaf opens and shuts the doorway of the box gatehouse.
Scope: The profiles place the wheels at positive y. The assembly mirrors them, because the child sits
    beside the wheels and looks across the gate. Clearances are rigid measurements in centimetres. The cut and guide tolerances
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


def mirrored(outline: list[Point]) -> list[Point]:
    """Turn a profile over the rack line so that the wheels lie on the child's side."""
    return [(x, -y) for x, y in reversed(outline)]


def stops(d: Dimensions) -> dict[str, float]:
    """Return the right end of the rack at the start and after one turn of each wheel."""
    start = (d["rack_teeth"] - d["start_tooth_gap"]) * d["pitch"]
    return {"start": start, **{str(teeth): start + teeth * d["pitch"] for teeth in d["wheels"]}}


def doorway(d: Dimensions) -> tuple[float, float]:
    """Return the left and right edge of the doorway, placed from the rack at the start."""
    left = stops(d)["start"] + d["door_gap"]
    return left, left + d["door"][0]


def _prism(name: str, outline: list[Point], near: float, depth: float, finish: Any, upright: bool = False) -> Any:
    """Extrude a flat profile upward, or an upright profile away from the child."""
    from geometry import mesh_object

    count = len(outline)
    levels = (near + depth, near) if upright else (near, near + depth)
    vertices = [(x, level, y) if upright else (x, y, level) for level in levels for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
    return mesh_object(name, vertices, faces, finish)


def _wheel(d: Dimensions, teeth: int, centre: Point, z: float, finish: Any) -> Any:
    """Extrude the wheel around its measured concentric bore."""
    from math import hypot

    from geometry import mesh_object

    board, bore = d["board"], d["bore_radius"]
    outer = mirrored(pinion(d, teeth))
    inner = [(bore * x / hypot(x, y), bore * y / hypot(x, y)) for x, y in outer]
    borders = [outer, inner, inner, outer]
    heights = [z, z, z + board, z + board]
    vertices = [
        (x + centre[0], y + centre[1], level) for border, level in zip(borders, heights, strict=True) for x, y in border
    ]
    count = len(outer)
    faces: list[tuple[int, int, int, int]] = []
    for layer in range(4):
        here, there = layer * count, (layer + 1) % 4 * count
        faces.extend((here + (i + 1) % count, here + i, there + i, there + (i + 1) % count) for i in range(count))
    return mesh_object(f"{teeth}-tooth cardboard wheel", vertices, faces, finish)


def _check_track(d: Dimensions) -> None:
    """Check that the rack stays on the board and the wheels stay on their pad."""
    pitch, half = d["pitch"], d["base_size"][0] / 2
    length, ends = d["rack_teeth"] * pitch, stops(d)
    left_end = max(ends.values()) - length
    if not -half <= ends["start"] - length < left_end < -3 or not 3 < ends["12"] < max(ends.values()) <= half:
        # The right end is intentionally close to the axle at the initial tooth gap.
        raise ValueError("Rack endpoints fall outside the guides or leave too few teeth engaged")
    pad_front = d["rack_back"] + d["spine_width"] + d["guide_slack"]
    pad_back = d["base_size"][1] / 2 + d["base_centre_y"]
    if abs(pad_back - pad_front - d["pad_depth"]) > 1e-6:
        raise ValueError("The wheel pad does not reach from the slider to the long edge of the base")
    if max(d["wheels"]) * pitch / pi + d["wheel_tip"] >= pad_back:
        raise ValueError("The large wheel crosses the edge of its pad")
    for teeth in d["wheels"]:
        _check_mesh(d, teeth)
    print(f"Rack {length:g} cm; {-left_end:.1f} cm left end at maximum travel; guide {d['guide_slack']:.2f} cm.")


def _check_gatehouse(d: Dimensions) -> None:
    """Check that the leaf fits its sheet and the rack, and opens and shuts the doorway without touching."""
    left, right = doorway(d)
    ends, inset = stops(d), (d["rack_teeth"] * d["pitch"] - d["leaf_length"]) / 2
    foot, height, (door_width, door_height) = d["leaf_foot"], d["leaf_height"], d["door"]
    if d["leaf_length"] > d["sheet"][0] or abs(2 * (foot + height) - d["sheet"][1]) > 1e-6:
        raise ValueError("The gate leaf does not fold from one A4 sheet")
    if 2 * foot >= -d["rack_back"] + d["rack_root"]:
        raise ValueError("The leaf feet reach the gaps between the teeth")
    if ends["start"] >= left:
        raise ValueError("The rack blocks the doorway at the start")
    for teeth in d["wheels"]:
        end = ends[str(teeth)]
        if not end - inset - d["leaf_length"] < left < right < end - inset:
            raise ValueError(f"{teeth} teeth leave part of the doorway open")
        print(f"{teeth} teeth: leaf overlaps the doorway by {end - inset - right:.1f} cm at the leading edge")
    if door_height >= d["leaf_height"] + 2 * d["board"]:
        raise ValueError("The leaf is lower than the doorway")
    if any(min(abs(ends[str(teeth)] - edge) for edge in (left, right)) < 2 for teeth in d["wheels"]):
        raise ValueError("A doorway edge gives away where the gate stops")
    centre, half = (left + right) / 2, d["base_size"][0] / 2
    near = -d["rack_back"] + d["rail_width"]
    if centre + d["house"][0] / 2 > half or near + d["house"][1] > d["base_size"][1] / 2 - d["base_centre_y"]:
        raise ValueError("The gatehouse overhangs the board")
    print(
        f"Doorway {door_width:g} x {door_height:g} cm at {left:.1f} to {right:.1f} cm, {d['door_gap']:g} cm past the rack"
        f" at the start; leaf to gatehouse {foot + d['rail_width']:.1f} cm"
    )


def _build_leaf(d: Dimensions, finish: Any, ink: Any) -> Any:
    """Build the doubled leaf with two feet on top of the rack."""
    from studio import box

    thin, length, height, foot = d["sheet_thickness"], d["leaf_length"], d["leaf_height"], d["leaf_foot"]
    x, y, z = stops(d)["start"] - d["rack_teeth"] * d["pitch"] / 2, -d["rack_back"] - foot, 2 * d["board"]
    box("Two leaf feet", (x, y, z + thin / 2), (length, 2 * foot, thin), finish, 0)
    leaf = box("Gate leaf", (x, y, z + height / 2), (length, 2 * thin, height), finish, 0.01)
    for plank in range(1, 12):
        place = x - length / 2 + plank * length / 12
        box("Ink line between planks", (place, y - thin - 0.002, z + height / 2), (0.08, 0.004, height - 0.4), ink, 0)
    for level in (1.6, height - 1.4):
        box("Ink crossbar", (x, y - thin - 0.002, z + level), (length - 0.4, 0.004, 0.09), ink, 0)
    return leaf


def _build_gatehouse(d: Dimensions, finish: Any, paper: Any, ink: Any) -> Any:
    """Build the closed box with a doorway through both large walls and a drawn window above it."""
    from studio import box

    (left, right), (width, depth, height), wall = doorway(d), d["house"], d["house_wall"]
    centre, near, top = (left + right) / 2, -d["rack_back"] + d["rail_width"], d["door"][1]
    low, high = centre - width / 2, centre + width / 2
    # The box bottom stays whole, so each wall is one outline with the doorway open at the lower edge.
    outline = [(low, 0), (left, 0), (left, top), (right, top), (right, 0), (high, 0), (high, height), (low, height)]
    front = _prism("Gatehouse front wall", outline, near, wall, finish, upright=True)
    _prism("Gatehouse rear wall", outline, near + depth - wall, wall, finish, upright=True)
    for name, z in (("bottom", wall / 2), ("top", height - wall / 2)):
        box(f"Gatehouse {name}", (centre, near + depth / 2, z), (width, depth, wall), finish, 0)
    for name, x in (("left", low + wall / 2), ("right", high - wall / 2)):
        box(f"Gatehouse {name} end", (x, near + depth / 2, height / 2), (wall, depth, height), finish, 0)
    pane_width, pane_height = d["door"]
    middle = top + (height - top) / 2
    box("Doorway piece with a window", (centre, near - 0.03, middle), (pane_width, 0.06, pane_height), paper, 0)
    for x, z, size_x, size_z in (
        (0, 3, 7, 0.14),
        (0, -3, 7, 0.14),
        (-3.5, 0, 0.14, 6),
        (3.5, 0, 0.14, 6),
        (0, 0, 0.14, 6),
        (0, 0, 7, 0.14),
    ):
        box("Ink window frame", (centre + x, near - 0.062, middle + z), (size_x, 0.004, size_z), ink, 0)
    return front


def _build_marks(d: Dimensions, spare: Point, white: Any, ink: Any) -> None:
    """Draw the start line on the pad and the printed marks on both wheels."""
    from geometry import smooth_cylinder
    from studio import box

    board, top = d["board"], d["gauge_top"]
    low, high = (teeth * d["pitch"] / (2 * pi) for teeth in d["wheels"])
    box("Ink start line", (stops(d)["start"], -top / 2, board + 0.002), (0.07, top, 0.004), ink, 0)
    for x, y, z, rim in ((0, -low, 2 * board, low), (*spare, board - d["base_thickness"], high)):
        box("White start mark", (x, y + rim - 0.65, z + 0.002), (0.18, 0.75, 0.004), white, 0)
        smooth_cylinder("White finger spot", (x, y - 1.1, z + 0.002), 0.42, 0.004, white, sides=48)


def assemble() -> dict[str, float]:
    """Check the swept rack, both axle stations and the doorway, then render the small wheel at the start."""
    from geometry import check_length, mesh_extent, smooth_cylinder
    from studio import box, dimensions, material

    d = dimensions()
    _check_track(d)
    _check_gatehouse(d)
    pitch, board, base = d["pitch"], d["board"], d["base_thickness"]
    size_x, size_y = d["base_size"]
    back, rail = -d["rack_back"], d["rail_width"]
    length, right = d["rack_teeth"] * pitch, stops(d)["start"]

    kraft = material("Corrugated base", (0.62, 0.37, 0.17), (25, 30, 65), 0.01)
    guide = material("Guide card", (0.87, 0.68, 0.42), (10, 55, 60), 0.009)
    blue = material("Blue cardboard gear", (0.20, 0.50, 0.86), (38, 45, 37), 0.006)
    green = material("Green cardboard gear", (0.27, 0.62, 0.27), (38, 45, 37), 0.006)
    yellow = material("Yellow sliding gate", (1, 0.62, 0.05), (20, 33, 72), 0.006)
    white = material("White paper marks", (0.96, 0.91, 0.76), (12, 14, 14), 0.004)
    brick = material("Cereal box card", (0.72, 0.34, 0.22), (12, 14, 14), 0.004)
    ink = material("Pencil ink", (0.18, 0.13, 0.09), (12, 14, 14), 0.002)
    desk = material("Blue painted desk", (0.33, 0.52, 0.62), (4, 33, 18), 0.01)
    box("Desk", (0, 0, -base - 1), (120, 70, 2), desk, 0.14)
    box("Base", (0, -d["base_centre_y"], -base / 2), (size_x, size_y, base), kraft, 0.02)
    pad_edge = back - d["spine_width"] - d["guide_slack"]
    box("Wheel pad", (0, pad_edge - d["pad_depth"] / 2, board / 2), (size_x, d["pad_depth"], board), guide, 0.01)
    box("Fixed rail", (0, back + rail / 2, board / 2), (size_x, rail, board), guide, 0.01)
    slider = (right - length / 2, back - d["spine_width"] / 2, board / 2)
    spine = box("Slider under toothed strip", slider, (length, d["spine_width"], board), yellow, 0.01)
    outline = mirrored([(x + right - length, y) for x, y in rack(d)])
    moving_gate = _prism("Toothed strip", outline, board, board, yellow)
    low, high = d["wheels"]
    radius, spare = low * pitch / (2 * pi), (19.5, -11.8)
    wheel = _wheel(d, low, (0, -radius), board, blue)
    _wheel(d, high, spare, -base, green)
    shaft = d["shaft_length"]
    smooth_cylinder("Blunt skewer axle", (0, -radius, shaft / 2 - base), d["shaft_radius"], shaft, kraft, sides=32)
    leaf = _build_leaf(d, yellow, ink)
    front = _build_gatehouse(d, brick, white, ink)
    _build_marks(d, spare, white, ink)

    check_length("Spine", mesh_extent(spine, 0)[1] - mesh_extent(spine, 0)[0], length)
    check_length("Matched mesh plane", mesh_extent(wheel, 2)[1], mesh_extent(moving_gate, 2)[1])
    check_length("Leaf stands on the rack", mesh_extent(leaf, 2)[0], mesh_extent(moving_gate, 2)[1])
    gap = mesh_extent(leaf, 1)[0] - mesh_extent(wheel, 1)[1]
    if gap <= 1 or mesh_extent(front, 1)[0] < back + rail - 1e-6:
        raise ValueError("The leaf or the gatehouse gets in the way of the wheel or the ruler")
    print(f"Leaf clears the wheel tips by {gap:.2f} cm; {rail:g} cm of rail stays free for the ruler.")
    return {"rack_length": length, "large_wheel_travel": high * pitch}
