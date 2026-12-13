"""Assemble an opaque bowl, a coin, and the water levels for the refraction card.

Purpose: Give the illustrator a centimetre-scale setup and check that all still-water levels fit.
Scope: Make a slightly tapered bowl on a spill tray. Keep the coin fixed at its centre through all trials.
    The saved scene illustrates the highest water level from above. Its viewpoint differs from the child's
    low observation point. The geometry checks do not predict whether the rim hides the coin.
Usage: Run make model coin-refraction or make render coin-refraction from the repository root.
Outputs: Populate the shared Blender scene with the bowl, coin, highest water layer and tray.
Failure: Raise ValueError if the coin misses the floor, the bowl exceeds the tray or a water level reaches the rim.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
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


def _bounds(obj):
    """Measure finished mesh bounds in the studio coordinate system."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def assemble() -> None:
    """Check the bowl, coin and all three water levels before saving the full trial."""
    d = dimensions()
    wall = d["bowl_wall"]
    dry_base = d["tray_base"]
    floor = dry_base + d["bowl_base"]
    rim = floor + d["bowl_depth"]
    radius = d["bowl_diameter"] / 2
    foot_radius = 0.82 * radius
    teal = material("Dark teal bowl", (0.025, 0.31, 0.32), (20, 20, 20), 0.004, 0.3)
    bowl = _lathe(
        "Opaque bowl",
        [(foot_radius + wall, dry_base), (radius + wall, rim), (radius, rim), (foot_radius, floor)],
        teal,
        caps=True,
    )
    tray_mat = material("Sand coloured tray", (0.77, 0.57, 0.28), (18, 19, 20), 0.006, 0.45)
    w, h, lip = d["tray_width"], d["tray_depth"], d["tray_lip"]
    tray = box("Tray floor", (0, 0, dry_base / 2), (w, h, dry_base), tray_mat, 0.07)
    for side in (-1, 1):
        box("Tray long lip", (0, side * (h - lip) / 2, dry_base + lip / 2), (w, lip, lip), tray_mat, 0.09)
        box("Tray short lip", (side * (w - lip) / 2, 0, dry_base + lip / 2), (lip, h - 2 * lip, lip), tray_mat, 0.09)
    (a, b), (c, e), (base, top) = _bounds(bowl)
    (left, right), (near, far), (_, tray_top) = _bounds(tray)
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
    (coin_left, coin_right), _, (contact, _) = _bounds(coin)
    if not (isclose(contact, floor, abs_tol=1e-5) and coin_left == -coin_right and coin_right < foot_radius):
        raise ValueError("The coin must be centred and flat on the bowl floor")
    dry, low, high = d["water_depths"]
    if not dry == 0 < coin_t < low < high < top - floor + 1e-5:
        raise ValueError("Compare the dry floor and two increasing levels below the rim")
    water_mat = bpy.data.materials.new("Clear water")
    water_mat.use_nodes = True
    water_shader = water_mat.node_tree.nodes["Principled BSDF"]
    water_shader.inputs["Base Color"].default_value = (0.85, 0.99, 1.0, 1)
    water_shader.inputs["Transmission Weight"].default_value = 1
    water_shader.inputs["Roughness"].default_value = 0.075
    water_shader.inputs["IOR"].default_value = 1.333
    for level in (low, high):
        # The water shares the inner wall's taper. An imperceptible inset avoids coplanar faces.
        fill_radius = foot_radius + (radius - foot_radius) * level / d["bowl_depth"]
        water = _lathe(
            "Water", [(foot_radius - 0.006, floor + 0.004), (fill_radius - 0.006, floor + level)], water_mat, caps=True
        )
        (_, x), _, (_, surface) = _bounds(water)
        if not (
            coin_right < x < fill_radius and coin_top < surface < top and isclose(surface - floor, level, abs_tol=1e-5)
        ):
            raise ValueError("Water must submerge the coin and remain clear of the rim")
        print(f"Water depth {surface - floor:.2f} cm; {top - surface:.2f} cm below rim")
        if level == low:
            bpy.data.objects.remove(water, do_unlink=True)
    print(f"Coin diameter {coin_right - coin_left:.2f} cm, centred on bowl floor; dry level 0 cm")
    desk = material("Dusty blue tabletop", (0.10, 0.17, 0.27), (18, 18, 18), 0.008)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.08)
    light((-8, -4, 18), (0, 0, 0), 3100, 12)
    light((10, 7, 17), (0, 0, 0), 1400, 10)
