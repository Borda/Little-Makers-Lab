"""Check the closed triangle fan geometry and stage the five-panel dome for its cover.

Purpose: Model a shared vertex surrounded by five or six identical card panels.
Scope: Dimensions are centimetres. The closed variants use ideal contact along entire edges.
    The cover scene shows the closed dome of five panels with the sixth panel lying beside it.
Usage: Run make model triangle-dome or make lab triangle-dome from the repository root.
Outputs: Log each checked apex and add the dome, its tape, the loose panel and table to the shared studio scene.
Failure: Raise ValueError if the chosen face counts or side lengths cannot close the intended fans.
Used by: tools/studio.py before the illustrated standalone card and its chapter artwork are rendered.
"""

from math import cos, isclose, pi, sin, sqrt

from geometry import check_length, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_panels(count: int, side: float) -> float:
    """Verify every apex-to-rim seam, rim edge and shared corner in the closed fan."""
    radius = side / (2 * sin(pi / count))
    height = 0.0 if isclose(radius, side, abs_tol=1e-8) else sqrt(side**2 - radius**2)
    peak = Vector((0, 0, height))
    corners = [Vector((radius * cos(i * 2 * pi / count), radius * sin(i * 2 * pi / count), 0)) for i in range(count)]
    for i, current in enumerate(corners):
        following = corners[(i + 1) % count]
        check_length("rim edge", (following - current).length, side)
        check_length("shared seam", (peak - current).length, side)
        check_length("rim support", current.z, 0.0)
    if (count == 6 and height != 0) or (count == 5 and height <= 0):
        raise ValueError(f"{count} panels gave the wrong rise: {height:g} cm")
    print(f"{count} closed panels: {side:g} cm edges, {height:.2f} cm ideal apex rise")
    return height


def _slab(name: str, lower: list, thickness: float, surface) -> None:
    """Raise a flat outline straight up by the card thickness, so neighbouring seams stay closed."""
    count = len(lower)
    upper = [point + Vector((0, 0, thickness)) for point in lower]
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *sides]
    mesh_object(name, lower + upper, faces, surface)


def _hinge(peak: Vector, corners: list, i: int, lift: float, thickness: float, surface) -> None:
    """Lay one strip of tape along a seam, half on each of the two panels that share it."""
    along = (corners[i] - peak).normalized()
    raised = Vector((0, 0, lift))
    for step in (1, -1):
        across = corners[(i + step) % len(corners)] - peak
        across = (across - across.dot(along) * along).normalized()
        start, end = peak + along * 2.6 + raised, peak + along * 6.1 + raised
        outline = [start, end, end + across * 0.9, start + across * 0.9]
        _slab(f"Tape {i + 1}", outline if step == 1 else outline[::-1], thickness, surface)


def assemble() -> None:
    """Check both closed settings and the strip, then show the dome beside the loose sixth panel."""
    d = dimensions()
    side, thickness = d["side"], d["card"]
    rises = [_check_panels(count, side) for count in d["panels"]]
    if d["strip"] <= max(rises):
        raise ValueError("The measuring strip is shorter than the dome.")

    warm = material("Terracotta card", (0.63, 0.21, 0.11), (23, 23, 31), 0.022)
    teal = material("Teal card", (0.06, 0.40, 0.42), (23, 23, 31), 0.022)
    yellow = material("Cream masking tape", (0.94, 0.77, 0.43), (18, 18, 20), 0.009)
    radius = side / (2 * sin(pi / 5))
    peak = Vector((-2, 0, rises[0]))
    angles = [(2 * i / 5 - 0.5) * pi for i in range(5)]
    corners = [Vector((radius * cos(angle) - 2, radius * sin(angle), 0)) for angle in angles]
    for i, corner in enumerate(corners):
        _slab(f"Card panel {i + 1}", [peak, corner, corners[(i + 1) % 5]], thickness, warm if i % 2 == 0 else teal)
        _hinge(peak, corners, i, thickness + 0.004, d["tape"], yellow)
    left = Vector((6.6, -5, 0))
    spare = [left, left + Vector((side, 0, 0)), left + Vector((side / 2, side * sqrt(3) / 2, 0))]
    check_length("spare panel edge", (spare[2] - spare[1]).length, side)
    _slab("Loose panel 6", spare, thickness, teal)

    wood = material("Light worktop", (0.67, 0.56, 0.44), (6, 21, 27), 0.012)
    box("Table", (0, 0, -0.75), (110, 110, 1.5), wood, 0.08)
    light((-16, -14, 28), (0, 0, 0), 8500, 20)
    light((17, 15, 23), (0, 0, 0), 5400, 17)
