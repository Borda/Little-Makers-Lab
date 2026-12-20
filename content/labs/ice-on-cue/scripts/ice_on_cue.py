"""Check the layout of a bowl of water drops and an ice cube on a level tray.

Purpose: Check that the film supports six separate droplets and that the bowl and ice fit the tray.
Scope: Work in centimetres and model the set-up before contact, without modelling freezing.
Usage: Run make model ice-on-cue or make render ice-on-cue from the project root.
Outputs: Print bounds and leave the pre-test arrangement in the Blender studio.
Failure: Reject samples that overlap, leave the film or do not fit the tray.
Used by: The opening artwork and chapter preview for Ice on cue.
"""

from math import cos, hypot, sin, tau

import bpy
from geometry import beveled_cylinder, mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the stretched film, water drops and ice on the same level tray."""
    d = dimensions()
    tray_length, tray_width = d["tray"]
    tray = material("Tray enamel", (0.32, 0.50, 0.46), (2, 2, 2), 0.01)
    bowl = material("Navy plastic", (0.015, 0.042, 0.095), (2, 2, 2), 0.01, 0.44)
    film = material("Clear film", (0.14, 0.22, 0.30), (8, 8, 8), 0.004, 0.3)
    film.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.85
    water = material("Water", (0.64, 0.86, 0.94), (1, 1, 1), 0, 0.08)
    water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 1.0
    water.node_tree.nodes.get("Principled BSDF").inputs["IOR"].default_value = 1.333
    ice = material("Ice", (0.67, 0.87, 0.95), (6, 6, 6), 0.07, 0.23)
    tabletop = material("Tabletop", (0.25, 0.15, 0.09), (2, 16, 5), 0.01)

    bowl_x, radius, height = d["bowl_x"], d["bowl_radius"], d["bowl_height"]
    inner = d["bowl_inside_radius"]
    if inner < 5 or radius <= inner or height <= 0.4:
        raise ValueError("The bowl needs a ten-centimetre opening and a wall below the stretched film")
    box("Bench", (0, 0, -0.7), (150, 100, 1), tabletop, 0.2)
    box("Tray", (0, 0, -0.1), (tray_length, tray_width, 0.2), tray, 0.2)
    for sign in (-1, 1):
        box("Tray end", (sign * (tray_length / 2 - 0.2), 0, 0.25), (0.4, tray_width, 0.5), tray, 0.15)
        box("Tray side", (0, sign * (tray_width / 2 - 0.2), 0.25), (tray_length, 0.4, 0.5), tray, 0.15)
    base = beveled_cylinder("Bowl base", (bowl_x, 0, 0.12), radius * 0.77, 0.24, bowl)
    # The upper ring joins the outside and inside of the actual open bowl rim.
    sides = 64
    rings = [(radius * 0.77, 0), (radius, height), (inner, height), (inner * 0.77, 0.24)]
    vertices = [
        (bowl_x + r * cos(tau * i / sides), r * sin(tau * i / sides), z) for r, z in rings for i in range(sides)
    ]
    faces = [
        (ring * sides + i, ring * sides + (i + 1) % sides, (ring + 1) * sides + (i + 1) % sides, (ring + 1) * sides + i)
        for ring in range(len(rings) - 1)
        for i in range(sides)
    ]
    wall = mesh_object("Bowl wall and rim", vertices, faces, bowl)
    for polygon in wall.data.polygons:
        polygon.use_smooth = True
    wrap = beveled_cylinder("Stretched cling film", (bowl_x, 0, height + 0.02), radius, 0.04, film)
    side = d["ice_side"]
    cube = box("Ice cube", (d["ice_x"], 0, side / 2), (side, side, side), ice, 0.12)
    tray_bounds = ((-tray_length / 2 + 0.4, tray_length / 2 - 0.4), (-tray_width / 2 + 0.4, tray_width / 2 - 0.4))
    for part in (wall, wrap, cube, base):
        if any(
            lo < left - 0.001 or hi > right + 0.001 for (lo, hi), (left, right) in zip(mesh_bounds(part), tray_bounds)
        ):
            raise ValueError(f"{part.name} crosses the tray rim")
    if mesh_bounds(cube)[0][0] <= mesh_bounds(wall)[0][1]:
        raise ValueError("The ice must rest beside the bowl")
    r, spacing = d["drop_radius"], d["drop_spacing"]
    top = mesh_bounds(wrap)[2][1]
    if spacing <= 2 * r or hypot(spacing, spacing / 2) + r >= inner:
        raise ValueError("The six drops must be apart and supported inside the rim")
    for x in (-spacing, 0, spacing):
        for y in (-spacing / 2, spacing / 2):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(bowl_x + x, y, top + d["drop_height"] / 2))
            drop = bpy.context.object
            drop.name = "Water drop"
            drop.scale = (r, r, d["drop_height"] / 2)
            drop.data.materials.append(water)
            for polygon in drop.data.polygons:
                polygon.use_smooth = True
            if abs(mesh_bounds(drop)[2][0] - top) > 0.001:
                raise ValueError("The drop must touch the film")
    print(f"Six {20 * r:g} mm droplets at {spacing:g} cm centres over a {2 * inner:g} cm opening")
    print(f"Bowl and {side:g} cm ice cube sit apart inside a {tray_length:g} × {tray_width:g} cm tray")
    light((-8, -10, 15), (0, 0, 2), 1800, 6)
    light((7, 9, 12), (0, 0, 2), 1700, 9)
