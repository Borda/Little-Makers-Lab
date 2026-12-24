"""Build the finished coat hanger bells and check how they hang beside the chair.

Purpose: Show the wire hanger with a cotton cord tied to each corner, lying ready on a table.
Scope: Describe the wire frame and the two cords in centimetres. The checks place the hanging frame below the ears of
    a standing child of about seven. The model does not simulate vibration or hearing.
Usage: Run make model coat-hanger-bells for the measurements, or build the illustrated lab to render the opening view.
Outputs: Add the hanger, its cords and the tabletop to the current studio scene.
Failure: Raise ValueError if the hanging frame misses the chair back, reaches the floor or cannot use the cut cord.
Used by: tools/studio.py for validation and rendering of the two opening views.
"""

from itertools import pairwise
from math import dist, sqrt

import bpy
from studio import box, dimensions, light, material


def _wire(name: str, points: list[tuple], radius: float, finish: bpy.types.Material, *, closed: bool = False) -> None:
    """Link one round wire or cord that follows the given path."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    spline.use_cyclic_u = closed
    for target, point in zip(spline.points, points, strict=True):
        target.co = (*point, 1)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _bezier(corners: list[tuple], steps: int = 40) -> list[tuple]:
    """Sample a cubic curve through four control points."""
    a, b, c, d = corners
    path = []
    for i in range(steps + 1):
        t = i / steps
        weights = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)
        path.append(tuple(sum(w * p[axis] for w, p in zip(weights, (a, b, c, d), strict=True)) for axis in range(3)))
    return path


def _length(path: list[tuple]) -> float:
    """Measure a sampled path."""
    return sum(dist(a, b) for a, b in pairwise(path))


def _resting_cord(tie: tuple, free: float, height: float) -> list[tuple]:
    """Widen a loose loop on the table until it uses the whole free cord."""
    x, y, _ = tie
    low, high = 0.0, 60.0
    for _step in range(50):
        bulge = (low + high) / 2
        path = _bezier([(x, y, height), (x + bulge, y + 17, height), (x + bulge, y - 34, height), (8, y - 26, height)])
        low, high = (bulge, high) if _length(path) < free else (low, bulge)
    if abs(_length(path) - free) > 0.01:
        raise ValueError("The resting cord must keep its cut length.")
    return path


def _frame(d: dict, y: float) -> tuple[list[tuple], list[tuple]]:
    """Return the closed triangle and the hook, both lying flat with the hook towards the reader."""
    half, rise, z = d["width"] / 2, d["hanger_rise"], d["wire_radius"]
    bend = _bezier([(half - 1.6, y, z), (half + 1, y, z), (half + 1, y - 0.5, z), (half - 2.4, y - 2.3, z)], 12)
    left = [(-px, py, pz) for px, py, pz in reversed(bend)]
    triangle = [*bend, (0, y - rise, z), *left]
    base = y - rise
    neck = _bezier([(0, base - 1.5, z), (0, base - 4, z), (2.6, base - 3, z), (2.6, base - 6, z)], 16)
    arc = _bezier([(2.6, base - 6, z), (2.6, base - 9.9, z), (-2.6, base - 9.9, z), (-2.6, base - 6, z)], 24)
    return triangle, [(0, base, z), *neck, *arc[1:]]


def _check(d: dict) -> tuple[float, float]:
    """Return the drop from the ears to the bar and the height of the bar beside the chair."""
    span = d["cord_cut"] - d["knot_tail"] - d["pinched_end"]
    tie = d["width"] / 2 - d["tie_offset"]
    drops = [sqrt(span**2 - (tie - d[hands]) ** 2) for hands in ("hands_closed", "hands_away")]
    bar = d["ear_height"] - max(drops)
    if not d["seat_height"] < bar < d["chair_back"]:
        raise ValueError("The corner of the hanging frame must meet the chair back.")
    if bar - d["hanger_rise"] - d["hook_length"] <= 0:
        raise ValueError("The hook must hang clear of the floor.")
    if abs(drops[0] - drops[1]) > 1:
        raise ValueError("Both ways of holding the cords must tap the chair at the same height.")
    return min(drops), bar


def assemble() -> None:
    """Lay the finished bells on the table after checking how they hang."""
    d = dimensions()
    drop, bar = _check(d)
    steel = material("Steel wire", (0.16, 0.20, 0.25), (9, 9, 9), 0.002, 0.28)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.75
    cotton = material("Violet cotton cord", (0.22, 0.09, 0.50), (17, 26, 17), 0.013)
    surface = material("Pale blue tabletop", (0.42, 0.66, 0.78), (0.5, 6, 8), 0.01)
    box("Table", (0, 0, -0.75), (220, 220, 1.5), surface, 0.15)
    y, cord = 9.0, 0.17
    triangle, hook = _frame(d, y)
    _wire("Lower frame", triangle, d["wire_radius"], steel, closed=True)
    _wire("Hook", hook, d["wire_radius"], steel)
    tie = d["width"] / 2 - d["tie_offset"]
    right = _resting_cord((tie, y + 0.55, cord), d["cord_cut"] - d["knot_tail"], cord)
    for sign in (-1, 1):
        _wire("Listening cord", [(sign * a, b, c) for a, b, c in right], cord, cotton)
        _wire(
            "Knot tail",
            [(sign * a, b, cord) for a, b in ((tie, y + 0.5), (tie - 1, y + 1.6), (tie - 1.4, y + 3))],
            cord,
            cotton,
        )
        for shift in (-0.18, 0.18):
            reach = d["wire_radius"] + cord
            bpy.ops.mesh.primitive_torus_add(
                major_radius=reach, minor_radius=cord, location=(sign * tie + shift, y, reach), rotation=(0, 1.5708, 0)
            )
            bpy.context.object.data.materials.append(cotton)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42, location=(sign * tie, y + 0.6, 0.42))
        bpy.context.object.data.materials.append(cotton)
        bpy.ops.object.shade_smooth()
    light((-40, 30, 60), (0, 0, 0), 15000, 24)
    light((35, -30, 60), (0, 0, 0), 8000, 40)
    print(
        f"Hanger span {d['width']:g} cm, cords {d['cord_cut']:g} cm, bar {drop:.1f} cm below the ears, "
        f"bar {bar:.1f} cm above the floor beside a chair back from {d['seat_height']:g} to {d['chair_back']:g} cm."
    )
