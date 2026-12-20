"""Check the closed triangle fan geometry and stage the unclosed model for its cover.

Purpose: Model a shared vertex surrounded by five or six identical card panels.
Scope: Dimensions are centimetres. The closed variants use ideal contact along entire edges.
    The open cover scene shows the six pieces before closing either test shape.
Usage: Run make model triangle-dome or make lab triangle-dome from the repository root.
Outputs: Log each checked apex and add the loose pieces, tape and table to the shared studio scene.
Failure: Raise ValueError if the chosen face counts or side lengths cannot close the intended fans.
Used by: tools/studio.py before the illustrated standalone card and its chapter artwork are rendered.
"""

from math import cos, isclose, pi, sin, sqrt

from geometry import check_length, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_panels(count: int, side: float) -> None:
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


def assemble() -> None:
    """Check both closed settings, then show one loose spare beside the open fan."""
    d = dimensions()
    side, thickness = d["side"], d["card"]
    for count in d["panels"]:
        _check_panels(count, side)

    warm = material("Terracotta card", (0.63, 0.21, 0.11), (23, 23, 31), 0.022)
    teal = material("Teal card", (0.06, 0.40, 0.42), (23, 23, 31), 0.022)
    yellow = material("Cream masking tape", (0.94, 0.77, 0.43), (18, 18, 20), 0.009)
    centre = Vector((-2, 0, 0))
    corners = [centre + Vector((side * cos(i * pi / 3), side * sin(i * pi / 3), 0)) for i in range(6)]
    for i, corner in enumerate(corners):
        shift = Vector((6, -2, 0)) if i == 5 else Vector((0, 0, 0))
        lower = [centre + shift, corner + shift, corners[(i + 1) % 6] + shift]
        upper = [point + Vector((0, 0, thickness)) for point in lower]
        part = mesh_object(
            f"Card panel {i + 1}",
            lower + upper,
            [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)],
            warm if i % 2 == 0 else teal,
        )
        check_length("cut card edge", (part.data.vertices[2].co - part.data.vertices[1].co).length, side)
        if 0 < i < 5:
            midpoint = (centre + corner) / 2
            tape = box(
                "Paper hinge",
                (midpoint.x, midpoint.y, thickness + d["tape"] / 2),
                (1.55, 0.65, d["tape"]),
                yellow,
                0.003,
            )
            tape.rotation_euler.z = i * pi / 3

    wood = material("Light worktop", (0.67, 0.56, 0.44), (6, 21, 27), 0.012)
    box("Table", (0, 0, -0.75), (110, 110, 1.5), wood, 0.08)
    light((-16, -14, 28), (0, 0, 0), 8500, 20)
    light((17, 15, 23), (0, 0, 0), 5400, 17)
