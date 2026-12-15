"""Build four lemon cells in a row and check the series wiring for one to four lemons.

Purpose: Check that every nail and copper wire sits at the same depth and spacing, that the metals cannot touch
    inside a lemon and that each clip lead reaches its contact for every lemon count.
Scope: Work in centimetres from the prepared geometry. Treat each lemon as an ellipsoid lying on a tray, the nail
    and wire as straight vertical rods and each lead as a path through a raised midpoint. The view shows the
    LED unlit with its long leg on the wire of lemon 4. It does not model voltage, current or brightness.
Usage: Run make model lemon-battery or make render lemon-battery from the project root.
Outputs: Print the electrode measurements and the lead paths, and leave the four-lemon battery in the studio.
Failure: Reject electrodes that touch, poke out of the peel or differ between lemons, and leads that cannot reach.
Used by: The studio for the lemon battery card and the chapter preview.
"""

from math import dist, sqrt

import bpy
from geometry import beveled_cylinder, check_length, insulated_lead, mesh_bounds
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _surface(d, dx):
    """Return the height of the top and bottom peel above the lemon centre at a distance dx along its axis."""
    a, b = d["lemon_length"] / 2, d["lemon_width"] / 2
    if abs(dx) >= a:
        raise ValueError("Keep the nail and wire inside the length of the lemon")
    return b * sqrt(1 - (dx / a) ** 2)


def _lemon(d, x, peel):
    """Add one lemon lying along the row, with a small nub at each end."""
    a, b = d["lemon_length"] / 2, d["lemon_width"] / 2
    zc = d["tray"][2] + b
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1, location=(x, 0, zc))
    body = bpy.context.object
    body.name = "Lemon"
    body.scale = (a, b, b)
    body.data.materials.append(peel)
    for face in body.data.polygons:
        face.use_smooth = True
    for side in (-1, 1):
        beveled_cylinder("Lemon nub", (x + side * (a - 0.1), 0, zc), 0.45, 0.8, peel, horizontal=True)
    (x0, x1), _, (z0, z1) = mesh_bounds(body)
    check_length("Lemon length", round(x1 - x0, 3), d["lemon_length"])
    check_length("Lemon width", round(z1 - z0, 3), d["lemon_width"])
    return zc


def _electrodes(d, x, zc, zinc, copper):
    """Push the nail and wire to the same depth; return their tips and the tops where the clips go."""
    half = d["gap"] / 2
    if d["gap"] - d["nail_head_radius"] - d["wire_radius"] <= 0:
        raise ValueError("The nail and the copper wire must not touch")
    tops = []
    for dx, length, radius, metal, name in (
        (-half, d["nail_length"], d["nail_radius"], zinc, "Galvanised nail"),
        (half, d["wire_length"], d["wire_radius"], copper, "Copper wire"),
    ):
        rise = _surface(d, dx)
        tip = zc + rise - d["depth"]
        if tip - (zc - rise) < d["margin"]:
            raise ValueError(f"The {name.lower()} would come out of the bottom of the lemon")
        rod = beveled_cylinder(name, (x + dx, 0, tip + length / 2), radius, length, metal)
        _, _, (low, high) = mesh_bounds(rod)
        check_length(f"{name} in the lemon", round(zc + rise - low, 3), d["depth"])
        if name.startswith("Galvanised"):
            beveled_cylinder("Nail head", (x + dx, 0, high), d["nail_head_radius"], 0.12, zinc)
        tops.append((x + dx, 0.0, high))
    return tops


def _lead(name, d, start, end, finish, clip):
    """Lay one clip lead through a raised midpoint and check that the lead is long enough."""
    lift = max(start[2], end[2]) + 3
    middle = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2, lift)
    path = dist(start, middle) + dist(middle, end)
    if path > d["lead_length"] * d["lead_reach"]:
        raise ValueError(f"{name}: {path:.1f} cm is too far for a {d['lead_length']:g} cm lead")
    insulated_lead(name, [start, middle, end], finish)
    for point in (start, end):
        box("Crocodile clip", point, tuple(d["clip"]), clip, 0.1)
    return path


def _led(d, red, leg):
    """Stand the unlit LED on the tray; return the short and long leg ends."""
    x, y, base = d["led_x"], d["led_y"], d["tray"][2]
    if d["long_leg"] - d["short_leg"] < 0.1:
        raise ValueError("The long leg must be visibly longer")
    body_z = base + d["long_leg"]
    r = d["led_radius"]
    beveled_cylinder("LED rim", (x, y, body_z + 0.05), r + d["led_rim"], 0.1, red)
    beveled_cylinder("LED body", (x, y, body_z + d["led_height"] / 2), r, d["led_height"], red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, body_z + d["led_height"]))
    bpy.context.object.data.materials.append(red)
    ends = []
    for dx, length in ((-0.13, d["short_leg"]), (0.13, d["long_leg"])):
        beveled_cylinder("LED leg", (x + dx, y, body_z - length / 2), 0.025, length, leg)
        ends.append((x + dx, y, body_z - length))
    return ends


def assemble() -> None:
    """Check one to four lemons in series, then keep the long lead on lemon 4 for the opening view."""
    d = dimensions()
    tw, td, th = d["tray"]
    peel = material("Lemon peel", (0.95, 0.74, 0.04), (60, 60, 60), 0.02, 0.5)
    zinc = material("Galvanised steel", (0.62, 0.64, 0.66), (30, 30, 30), 0.002, 0.35)
    copper = material("Copper", (0.72, 0.36, 0.18), (30, 30, 30), 0.001, 0.3)
    clip = material("Clip metal", (0.75, 0.76, 0.78), (20, 20, 20), 0.001, 0.3)
    kitchen_table(70, 40, material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004))
    box("Tray", (0, 0, th / 2), (tw, td, th), material("White tray", (0.88, 0.9, 0.92), (8, 8, 8), 0.002), 0.4)
    nails, wires = [], []
    for i in range(d["count"]):
        x = (i - (d["count"] - 1) / 2) * d["spacing"]
        nail, wire = _electrodes(d, x, _lemon(d, x, peel), zinc, copper)
        nails.append(nail)
        wires.append(wire)
    if len({round(n[2], 4) for n in nails}) != 1 or len({round(w[2], 4) for w in wires}) != 1:
        raise ValueError("Every lemon needs the same depth")
    print(f"Nail and wire {d['gap']:g} cm apart, {d['depth']:g} cm deep in each of {d['count']} lemons")
    teal = material("Teal lead", (0.05, 0.45, 0.44), (10, 10, 10), 0.002)
    for i in range(d["count"] - 1):
        path = _lead("Chain lead", d, wires[i], nails[i + 1], teal, clip)
        print(f"Lead from wire {i + 1} to nail {i + 2}: {path:.1f} cm")
    short_end, long_end = _led(d, material("Red LED", (0.8, 0.05, 0.03), (20, 20, 20), 0.001, 0.2), clip)
    dark = material("Black lead", (0.06, 0.07, 0.08), (10, 10, 10), 0.002)
    path = _lead("Short leg lead", d, short_end, nails[0], dark, clip)
    print(f"Short leg to nail 1: {path:.1f} cm")
    red = material("Red lead", (0.75, 0.06, 0.04), (10, 10, 10), 0.002)
    for n in range(1, d["count"] + 1):
        reach = dist(long_end, wires[n - 1])
        if reach > d["lead_length"] * d["lead_reach"]:
            raise ValueError(f"The long-leg lead cannot reach lemon {n}")
        print(f"{n} lemon(s) in series: {n + 1} leads, long leg to wire {n} {reach:.1f} cm straight")
    _lead("Long leg lead", d, long_end, wires[-1], red, clip)
    light((-40, -70, 90), (0, 0, 4), 9000, 50)
    light((50, 30, 80), (0, 0, 4), 5000, 50)
