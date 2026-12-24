"""Stretch elastic fabric over a bowl, rest an orange in it and check the marble start.

Purpose: Check the fabric reach over the bowl, the orange clearance, the slope at the start mark and the marble seat.
Scope: Work in centimetres from the prepared geometry. The fabric follows a pull-like profile that falls steeply near
    the orange and flattens towards the rim. The profile is a design choice that imitates a loaded sheet. It is not a
    measured shape. The view shows the model before the first run. It does not simulate the marble's path, friction or the sag of fabric.
Usage: Run make model gravity-well or make render gravity-well from the project root.
Outputs: Print measurements and leave the marble resting on the towel in the shared Blender studio.
Failure: Reject fabric that cannot reach the band, an orange that touches the bowl base, a start slope too flat to
    roll the marble or a marble that touches the band, the rim or the orange.
Used by: The studio for the gravity well card and the chapter preview.
"""

from math import atan, cos, degrees, hypot, sin, sqrt, tau

import bpy
from geometry import check_length, mesh_bounds, mesh_object
from playroom import kitchen_table
from studio import dimensions, light, material

SEGMENTS = 96


def _close(label, measured, expected, tolerance=0.02):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _revolve(name, profile, finish, *, closed=True):
    """Revolve a list of (radius, height) points around the vertical axis through the origin."""
    vertices = [
        (r * cos(tau * i / SEGMENTS), r * sin(tau * i / SEGMENTS), z) for i in range(SEGMENTS) for r, z in profile
    ]
    count = len(profile)
    faces = []
    for i in range(SEGMENTS):
        a, b = count * i, count * ((i + 1) % SEGMENTS)
        faces.extend(
            (a + j, b + j, b + (j + 1) % count, a + (j + 1) % count) for j in range(count if closed else count - 1)
        )
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _outer_radius(d, z):
    """Return the outside radius of the bowl wall at height z (zero at the rim, negative below)."""
    rim, base = d["bowl_diameter"] / 2 + d["bowl_wall"], d["bowl_base_diameter"] / 2 + d["bowl_wall"]
    return rim - (rim - base) * (-z) / d["bowl_height"]


def _inner_radius(d, z):
    """Return the inside radius of the bowl wall at height z."""
    return _outer_radius(d, z) - d["bowl_wall"]


def _bowl(d):
    """Build a hollow, slightly flared bowl with its rim in the plane z = 0."""
    height, wall = d["bowl_height"], d["bowl_wall"]
    profile = [
        (0, -height + wall),
        (_inner_radius(d, -height + wall), -height + wall),
        (d["bowl_diameter"] / 2, 0),
        (d["bowl_diameter"] / 2 + wall, 0),
        (_outer_radius(d, -height), -height),
        (0, -height),
    ]
    china = material("White bowl", (0.9, 0.88, 0.82), (3, 3, 3), 0.002, 0.22)
    return _revolve("Bowl", profile, china)


def _depth(d, r):
    """Height of the stretched fabric at radius r, from the orange contact circle to the rim."""
    rc, rim, depth = d["contact_radius"], d["bowl_diameter"] / 2, d["dip_depth"]
    return -depth * (1 / r - 1 / rim) / (1 / rc - 1 / rim)


def _slope(d, r):
    """Slope dz/dr of the stretched fabric at radius r."""
    rc, rim, depth = d["contact_radius"], d["bowl_diameter"] / 2, d["dip_depth"]
    return depth / (r * r) / (1 / rc - 1 / rim)


def _path_length(d):
    """Return the fabric length from the contact circle over the rim and down to the band."""
    rc, rim = d["contact_radius"], d["bowl_diameter"] / 2
    steps = 400
    total = 0.0
    for i in range(steps):
        r0 = rc + (rim - rc) * i / steps
        r1 = rc + (rim - rc) * (i + 1) / steps
        total += hypot(r1 - r0, _depth(d, r1) - _depth(d, r0))
    wall = hypot(_outer_radius(d, 0) - _outer_radius(d, -d["band_drop"]), d["band_drop"])
    return total + d["bowl_wall"] + wall


def _fabric(d):
    """Lay the fabric on the orange, across the dip and over the rim down to the band."""
    rc, rim, ro = d["contact_radius"], d["bowl_diameter"] / 2, d["orange_diameter"] / 2
    top = 0.06
    zo = -d["dip_depth"] + sqrt(ro**2 - rc**2)
    profile = [(r, zo - sqrt(ro**2 - r**2) + 0.04) for r in (0, 1, 2)]
    profile += [(rc * (rim / rc) ** (i / 36), top + _depth(d, rc * (rim / rc) ** (i / 36))) for i in range(37)]
    profile += [(rim + d["bowl_wall"] + 0.06, top)]
    steps = 4
    profile += [
        (_outer_radius(d, -d["band_drop"] * i / steps) + 0.06, -d["band_drop"] * i / steps) for i in range(1, steps + 1)
    ]
    wool = material("Mint tights", (0.2, 0.62, 0.55), (60, 60, 60), 0.004, 0.8)
    part = _revolve("Fabric", profile, wool, closed=False)
    thickness = part.modifiers.new("Thickness", "SOLIDIFY")
    thickness.thickness = 0.08
    thickness.offset = 1
    return part, zo


def _band(d):
    """Wrap a rubber band round the bowl, just under the rim."""
    z = -d["band_drop"]
    major = _outer_radius(d, z) + 0.06 + 0.08 + d["band_thickness"] / 2
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major,
        minor_radius=d["band_thickness"] / 2,
        major_segments=96,
        minor_segments=8,
        location=(0, 0, z),
    )
    ring = bpy.context.object
    ring.name = "Rubber band"
    ring.data.materials.append(material("Yellow band", (0.95, 0.72, 0.1), (20, 20, 20), 0.003, 0.5))
    return ring


def _sphere(name, radius, centre, finish):
    """Add a smooth sphere with a physical radius in centimetres."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius, location=centre)
    ball = bpy.context.object
    ball.name = name
    ball.data.materials.append(finish)
    for face in ball.data.polygons:
        face.use_smooth = True
    return ball


def _mark_and_marble(d):
    """Put the tape start mark on the fabric near the rim and seat the marble on it."""
    rim, rm, rs = d["bowl_diameter"] / 2, d["marble_diameter"] / 2, d["start_radius"]
    slope = _slope(d, rs)
    norm = sqrt(1 + slope**2)
    z = 0.06 + _depth(d, rs)
    if degrees(atan(slope)) < d["slope_min"]:
        raise ValueError("The start slope is too flat to roll the marble")
    if rs + rm >= rim - 0.5:
        raise ValueError("The marble must start clear of the rim")
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    r0, r1 = rs - d["tape_length"] / 2, rs + d["tape_length"] / 2
    half = d["tape_width"] / 2
    quad = [(r0, -half), (r1, -half), (r1, half), (r0, half)]
    vertices = [(r, y, 0.06 + _depth(d, sqrt(r * r + y * y)) + 0.05) for r, y in quad]
    mesh_object("Start mark", vertices, [(0, 1, 2, 3)], tape)
    centre = (rs - rm * slope / norm, 0, z + rm / norm)
    marble = _sphere("Marble", rm, centre, material("Violet marble", (0.42, 0.18, 0.7), (4, 4, 4), 0.001, 0.12))
    return marble, slope


def assemble() -> None:
    """Check the fabric, the orange and the marble start, then keep them for the opening view."""
    d = dimensions()
    rim, ro = d["bowl_diameter"] / 2, d["orange_diameter"] / 2
    if d["contact_radius"] >= ro:
        raise ValueError("The fabric must touch the orange below its equator")
    bowl = _bowl(d)
    (x0, x1), _, (z0, z1) = mesh_bounds(bowl)
    _close("Bowl diameter", x1 - x0, d["bowl_diameter"] + 2 * d["bowl_wall"])
    _close("Bowl height", z1 - z0, d["bowl_height"])
    fabric, zo = _fabric(d)
    print(f"Fabric top {mesh_bounds(fabric)[2][1]:.3f} cm above the rim plane")
    needed = _path_length(d)
    reach = d["fabric_square"] / 2 * d["stretch"]
    if needed > reach:
        raise ValueError(f"Fabric must reach {needed:.1f} cm from the middle, the square reaches {reach:.1f} cm")
    print(
        f"Fabric: {needed:.1f} cm needed from the middle to the band, {reach:.1f} cm reached with the square stretched"
    )
    orange = _sphere("Orange", ro, (0, 0, zo), material("Orange peel", (0.95, 0.42, 0.03), (40, 40, 40), 0.02, 0.5))
    _, _, (oz0, oz1) = mesh_bounds(orange)
    _close("Orange diameter", oz1 - oz0, d["orange_diameter"])
    clearance = oz0 - (-d["bowl_height"] + d["bowl_wall"])
    if clearance < d["clearance_min"]:
        raise ValueError("Keep the orange off the bowl base")
    print(
        f"Orange: {oz1 - oz0:g} cm across, {clearance:.2f} cm above the bowl base, top {oz1:.2f} cm above the rim plane"
    )
    band = _band(d)
    (b0, b1), _, _ = mesh_bounds(band)
    _close("Band outside diameter", b1 - b0, 2 * (_outer_radius(d, -d["band_drop"]) + 0.14 + d["band_thickness"]), 0.06)
    marble, slope = _mark_and_marble(d)
    (m0, m1), _, _ = mesh_bounds(marble)
    _close("Marble diameter", m1 - m0, d["marble_diameter"])
    gap = d["start_radius"] - d["marble_diameter"] / 2 - ro
    print(
        f"Marble: {d['marble_diameter']:g} cm across at {d['start_radius']:g} cm from the middle, slope {degrees(atan(slope)):.1f} degrees, "
        f"{rim - d['start_radius'] - d['marble_diameter'] / 2:.2f} cm from the rim, {gap:.1f} cm from the orange"
    )
    check_length("Fabric square half side", d["fabric_square"] / 2, 17.5)
    inner = _inner_radius(d, oz0)
    print(
        f"Bowl: {d['bowl_diameter']:g} cm across, {d['bowl_height']:g} cm deep, inside {2 * inner:.1f} cm across at the bottom of the orange"
    )
    # Everything above was built with the rim in the plane z = 0. Stand the bowl on the towel.
    for part in [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]:
        part.location.z += d["bowl_height"] + 0.04
    # The start is checked above. A marble cannot rest on the slope by itself, so it waits on the towel.
    marble.location = (d["marble_wait"], 0, 0.04 + d["marble_diameter"] / 2)
    kitchen_table(d["towel"][0], d["towel"][1], material("Blue towel", (0.12, 0.33, 0.55), (30, 30, 30), 0.006, 0.9))
    light((-60, -150, 190), (0, 0, 0), 200000, 110)
    light((120, 80, 170), (0, 0, -3), 110000, 100)
    light((-150, 40, 55), (0, 0, 6), 60000, 60)
