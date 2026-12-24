"""Model two matching cups of water and the two halves of a fizzy tablet ready for the same start.

Purpose: Check that equal water, two matching tablet halves and the headroom for foam fit the paired test.
Scope: Work in centimetres from the prepared geometry. The cups are identical tapered frustums. The tablet is an
    ideal flat disc, split in two equal halves. The size is an estimate, so the child measures a real tablet.
    The view freezes the start. It does not model dissolving, bubbles, foam height or the temperature.
Usage: Run make model fizzy-tablet or make render fizzy-tablet from the project root.
Outputs: Print the measurements and leave both cups, the halves, the stopwatch and the ruler on the tray.
Failure: Reject unequal fills, a tablet that does not fit the cup floor, a covered tablet with too little water
    above it, too little room for foam or a part that leaves the tray.
Used by: The studio for the fizzy tablet card and the chapter preview.
"""

from math import cos, isclose, pi, sin, sqrt, tau

import bmesh
import bpy
from geometry import check_length, flat_disc, mesh_bounds, mesh_object
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

SIDES = 96


def _radius(d, z):
    """Give the inner radius of the cup at height z above its outer bottom."""
    return d["bottom_radius"] + (d["top_radius"] - d["bottom_radius"]) * (z - d["base"]) / (d["cup_height"] - d["base"])


def _revolve(name, rings, location, finish, *, bottom=True, top=True):
    """Turn (radius, height) rings around the vertical axis, optionally closing both ends."""
    points = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in rings for i in range(SIDES)]
    faces = []
    if bottom:
        faces.append(tuple(reversed(range(SIDES))))
    if top:
        faces.append(tuple(range(len(points) - SIDES, len(points))))
    for start in range(0, len(points) - SIDES, SIDES):
        for i in range(SIDES):
            a, b = start + i, start + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    part = mesh_object(name, points, faces, finish)
    part.location = location
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4 and abs(face.normal.z) < 0.5
    return part


def _tape_strip(d, x, top, tape):
    """Stick a short strip of tape on the front of the wall above the water, following the slope and the curve of the
    cup."""
    half, z0, z1 = d["tape_width"] / 2, d["tape_from"], d["tape_to"]
    points = []
    n = 12
    for z in (z0, z1):
        outer = _radius(d, z) + d["wall"] + 0.03
        across = [half * (2 * i / n - 1) for i in range(n + 1)]
        points += [(x + u, -sqrt(outer**2 - u**2), top + z) for u in across]
    faces = [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)]
    return mesh_object("Yellow tape", points, faces, tape)


def _volume(part):
    """Measure the enclosed volume of a closed mesh in cubic centimetres (millilitres)."""
    mesh = bmesh.new()
    mesh.from_mesh(part.data)
    volume = abs(mesh.calc_volume())
    mesh.free()
    return volume


def _cup(d, x, top, plastic, water):
    """Stand one cup on the tray and fill it to the marked level; return the cup, water and tray-level checks."""
    wall, h, base, level = d["wall"], d["cup_height"], d["base"], d["water_level"]
    cup = _revolve(
        "Cup",
        [(d["bottom_radius"] + wall, 0), (d["top_radius"] + wall, h), (d["top_radius"], h), (d["bottom_radius"], base)],
        (x, 0, top),
        plastic,
    )
    fill = _revolve(
        "Water", [(d["bottom_radius"], base), (_radius(d, level), level)], (x, 0, top), water, bottom=True, top=True
    )
    bpy.context.view_layer.update()
    return cup, fill


def _check_fill(d, fill, top):
    """Check the water surface height and the volume of one fill against the frustum formula."""
    (_, _), (_, _), (z0, z1) = mesh_bounds(fill)
    check_length("Water surface above the table", round(z1 - top, 4), d["water_level"])
    check_length("Water starts on the cup floor", round(z0 - top, 4), d["base"])
    r1, r2, depth = d["bottom_radius"], _radius(d, d["water_level"]), d["water_level"] - d["base"]
    facets = SIDES * sin(tau / SIDES) / tau
    expected = pi * depth / 3 * (r1**2 + r1 * r2 + r2**2) * facets
    volume = _volume(fill)
    if not isclose(volume, expected, rel_tol=1e-4):
        raise ValueError(f"Water volume {volume:.3f} ml, expected {expected:.3f} ml")
    return volume


def _half(d, name, centre, angle, tablet):
    """Build one half of the flat tablet with its chord towards the other half, as a closed solid."""
    r, t, m = d["tablet_radius"], d["tablet_thickness"], 24
    centroid = 4 * r / (3 * pi)
    outline = [(r * cos(pi * i / m), r * sin(pi * i / m) - centroid) for i in range(m + 1)]
    cx, cy, cz = centre
    points = []
    for z in (0, t):
        for u, v in outline:
            points.append((cx + u * cos(angle) - v * sin(angle), cy + u * sin(angle) + v * cos(angle), cz + z))
    n = len(outline)
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    part = mesh_object(name, points, faces, tablet)
    for face in part.data.polygons:
        face.use_smooth = False
    return part


def _check_half(d, half, whole_area):
    """Check one half against the volume of half the faceted disc and return its footprint."""
    m = 24
    facet = m * sin(pi / m) / pi
    expected = whole_area / 2 * d["tablet_thickness"] * facet
    volume = _volume(half)
    if not isclose(volume, expected, rel_tol=1e-3):
        raise ValueError(f"Tablet half {volume:.4f} ml, expected {expected:.4f} ml")
    (x0, x1), (y0, y1), _ = mesh_bounds(half)
    return volume, (x0, x1), (y0, y1)


def _stopwatch(d, x, y, top):
    """Lay a stopwatch face up beside the cups."""
    case = material("Grey stopwatch", (0.2, 0.22, 0.26), (9, 9, 9), 0.005, 0.4)
    glass = material("Pale dial", (0.93, 0.95, 0.96), (14, 14, 14), 0.004, 0.3)
    red = material("Red button", (0.85, 0.12, 0.08), (12, 12, 12), 0.004, 0.4)
    flat_disc("Stopwatch case", (x, y, top + 0.45), d["watch_radius"], 0.9, case, sides=64)
    flat_disc("Dial", (x, y, top + 0.92), d["watch_radius"] - 0.25, 0.04, glass, sides=64)
    # The crown points towards the child at the front of the tray, so the red button shows from the camera.
    front = y - d["watch_radius"] - 0.3
    flat_disc("Button", (x, front, top + 0.45), 0.4, 0.7, red, sides=24)
    box("Hand", (x + 0.5, y + 0.6, top + 0.97), (0.25, 1.3, 0.05), case, 0)
    return x + d["watch_radius"], max(abs(y + d["watch_radius"]), abs(front - 0.4))


def _ruler(d, y, top):
    """Lay a 20 cm ruler along the back of the tray with a tick every centimetre."""
    length, width = d["ruler_length"], d["ruler_width"]
    wood = material("Pale ruler", (0.93, 0.82, 0.55), (14, 14, 14), 0.004, 0.45)
    ink = material("Ruler ink", (0.03, 0.03, 0.03), (10, 10, 10), 0.001)
    box("Ruler", (0, y, top + 0.1), (length, width, 0.2), wood, 0.03)
    for cm in range(int(length) + 1):
        tall = 0.9 if cm % 5 == 0 else 0.5
        box("Tick", (cm - length / 2, y - width / 2 + tall / 2, top + 0.22), (0.1, tall, 0.04), ink, 0)
    return length / 2, y + width / 2


def _tray(d):
    """Build the tray on the table and return its top and inner half-size."""
    sx, sy = d["tray"]
    floor, wall, rim = d["tray_floor"], d["tray_wall"], d["tray_wall_height"]
    tray = material("Violet tray", (0.27, 0.22, 0.37), (8, 8, 8), 0.007)
    box("Tray floor", (0, 0, floor / 2), (sx, sy, floor), tray, 0.15)
    for x in (-1, 1):
        box("Tray side", (x * (sx - wall) / 2, 0, floor + rim / 2), (wall, sy, rim), tray, 0.15)
    for y in (-1, 1):
        box("Tray end", (0, y * (sy - wall) / 2, floor + rim / 2), (sx, wall, rim), tray, 0.15)
    return floor, (sx / 2 - wall, sy / 2 - wall)


def assemble() -> None:
    """Check the paired cups, the equal tablet halves and the room for foam, then leave the start in view."""
    d = dimensions()
    top, (inner_x, inner_y) = _tray(d)
    plastic = material("Clear plastic", (0.66, 0.88, 0.95), (1, 1, 1), 0, 0.11)
    water = material("Water", (0.39, 0.81, 0.95), (1, 1, 1), 0, 0.05)
    clear_wall(plastic)
    liquid(water, (0.4, 0.78, 0.97))
    tablet = material("Orange tablet", (0.96, 0.62, 0.2), (30, 30, 30), 0.03, 0.7)
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)

    volumes = []
    for side in (-1, 1):
        x = side * d["cup_x"]
        cup, fill = _cup(d, x, top, plastic, water)
        volume = _check_fill(d, fill, top)
        volumes.append(volume)
        rim = mesh_bounds(cup)[2][1] - top
        check_length("Cup height", round(rim, 4), d["cup_height"])
        if side < 0:
            z0, z1 = d["tape_from"], d["tape_to"]
            if z0 < d["base"] + 0.5 or z1 > d["cup_height"] - 0.5:
                raise ValueError("Keep the tape on the wall between the floor and the rim")
            if z0 <= d["water_level"]:
                raise ValueError("Keep the tape above the water so that it never hides the tablet")
            _tape_strip(d, x, top, tape)
    if not isclose(volumes[0], volumes[1], rel_tol=1e-9):
        raise ValueError("Both cups must hold the same volume of water")

    whole = d["tablet_radius"] ** 2 * pi
    rim_x = d["cup_x"] + d["top_radius"] + d["wall"]
    halves, reach_x, reach_y = [], rim_x, 0
    for side in (-1, 1):
        centre = (side * d["half_x"], d["half_y"], top)
        half = _half(d, "Half tablet", centre, 0.5 * side, tablet)
        volume, xs, ys = _check_half(d, half, whole)
        halves.append(volume)
        if min(abs(x) for x in xs) <= rim_x:
            raise ValueError("Keep each half tablet clear of the cup beside it")
        reach_x, reach_y = max(reach_x, *map(abs, xs)), max(reach_y, *map(abs, ys))
    if not isclose(halves[0], halves[1], rel_tol=1e-9):
        raise ValueError("Both halves must match")
    width, depth_y = 2 * d["tablet_radius"], d["tablet_radius"]
    if width > 2 * d["bottom_radius"] - 0.4 or depth_y > 2 * d["bottom_radius"] - 0.4:
        raise ValueError("A half tablet must lie flat on the cup floor")
    covered = d["water_level"] - d["base"] - d["tablet_thickness"]
    if covered < 1:
        raise ValueError("The water must cover the tablet by at least 1 cm")
    room = d["cup_height"] - d["water_level"]
    if room < d["foam_room"]:
        raise ValueError("Leave room above the water for the foam")
    watch_x, watch_y = _stopwatch(d, 0, -1.0, top)
    ruler_x, ruler_y = _ruler(d, 6.0, top)
    if max(reach_x, ruler_x) > inner_x or max(watch_y, ruler_y, reach_y) > inner_y:
        raise ValueError("Every part must fit inside the tray")
    if d["cup_x"] - d["top_radius"] - d["wall"] <= watch_x:
        raise ValueError("Keep the stopwatch clear of both cups")
    print(f"Each cup holds {volumes[0]:.1f} ml: {d['water_level'] - d['base']:.2f} cm deep over the floor")
    print(f"Water {d['water_level']:g} cm above the table, {room:g} cm to the rim, {covered:.2f} cm above the tablet")
    print(
        f"Tablet half {halves[0]:.3f} cm3, {width:.2f} by {depth_y:.2f} cm on a {2 * d['bottom_radius']:g} cm cup floor"
    )
    print(
        f"Parts reach {reach_x:.1f} cm sideways and {reach_y:.1f} cm along the tray, inside {inner_x:g} by {inner_y:g}"
    )

    oak = material("Honey oak", (0.74, 0.43, 0.18), (0.32, 8, 4), 0.009)
    box("Table", (0, 0, -1), (250, 250, 2), oak, 0)
    light((-14, 12, 24), (0, 0, 2), 7800, 13)
    light((17, -18, 22), (0, 0, 2), 4600, 16)
