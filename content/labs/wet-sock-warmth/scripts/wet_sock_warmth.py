"""Build two matching bottles of warm water, one dressed in a dry sock and one in a wet sock.

Purpose: Check the water volume, the stretch of the sock around the bottle, the sock length and the gap between the pair.
Scope: Work in centimetres from the prepared geometry. Treat each bottle as a body of revolution and each sock as a
    ribbed sleeve that follows the bottle outline at a fixed thickness, with a loose toe over the cap. The wet sock
    differs only in its finish. The model freezes the start. It does not simulate heat flow, evaporation, dripping
    or the wrinkling of fabric.
Usage: Run make model wet-sock-warmth or make render wet-sock-warmth from the project root.
Outputs: Print measurements and leave the dressed pair, the thermometer and the table in the shared Blender studio.
Failure: Reject a fill that does not match the volume, a sock that cannot stretch around the bottle, a sock too short
    to cover the cap or a pair that is not the planned distance apart.
Used by: The studio for the wet sock card and the chapter preview.
"""

from math import cos, pi, sin, tau

from geometry import beveled_cylinder, check_length, mesh_bounds, mesh_object
from playroom import kitchen_table
from studio import dimensions, light, material

SIDES = 240


def _lathe(name, x, profile, finish, rib=0.0):
    """Turn (radius, height) rings into a closed surface around the vertical line through x, with grooves rib deep."""
    groove = [1 - rib * (1 - cos(30 * tau * i / SIDES)) / 2 for i in range(SIDES)]
    vertices = [
        (x + r * groove[i] * cos(tau * i / SIDES), r * groove[i] * sin(tau * i / SIDES), z)
        for r, z in profile
        for i in range(SIDES)
    ]
    faces = []
    for ring in range(len(profile) - 1):
        for i in range(SIDES):
            a = ring * SIDES + i
            b = ring * SIDES + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    faces.append(tuple(reversed(range(SIDES))))
    faces.append(tuple(range((len(profile) - 1) * SIDES, len(profile) * SIDES)))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def _outline(d):
    """Return the bottle rings from the base to the neck top, plus the cap base and the cap top height."""
    r, n = d["radius"], d["neck_radius"]
    body, shoulder = d["body"], d["shoulder"]
    rings = [(r - 0.3, 0.0), (r - 0.1, 0.1), (r, 0.35), (r, body)]
    for k in range(1, 6):
        t = k / 5
        ease = 0.5 - 0.5 * cos(pi * t)
        rings.append((r + (n - r) * ease, body + shoulder * t))
    neck_top = body + shoulder + d["neck_length"]
    rings.append((n, neck_top))
    cap_top = neck_top + 0.3
    return rings, cap_top - d["cap_height"], cap_top


def _sock_outline(d, rings, cap_base, cap_top):
    """Offset the bottle outline by the sock thickness and close the toe loosely over the cap."""
    t, n, c = d["sock_thickness"], d["neck_radius"], d["cap_radius"]
    sleeve = [(r + t, z) for r, z in rings[:-1]]
    sleeve.extend([(n + t, cap_base), (c + t, cap_base + 0.1), (c + t, cap_top)])
    sleeve.extend([(c * 0.75 + t, cap_top + 0.45), (0.9, cap_top + 0.75)])
    return sleeve


def _bottle(d, x, plastic, water, lid):
    """Place one bottle with 500 ml of water and check the fill against the body."""
    rings, cap_base, cap_top = _outline(d)
    r_in = d["radius"] - d["wall"]
    fill = d["volume_ml"] / (pi * r_in**2)
    if fill >= d["body"] - 0.5:
        raise ValueError("Leave an air gap below the shoulder of the bottle")
    _lathe("Bottle", x, rings, plastic)
    _lathe("Warm water", x, [(r_in, 0.35), (r_in, 0.35 + fill)], water)
    _lathe("Cap", x, [(d["cap_radius"], cap_base), (d["cap_radius"], cap_top)], lid)
    return fill


def _sock(d, x, outline, fabric, band, label):
    """Pull one sock over the bottle; check the stretch around the body and the cover over the cap."""
    rings, cap_base, cap_top = outline
    sleeve = _sock_outline(d, rings, cap_base, cap_top)
    outer = d["radius"] + d["sock_thickness"]
    stretch = 2 * pi * outer / (2 * d["sock_flat_width"])
    if not 1.0 <= stretch <= d["stretch_max"]:
        raise ValueError(f"A sock {d['sock_flat_width']:g} cm wide cannot stretch around the bottle: x{stretch:.2f}")
    top = max(z for _, z in sleeve)
    if d["sock_length"] < top + 1:
        raise ValueError("The sock must be long enough to cover the cap with a little spare toe")
    body = _lathe(f"{label} sock", x, sleeve, fabric, 0.05)
    _lathe(f"{label} toe", x, [(r + 0.04, z + 0.04 * (i > 0)) for i, (r, z) in enumerate(sleeve[-3:])], band)
    cuff_r = outer + 0.05
    cuff = _lathe(f"{label} cuff", x, [(cuff_r, 0.0), (cuff_r, d["cuff"])], band)
    print(f"{label} sock: x{stretch:.2f} stretch, covers to {top:.1f} cm, length {d['sock_length']:g} cm")
    return [body, cuff]


def _bounds_x(parts):
    """Measure the x-extent of several meshes together."""
    lows, highs = zip(*(mesh_bounds(p)[0] for p in parts), strict=True)
    return min(lows), max(highs)


def _thermometer(d, finish, tip):
    """Lay the kitchen thermometer on the table in front of the pair, clear of both socks."""
    y = -(d["radius"] + d["sock_thickness"] + 4)
    stem = beveled_cylinder(
        "Thermometer",
        (0, y, d["thermometer_radius"]),
        d["thermometer_radius"],
        d["thermometer_length"],
        finish,
        horizontal=True,
    )
    beveled_cylinder(
        "Probe tip", (-d["thermometer_length"] / 2 - 0.5, y, d["thermometer_radius"]), 0.25, 1.0, tip, horizontal=True
    )
    beveled_cylinder("Handle", (d["thermometer_length"] / 2 - 2, y, 0.8), 0.8, 4.5, tip, horizontal=True)
    if mesh_bounds(stem)[2][0] < -1e-6:
        raise ValueError("The thermometer must lie on the table")
    return y


def assemble() -> None:
    """Dress the pair, check the gap and add the table, thermometer and lights."""
    d = dimensions()
    plastic = material("Clear plastic", (0.54, 0.89, 0.99), (1, 1, 1), 0, 0.16)
    water = material("Warm water", (0.025, 0.44, 0.83), (1, 1, 1), 0, 0.13)
    lid = material("Deep teal", (0.006, 0.18, 0.2), (4, 4, 4), 0.008, 0.29)
    dry = material("Dry coral wool", (0.86, 0.2, 0.12), (15, 15, 22), 0.09)
    wet = material("Wet coral wool", (0.27, 0.035, 0.022), (15, 15, 22), 0.03, 0.22)
    band = material("Yellow cuff and toe", (0.93, 0.52, 0.08), (15, 15, 22), 0.09)
    outer = d["radius"] + d["sock_thickness"] + 0.05
    x = d["gap"] / 2 + outer
    outline = _outline(d)
    cap_top = outline[2]
    pair = []
    for side, fabric, label in ((-1, dry, "Dry"), (1, wet, "Wet")):
        fill = _bottle(d, side * x, plastic, water, lid)
        pair.append(_sock(d, side * x, outline, fabric, band, label))
    left, right = _bounds_x(pair[0]), _bounds_x(pair[1])
    check_length("Gap between socks", right[0] - left[1], d["gap"])
    for bound in (left, right):
        check_length("Sock width", bound[1] - bound[0], 2 * outer)
    table = material("Warm limestone", (0.73, 0.68, 0.54), (4, 4, 4), 0.008)
    kitchen_table(120, 60, table)
    steel = material("Steel", (0.7, 0.72, 0.75), (6, 6, 6), 0.004, 0.3)
    tip = material("Probe tip", (0.85, 0.85, 0.88), (6, 6, 6), 0.004, 0.25)
    y = _thermometer(d, steel, tip)
    if -y <= outer + d["thermometer_radius"]:
        raise ValueError("The thermometer must lie in front of the socks")
    print(
        f"Water {d['volume_ml']:g} ml fills {fill:.2f} cm of the {d['body']:g} cm body "
        f"({d['body'] - fill:.2f} cm of air), bottle {cap_top:.1f} cm tall with cap, "
        f"pair {d['gap']:g} cm apart, {2 * outer + d['gap']:.1f} cm across the pair, "
        f"thermometer {-y - outer:.1f} cm in front of the socks"
    )
    for pos, power, size in [((-30, -40, 40), 14000, 20), ((30, -20, 30), 7000, 15)]:
        light(pos, (0, 0, 8), power, size)
