"""Cover a bowl of lukewarm water with a glass lid and check the lid with and without a bag of ice.

Purpose: Check the water depth, the air under the lid, the lid overhang and where the bag of ice rests on the lid.
Scope: Work in centimetres. Treat the bowl as a cone frustum with a flat floor and the lid underside as a
    spherical cap that rests on the outer edge of the bowl rim. The ice is six cubes in a flattened bag around
    the knob. The model freezes the setup. It does not simulate vapour, condensation, drops or melting.
Usage: Run make model cold-lid-cloud or make render cold-lid-cloud from the project root.
Outputs: Print measurements and leave the lid with the bag of ice on the bowl in the shared Blender studio.
Failure: Reject a lid that does not overhang the bowl, too little air above the water, ice that crowds the knob
    or leaves the bag, a bag on too steep a slope or a tray too small for the lid.
Used by: The studio for the cold lid cloud card and the chapter preview.
"""

from math import atan, cos, degrees, pi, sin, sqrt, tau

import bpy
from geometry import beveled_cylinder, mesh_bounds, mesh_object
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = 96


def _close(label, measured, expected, tolerance=0.01):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _clear(name, tint, roughness, alpha):
    """Make a see-through finish for glass, water, ice or a plastic bag."""
    finish = material(name, tint, (1, 1, 1), 0, roughness)
    shader = finish.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Alpha"].default_value = alpha
    return finish


def _revolve(name, profile, finish, caps):
    """Spin (radius, height) points about the vertical axis and close the listed rings with flat faces."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = []
    for ring in range(len(profile) - 1):
        a, b = ring * SIDES, (ring + 1) * SIDES
        faces += [(a + i, a + (i + 1) % SIDES, b + (i + 1) % SIDES, b + i) for i in range(SIDES)]
    for ring, downward in caps:
        ids = range(ring * SIDES, (ring + 1) * SIDES)
        faces.append(tuple(reversed(ids)) if downward else tuple(ids))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def _tray(d):
    """Lay a shallow tray on the table mat and return the height of its floor."""
    (length, width), wall, rim = d["tray"], d["tray_wall"], d["tray_rim"]
    if d["lid_radius"] > min(length, width) / 2 - wall:
        raise ValueError("The lid must fit inside the tray rim")
    steel = material("Enamel tray", (0.05, 0.24, 0.30), (8, 8, 8), 0.002, 0.35)
    box("Tray floor", (0, 0, d["tray_floor"] / 2), (length, width, d["tray_floor"]), steel, 0.1)
    for sign in (-1, 1):
        box("Tray rim", (sign * (length - wall) / 2, 0, rim / 2), (wall, width, rim), steel, 0.2)
        box("Tray rim", (0, sign * (width - wall) / 2, rim / 2), (length, wall, rim), steel, 0.2)
    return d["tray_floor"]


def _bowl_and_water(d, floor):
    """Stand the bowl on the tray, pour the water and return the rim height, water height and inner radius."""
    rt, rb, h, w, base = (d[k] for k in ("bowl_top", "bowl_base", "bowl_height", "bowl_wall", "bowl_floor"))
    glass = _clear("Bowl glass", (0.30, 0.52, 0.62), 0.04, 0.30)
    bowl = _revolve(
        "Clear bowl",
        [(rb + w, floor), (rt + w, floor + h), (rt, floor + h), (rb, floor + base)],
        glass,
        ((0, True), (3, False)),
    )
    (x0, x1), _, (z0, z1) = mesh_bounds(bowl)
    _close("Bowl across the rim", x1 - x0, 2 * (rt + w))
    _close("Bowl height", z1 - z0, h)

    def inner(z):
        return rb + (rt - rb) * (z - floor - base) / (h - base)

    depth = d["water_depth"]
    low, high = floor + base, floor + base + depth
    r0, r1 = inner(low), inner(high)
    water = _clear("Lukewarm water", (0.06, 0.36, 0.72), 0.05, 0.85)
    pool = _revolve("Water", [(r0 - 0.02, low + 0.01), (r1 - 0.02, high)], water, ((0, True), (1, False)))
    (x0, x1), _, (z0, z1) = mesh_bounds(pool)
    _close("Water surface across", x1 - x0, 2 * (r1 - 0.02))
    volume = pi * depth * (r0**2 + r0 * r1 + r1**2) / 3
    print(
        f"Bowl {2 * rt:g} cm across inside, {h:g} cm tall; water {depth:g} cm deep, {volume:.0f} ml, {2 * r1:.1f} cm across"
    )
    return floor + h, high, inner


def _lid(d, rim_z, water_z, inner):
    """Rest the glass lid on the outer edge of the rim and return the height of its top surface at a radius."""
    big, rise, t, rt, w = (d[k] for k in ("lid_radius", "lid_rise", "lid_glass", "bowl_top", "bowl_wall"))
    sphere = (big**2 + rise**2) / (2 * rise)
    contact = rt + w
    overhang = big - contact
    if overhang < d["overhang_min"]:
        raise ValueError("The lid must overhang the bowl rim all round")
    edge = rim_z - (sqrt(sphere**2 - contact**2) - sqrt(sphere**2 - big**2))

    def under(r):
        return edge + sqrt(sphere**2 - r**2) - sqrt(sphere**2 - big**2)

    def top(r):
        return under(r) + t

    radii = [0.4 + (big - 0.4) * i / 24 for i in range(25)]
    profile = [(r, under(r)) for r in radii] + [(r, top(r)) for r in reversed(radii)]
    lid = _revolve("Glass lid", profile, _clear("Lid glass", (0.45, 0.64, 0.72), 0.03, 0.10), ((0, True), (49, False)))
    (x0, x1), _, _ = mesh_bounds(lid)
    _close("Lid across", x1 - x0, 2 * big)
    _close("Lid on the rim", under(contact), rim_z)
    if inner(rim_z) > contact:
        raise ValueError("The rim must be wider than the inner bowl")
    rim_gap, centre_gap = under(rt) - water_z, under(0) - water_z
    if rim_gap < d["headspace_min"]:
        raise ValueError("Leave more air between the water and the lid")
    knob = d["knob_height"]
    plastic = material("Black knob", (0.03, 0.03, 0.035), (12, 12, 12), 0.002, 0.4)
    beveled_cylinder("Knob", (0, 0, top(0) + knob / 2), d["knob_radius"], knob, plastic)
    print(
        f"Lid {2 * big:g} cm across overhangs the rim by {overhang:.1f} cm; "
        f"air above the water {rim_gap:.1f} cm at the rim and {centre_gap:.1f} cm at the centre"
    )
    print(f"Without ice: knob top {top(0) + knob - d['tray_floor']:.1f} cm above the tray")
    return top, sphere


def _ice_bag(d, top, sphere):
    """Lay six ice cubes around the knob inside a flattened bag and check they rest on the lid."""
    cube, ring, count, radius = d["ice"], d["ice_ring"], d["ice_count"], d["bag_radius"]
    half_diagonal = cube * sqrt(2) / 2
    clear = ring - half_diagonal - d["knob_radius"]
    reach = ring + half_diagonal
    slope = degrees(atan(radius / sqrt(sphere**2 - radius**2)))
    if clear <= 0 or reach > radius - 0.2:
        raise ValueError("The ice must sit between the knob and the edge of the bag")
    if slope > d["slope_max"]:
        raise ValueError("The bag would slide off the lid")
    if radius > d["bowl_top"] - 2:
        raise ValueError("Keep the bag inside the bowl rim so the lid stays balanced")
    ice = _clear("Ice", (0.45, 0.74, 0.94), 0.12, 0.85)
    for k in range(count):
        angle = tau * k / count
        part = box("Ice cube", (ring * cos(angle), ring * sin(angle), top(ring) + cube / 2), (cube,) * 3, ice, 0.35)
        part.rotation_euler[2] = angle
    centre = top(0) + d["bag_height"] / 2 - d["bag_sink"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1, location=(0, 0, centre))
    bag = bpy.context.object
    bag.name = "Freezer bag"
    bag.scale = (radius, radius, d["bag_height"] / 2)
    bag.data.materials.append(_clear("Freezer bag film", (0.92, 0.96, 1.0), 0.2, 0.10))
    for face in bag.data.polygons:
        face.use_smooth = True
    seal = material("Blue zip", (0.05, 0.3, 0.75), (4, 4, 4), 0.001, 0.4)
    box("Zip seal", (radius + 0.3, 0, centre), (0.9, 5, 0.25), seal, 0.08)
    bag_top = centre + d["bag_height"] / 2
    if top(ring) + cube > bag_top - 0.1:
        raise ValueError("The bag must close over the ice")
    print(
        f"With ice: {count} cubes of {cube:g} cm, {clear:.1f} cm clear of the knob, {radius - reach:.1f} cm inside the bag; "
        f"lid slope under the bag edge {slope:.1f} degrees; bag top {bag_top - d['tray_floor']:.1f} cm above the tray"
    )


def assemble() -> None:
    """Check the bowl, the water and both lid settings, then keep the lid with ice for the opening view."""
    d = dimensions()
    floor = _tray(d)
    rim_z, water_z, inner = _bowl_and_water(d, floor)
    top, sphere = _lid(d, rim_z, water_z, inner)
    _ice_bag(d, top, sphere)
    table = material("Pale maple", (0.75, 0.58, 0.40), (0.4, 9, 8), 0.009)
    kitchen_table(44, 34, table)
    light((-30, -40, 60), (0, 0, 6), 70000, 40)
    light((40, 25, 45), (0, 0, 6), 45000, 30)
    light((0, -70, 30), (0, 0, 6), 30000, 50)
