"""Check the tabletop comet and its three tail directions.

Purpose: Model how an outward-pointing tail compares with the local direction of travel.
Scope: Check dimensions in centimetres for the paper track and movable card circle.
Usage: Run make model comets-ion-tail or make render comets-ion-tail at the repository root.
Outputs: Display the track round the paper Sun with the assembled slider parked beside it and report the three signed projections.
Failure: Raise ValueError if any assembled part leaves the sheet or the three directions are indistinct.
Used by: The lab builder and its illustrated opening workflow.
"""

from itertools import pairwise
from math import atan2, cos, sin

from geometry import flat_disc, mesh_bounds, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check approach, closest passage and departure, then park the comet beside the track."""
    d = dimensions()
    length, width, thickness = d["sheet"]
    half_span, apex, rise = d["half_span"], d["apex"], d["rise"]
    tail_length, tail_width, tail_thickness = d["tail"]
    head_radius, head_thickness = d["head_radius"], d["head_thickness"]
    sun = Vector(d["sun"])
    paper = material("Warm white paper", (0.90, 0.88, 0.81), (14, 14, 14), 0.003)
    ink = material("Graphite", (0.13, 0.17, 0.22), (14, 14, 14), 0.003)
    guide = material("Faint graphite", (0.53, 0.54, 0.55), (14, 14, 14), 0.002)
    crease = material("Shaded fold", (0.72, 0.71, 0.66), (14, 14, 14), 0.002)
    yellow = material("Yellow pencil", (0.94, 0.56, 0.05), (14, 14, 14), 0.004)
    grey = material("Thin card", (0.62, 0.42, 0.25), (14, 14, 14), 0.005)
    blue = material("Blue ribbon", (0.09, 0.36, 0.75), (8, 26, 15), 0.004)
    desk = material("Wooden tabletop", (0.42, 0.25, 0.13), (1, 24, 2), 0.012)
    box("Paper track", (0, 0, thickness / 2), (length, width, thickness), paper, 0)
    box("Tabletop", (0, 0, -0.5), (140, 120, 1), desk, 0.1)
    flat_disc("Sun", (*sun, thickness + 0.01), d["sun_radius"], 0.01, yellow)

    for start, end in (((-length / 2, 0), (length / 2, 0)), ((0, -width / 2), (0, width / 2))):
        plan_stroke("Fold", start, end, thickness + 0.004, crease, width=0.06)

    # A sampled parabola bends round the Sun and supplies the tangent at each station.
    coefficient = rise / half_span**2
    path = [(x, apex + coefficient * x**2) for x in (-half_span + 0.48 * i for i in range(41))]
    for start, end in pairwise(path):
        plan_stroke("Curved track", start, end, thickness + 0.008, ink)

    head = flat_disc("Moving circle", (0, 0, thickness + head_thickness / 2), head_radius, head_thickness, grey)
    ribbon = box("Ribbon", (0, 0, 0), (tail_length, tail_width, tail_thickness), blue, 0.015)
    projections = []
    for x in (half_span, 0, -half_span):
        station = Vector((x, apex + coefficient * x**2))
        radial = (station - sun).normalized()
        travel = Vector((1, 2 * coefficient * x)).normalized()
        plan_stroke("Sun alignment line", sun, station, thickness + 0.007, guide, width=0.07)
        flat_disc("Station", (*station, thickness + 0.02), 0.20, 0.03, ink)
        tip_x = x + 2.2 * travel.x
        arrow_tip = Vector((tip_x, apex + coefficient * tip_x**2))
        arrow_angle = atan2(2 * coefficient * tip_x, 1)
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
    head.location.x, head.location.y = d["parked"]
    ribbon.location = (d["parked"][0] + tail_length / 2, d["parked"][1], ribbon.location.z)
    ribbon.rotation_euler.z = 0
    print(f"Tail projections from A through C: {behind:.2f}, {sideways:.2f}, {ahead:.2f} cm")
    light((-16, -12, 31), (0, 0, 0), 3600, 19)
    light((17, 14, 24), (0, 0, 0), 1100, 15)
