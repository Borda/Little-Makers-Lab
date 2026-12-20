"""Check the tabletop comet and its three tail directions.

Purpose: Model how an outward-pointing tail compares with the local direction of travel.
Scope: Check dimensions in centimetres for the paper track and movable card circle.
Usage: Run make model comets-ion-tail or make render comets-ion-tail at the repository root.
Outputs: Display the track, paper Sun and one assembled slider and report the three signed projections.
Failure: Raise ValueError if any assembled part leaves the sheet or the three directions are indistinct.
Used by: The lab builder and its illustrated opening workflow.
"""

from itertools import pairwise
from math import atan2, cos, sin

from geometry import flat_disc, mesh_bounds, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check approach, closest passage and departure while displaying the first position."""
    d = dimensions()
    length, width, thickness = d["sheet"]
    half_span, apex, rise = d["half_span"], d["apex"], d["rise"]
    tail_length, tail_width, tail_thickness = d["tail"]
    head_radius, head_thickness = d["head_radius"], d["head_thickness"]
    sun = Vector(d["sun"])
    paper = material("Warm white paper", (0.90, 0.88, 0.81), (14, 14, 14), 0.003)
    ink = material("Graphite", (0.13, 0.17, 0.22), (14, 14, 14), 0.003)
    guide = material("Faint graphite", (0.53, 0.54, 0.55), (14, 14, 14), 0.002)
    yellow = material("Yellow pencil", (0.94, 0.56, 0.05), (14, 14, 14), 0.004)
    grey = material("Reused card", (0.44, 0.31, 0.22), (14, 14, 14), 0.005)
    blue = material("Blue ribbon", (0.09, 0.36, 0.75), (8, 26, 15), 0.004)
    desk = material("Tabletop", (0.22, 0.30, 0.33), (1, 24, 2), 0.012)
    box("Paper track", (0, 0, thickness / 2), (length, width, thickness), paper, 0)
    box("Tabletop", (0, 0, -0.5), (140, 120, 1), desk, 0.1)
    flat_disc("Sun", (*sun, thickness + 0.01), d["sun_radius"], 0.01, yellow)

    # A sampled parabola supplies the track and its tangent at each station.
    coefficient = rise / half_span**2
    path = [(x, apex - coefficient * x**2) for x in (half_span * i / 20 for i in range(-20, 21))]
    for start, end in pairwise(path):
        plan_stroke("Curved track", start, end, thickness + 0.008, ink)

    head = flat_disc("Moving circle", (0, 0, thickness + head_thickness / 2), head_radius, head_thickness, grey)
    ribbon = box("Ribbon", (0, 0, 0), (tail_length, tail_width, tail_thickness), blue, 0.015)
    projections = []
    for x in (half_span, 0, -half_span):
        station = Vector((x, apex - coefficient * x**2))
        radial = (station - sun).normalized()
        travel = Vector((1, -2 * coefficient * x)).normalized()
        plan_stroke("Sun alignment line", sun, station, thickness + 0.007, guide, width=0.07)
        flat_disc("Station", (*station, thickness + 0.02), 0.20, 0.03, ink)
        arrow_angle = atan2(travel.y, travel.x)
        arrow_tip = station + 1.8 * travel
        for offset in (-0.55, 0.55):
            wing = Vector((cos(arrow_angle + offset), sin(arrow_angle + offset)))
            plan_stroke("Travel arrowhead", arrow_tip, arrow_tip - 0.55 * wing, thickness + 0.01, ink)
        projections.append(tail_length * radial.dot(travel))
        head.location.x, head.location.y = station
        ribbon.location = (*station + radial * tail_length / 2, thickness + head_thickness + tail_thickness / 2)
        ribbon.rotation_euler.z = atan2(radial.y, radial.x)
        for part in (head, ribbon):
            for bounds, limit in zip(mesh_bounds(part)[:2], (length / 2, width / 2), strict=True):
                if min(bounds) < -limit or max(bounds) > limit:
                    raise ValueError(f"{part.name} leaves the track sheet at x={x:g} cm")

    ahead, sideways, behind = projections
    if not (ahead > 2 and abs(sideways) < 0.01 and behind < -2):
        raise ValueError("The three stations must show distinct directions relative to travel")
    print(f"Tail projections from A through C: {behind:.2f}, {sideways:.2f}, {ahead:.2f} cm")
    light((-16, -12, 31), (0, 0, 0), 1600, 19)
    light((17, 14, 24), (0, 0, 0), 450, 15)
