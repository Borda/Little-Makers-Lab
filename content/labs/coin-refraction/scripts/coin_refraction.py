"""Assemble an opaque bowl with a marked strip of tape, a coin and a cup of water for the refraction card.

Purpose: Give the illustrator a centimetre-scale setup and check that both water levels fit.
Scope: Make a slightly tapered bowl on a spill tray. Keep the coin fixed at its centre through all trials.
    The saved scene shows the dry bowl before the test, so the picture does not give the result away.
    The sight line check assumes flat water, one eye and a thin coin that has just vanished behind the rim.
Usage: Run make model coin-refraction or make render coin-refraction from the repository root.
Outputs: Populate the shared Blender scene with the bowl, tape strip, coin, tray and a cup of water.
Failure: Raise ValueError if a part misses its place, a water level reaches the rim or the coin stays hidden at 4 cm.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import asin, atan2, cos, isclose, pi, sin, tan

import bpy
from geometry import evaluated_box_bounds, mesh_object
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _lathe(name, profile, finish, *, caps=False):
    """Turn a radial section into a mesh with an explicit winding for its caps."""
    steps = 96
    angles = [2 * pi * index / steps for index in range(steps)]
    vertices = [(radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces = []
    for row in range(len(profile) - 1):
        for index in range(steps):
            a = row * steps + index
            b = row * steps + (index + 1) % steps
            faces.append((a, b, b + steps, a + steps))
    if caps:
        faces.extend([tuple(reversed(range(steps))), tuple(range(len(vertices) - steps, len(vertices)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    for poly in mesh.polygons:
        poly.use_smooth = len(poly.vertices) == 4
    return part


def _visible_share(radius: float, depth: float, coin: float, water: float) -> float:
    """Return the visible share of the coin when the rim just hid all of it in the dry bowl."""
    angle = atan2(radius + coin / 2, depth)
    below = asin(sin(angle) / 1.333)
    nearest = -radius + (depth - water) * tan(angle) + water * tan(below)
    return max(0.0, min(1.0, (coin / 2 - nearest) / coin))


def _marked_strip(d: dict, foot: float, floor: float) -> None:
    """Lay the strip along the inside of the far wall and draw its two level marks."""
    rise = d["bowl_diameter"] / 2 - foot
    half = d["strip_width"] / 2

    def band(name, low, high, half_width, lift, finish):
        def at(x, z, off):
            return (x, foot + rise * z / d["bowl_depth"] - 0.09 - off, floor + z)

        corners = [(-half_width, low), (half_width, low), (half_width, high), (-half_width, high)]
        front = [at(x, z, lift) for x, z in corners]
        back = [at(x, z, lift - 0.02) for x, z in corners]
        faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        return mesh_object(name, front + back, faces, finish)

    tape = material("Yellow masking tape", (0.92, 0.63, 0.10), (12, 12, 12), 0.004)
    ink = material("Marker line", (0.02, 0.03, 0.06), (12, 12, 12), 0)
    strip = band("Tape strip", 0.03, d["strip_length"] - 0.25, half, 0.02, tape)
    for level in d["water_depths"][1:]:
        band("Level mark", level - 0.06, level + 0.06, half * 0.85, 0.045, ink)
    _, (_, back), (base, top) = evaluated_box_bounds(strip)
    if back > foot + rise or base < floor or top > floor + d["bowl_depth"]:
        raise ValueError("The strip must stay on the inside wall below the rim")


def _cup_of_water(d: dict) -> None:
    """Stand a clear cup beside the tray with enough water for the deeper level."""
    x, radius, height = d["tray_width"] / 2 + 6.5, d["cup_diameter"] / 2, d["cup_height"]
    clear = material("Clear plastic cup", (0.85, 0.95, 1), (1, 1, 1), 0)
    clear_wall(clear)
    water = material("Clear water", (0.19, 0.61, 0.78), (1, 1, 1), 0)
    liquid(water, tint=(0.40, 0.75, 0.94), ripple=0.02)
    low = 0.8 * radius
    cup = _lathe("Cup", [(low, 0), (radius, height), (radius - 0.12, height), (low - 0.12, 0.2)], clear, caps=True)
    fill = 0.8 * height
    wide = low + (radius - low) * fill / height - 0.13
    pool = _lathe("Water in the cup", [(low - 0.13, 0.21), (wide, fill)], water, caps=True)
    for part in (cup, pool):
        part.location.x = x
        part.location.y = -1.5


def assemble() -> None:
    """Check the bowl, coin and both water levels before saving the dry setup."""
    d = dimensions()
    wall = d["bowl_wall"]
    dry_base = d["tray_base"]
    floor = dry_base + d["bowl_base"]
    rim = floor + d["bowl_depth"]
    radius = d["bowl_diameter"] / 2
    foot_radius = 0.82 * radius
    teal = material("Dark teal plastic bowl", (0.025, 0.31, 0.32), (20, 20, 20), 0.004, 0.3)
    bowl = _lathe(
        "Opaque bowl",
        [(foot_radius + wall, dry_base), (radius + wall, rim), (radius, rim), (foot_radius, floor)],
        teal,
        caps=True,
    )
    tray_mat = material("Sand coloured wooden tray", (0.77, 0.57, 0.28), (18, 19, 20), 0.006, 0.45)
    w, h, lip = d["tray_width"], d["tray_depth"], d["tray_lip"]
    tray = box("Tray floor", (0, 0, dry_base / 2), (w, h, dry_base), tray_mat, 0.07)
    for side in (-1, 1):
        box("Tray long lip", (0, side * (h - lip) / 2, dry_base + lip / 2), (w, lip, lip), tray_mat, 0.09)
        box("Tray short lip", (side * (w - lip) / 2, 0, dry_base + lip / 2), (lip, h - 2 * lip, lip), tray_mat, 0.09)
    (a, b), (c, e), (base, top) = evaluated_box_bounds(bowl)
    (left, right), (near, far), (_, tray_top) = evaluated_box_bounds(tray)
    if not (left + lip < a < b < right - lip and near + lip < c < e < far - lip):
        raise ValueError("The tray needs room around the rim of the bowl")
    if not isclose(base, tray_top, abs_tol=1e-5):
        raise ValueError("The bowl must sit on the tray floor")
    copper = material("Copper coin", (0.57, 0.24, 0.066), (22, 22, 22), 0.006, 0.24)
    copper.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.74
    coin_t = d["coin_thickness"]
    cr = d["coin_diameter"] / 2
    coin_top = floor + coin_t
    coin = _lathe("Coin", [(cr, floor), (cr, coin_top - 0.025), (cr - 0.07, coin_top)], copper, caps=True)
    (coin_left, coin_right), _, (contact, _) = evaluated_box_bounds(coin)
    if not (isclose(contact, floor, abs_tol=1e-5) and coin_left == -coin_right and coin_right < foot_radius):
        raise ValueError("The coin must be centred and flat on the bowl floor")
    dry, low, high = d["water_depths"]
    if not dry == 0 < coin_t < low < high < top - floor + 1e-5:
        raise ValueError("Compare the dry floor and two increasing levels below the rim")
    water_mat = material("Clear water for the level check", (0.19, 0.61, 0.78), (1, 1, 1), 0)
    for level in (low, high):
        # The water shares the inner wall's taper. An imperceptible inset avoids coplanar faces.
        fill_radius = foot_radius + (radius - foot_radius) * level / d["bowl_depth"]
        water = _lathe(
            "Water", [(foot_radius - 0.006, floor + 0.004), (fill_radius - 0.006, floor + level)], water_mat, caps=True
        )
        (_, x), _, (_, surface) = evaluated_box_bounds(water)
        if not (
            coin_right < x < fill_radius and coin_top < surface < top and isclose(surface - floor, level, abs_tol=1e-5)
        ):
            raise ValueError("Water must submerge the coin and remain clear of the rim")
        print(f"Water depth {surface - floor:.2f} cm; {top - surface:.2f} cm below rim")
        bpy.data.objects.remove(water, do_unlink=True)
        print(f"Coin in view at that depth {_visible_share(radius, top - floor, 2 * cr, level):.0%}")
    if _visible_share(radius, top - floor, 2 * cr, high) < 1:
        raise ValueError("The whole coin must come into view at the deeper level")
    _marked_strip(d, foot_radius, floor)
    _cup_of_water(d)
    print(f"Coin diameter {coin_right - coin_left:.2f} cm, centred on bowl floor; dry level 0 cm")
    desk = material("Dusty blue tabletop", (0.10, 0.17, 0.27), (18, 18, 18), 0.008)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.08)
    light((-8, -4, 18), (0, 0, 0), 3100, 12)
    light((10, 7, 17), (0, 0, 0), 1400, 10)
