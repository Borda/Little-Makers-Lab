"""Check the ruler and sounding box used in the contact comparison.

Purpose: Model how the ruler meets the lid in the centre and at the edge while its other end stays clear.
Scope: Read ruler and box dimensions in centimetres. Evaluate the air gap, tip contact and clearance through
    an illustrative bend of the free segment. The opening displays the prepared parts at rest.
Usage: Run make model resonance-box or make lab resonance-box from the repository root.
Outputs: Add the box and ruler to the shared studio and print the verified static contact and release geometry.
Failure: A ruler crossing the lid or a contact point outside the lid stops the build.
Used by: The printed card and chapter artwork. A prescribed bend checks geometric clearance. The model
    does not simulate vibration or predict loudness.
"""

from math import cos, isclose, radians, sin

import bpy
from studio import box, dimensions, light, material


def _bounds(obj: bpy.types.Object) -> list[tuple[float, float]]:
    """Measure finished mesh bounds around the surfaces used for contact."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def assemble() -> None:
    """Check three contact positions and show the closed box and ruler ready to use."""
    d = dimensions()
    width, depth, height = d["box"]
    t, overhang, skirt = d["card"], d["lid_overhang"], d["lid_skirt"]
    cap_x, cap_y = width + 2 * (overhang + t), depth + 2 * (overhang + t)
    length, ruler_width, thickness = d["ruler"]
    grip, release = d["grip_mark"], d["release"]
    tilt = radians(d["tilt"])
    kraft = material("Natural box board", (0.54, 0.30, 0.13), (0.7, 1, 2), 0.04)
    teal = material("Muted petrol blue card", (0.085, 0.26, 0.29), (1.3, 0.7, 1), 0.018)
    amber = material("Yellow ruler", (0.98, 0.65, 0.09), (4, 4, 4), 0.004, 0.40)
    ink = material("Ruler marks", (0.035, 0.047, 0.05), (3, 3, 3), 0.002)
    desk = material("Warm pale table", (0.52, 0.48, 0.43), (0.25, 1.1, 1), 0.035)

    box("Box floor", (0, 0, t / 2), (width, depth, t), kraft, 0.02)
    for sign in (-1, 1):
        box("Long wall", (0, sign * (depth - t) / 2, (height + t) / 2), (width, t, height - t), kraft, 0.03)
        box("Short wall", (sign * (width - t) / 2, 0, (height + t) / 2), (t, depth - 2 * t, height - t), kraft, 0.03)
        box("Lid long skirt", (0, sign * (cap_y - t) / 2, height - skirt / 2), (cap_x, t, skirt), teal, 0.025)
        box("Lid short skirt", (sign * (cap_x - t) / 2, 0, height - skirt / 2), (t, cap_y - 2 * t, skirt), teal, 0.025)
    lid = box("Lid panel", (0, 0, height + t / 2), (cap_x, cap_y, t), teal, 0.03)
    bpy.context.view_layer.update()
    lid_x, lid_y, lid_z = _bounds(lid)
    surface = lid_z[1]

    # Sample the actual rectangular ruler section along the prescribed gentle bend.
    # This leaves the whole gripped half rigid and moves the far tip down by the chosen amount.
    for name, tip_x, gap in (
        ("Air baseline", 0, d["air_gap"]),
        ("Centre contact", 0, 0),
        ("Edge contact", lid_x[1] - d["challenge_from_edge"], 0),
    ):
        for bend in (-release, 0, release):
            sections = []
            for index in range(121):
                station = length * index / 120
                sag = bend * (max(0, station - grip) / (length - grip)) ** 2
                x = tip_x + station * cos(tilt)
                z = surface + gap + station * sin(tilt) + sag
                sections.append((x, z))
            if not (lid_x[0] < tip_x < lid_x[1] and ruler_width / 2 < lid_y[1]):
                raise ValueError(f"{name}: the lower tip must be above the lid")
            # The bottom face is the limiting surface. The thickness offsets the top face farther up.
            gaps = [z - surface for x, z in sections if x <= lid_x[1] + thickness * sin(tilt)]
            if min(gaps) < gap - 0.001 or not isclose(gaps[0], gap, abs_tol=0.005):
                raise ValueError(f"{name}: the ruler crosses the lid")
            if sections[-1][1] <= surface:
                raise ValueError(f"{name}: the plucked tip needs room to move")
        print(f"Resonance box fit: {name}, {gap:.2f} cm gap; {length - grip:g} cm free, ±{release:g} cm tip travel")

    # Lay the ruler flat across the lid for the opening; the comparison drawing shows the child's grip.
    ruler = box("Plastic ruler", (0, 0, surface + thickness / 2), (length, ruler_width, thickness), amber, 0.05)
    ruler.rotation_euler.z = radians(-13)
    for mark in range(1, int(length)):
        local_x = mark - length / 2
        length_of_tick = 0.78 if mark % 5 == 0 else 0.39
        local_y = -ruler_width / 2 + length_of_tick / 2 + 0.10
        angle = ruler.rotation_euler.z
        tick = box(
            "Graduation",
            (
                local_x * cos(angle) - local_y * sin(angle),
                local_x * sin(angle) + local_y * cos(angle),
                surface + thickness + 0.008,
            ),
            (0.075, length_of_tick, 0.015),
            ink,
            0.005,
        )
        tick.rotation_euler.z = angle

    bpy.context.view_layer.update()
    if not isclose(_bounds(ruler)[2][0], surface, abs_tol=0.005):
        raise ValueError("The resting ruler must sit on the lid")
    box("Tabletop", (0, 0, -0.5), (105, 105, 1), desk, 0.04)
    light((-20, -23, 45), (0, 0, 4), 3800, 26)
    light((25, 18, 30), (0, 0, 4), 2300, 23)
