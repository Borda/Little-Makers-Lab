"""Build the dropper and its squeeze bottle for the illustrated card.

Purpose: Check that the ballasted dropper clears the bottle neck and fits at all illustrated heights.
Scope: Assemble the clean PET bottle, clipped dropper, ballast and practice cup from centimetre measurements.
    The fixed dropper positions illustrate room for travel. The geometry omits thread details and liquid dynamics.
Usage: Run make model dropper-submarine or make render dropper-submarine from the repository root.
Outputs: Add the equipment, tray and lighting to the shared studio and log the entrance and travel clearances.
Failure: Raise ValueError if the shoulder traps the diver, the stem cannot stay open or the tray is too small.
Used by: The shared Blender studio for model checks and the illustrated opening view.
"""

from math import cos, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _surface(name, profile, finish, centre, segments=64, open_ends=False):
    """Build matching circular sections around a vertical axis."""
    cx, cy = centre
    vertices = [
        (cx + radius * cos(i * tau / segments), cy + radius * sin(i * tau / segments), height)
        for radius, height in profile
        for i in range(segments)
    ]
    faces = [
        (start + i, start + (i + 1) % segments, start + (i + 1) % segments + segments, start + i + segments)
        for start in range(0, len(vertices) - segments, segments)
        for i in range(segments)
    ]
    if not open_ends:
        faces.extend([tuple(reversed(range(segments))), tuple(range(len(vertices) - segments, len(vertices)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = segments > 6 and len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def assemble() -> None:
    """Check the neck and playing space and keep the diver near the cap."""
    d = dimensions()
    height, radius, wall, neck = (d[k] for k in ("bottle_height", "bottle_radius", "bottle_wall", "bottle_mouth"))
    x = d["bottle_x"]
    body_profile = [
        (radius - 0.56, 0),
        (radius - 0.24, 0.12),
        (radius - 0.07, 0.38),
        (radius, 0.72),
        (radius, 1.6),
        (radius - 0.06, 1.76),
        (radius - 0.16, 1.9),
        (radius - 0.06, 2.04),
        (radius, 2.22),
        (radius, 4),
        (radius - 0.06, 4.16),
        (radius - 0.16, 4.3),
        (radius - 0.06, 4.44),
        (radius, 4.61),
        (radius, height - 5.4),
        (radius - 0.07, height - 4.9),
        (radius - 0.34, height - 4.4),
        (radius - 0.9, height - 3.78),
        (radius - 1.68, height - 3.1),
        (neck / 2 + wall + 0.22, height - 2.25),
        (neck / 2 + wall + 0.04, height - 1.85),
        (neck / 2 + wall, height - 1.5),
    ]
    plastic = material("Pale blue clear PET", (0.53, 0.82, 0.94), (2, 2, 2), 0.001, 0.18)
    clear_wall(plastic)
    water = material("Water in bottle", (0.18, 0.59, 0.68), (1, 1, 1), 0, 0.24)
    liquid(water, (0.58, 0.87, 0.97))
    opaque = material("Orange screw cap", (0.92, 0.28, 0.045), (10, 10, 0.5), 0.008, 0.27)
    teal = material("Teal plastic prep cup", (0.018, 0.28, 0.30), (5, 5, 5), 0, 0.28)
    silver = material("Steel ballast", (0.29, 0.34, 0.38), (5, 5, 5), 0.006, 0.25)
    silver.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.7
    # A milky bulb stays visible through the bottle and the water.
    pipette = material("Yellow milky plastic pipette", (0.98, 0.66, 0.12), (8, 8, 8), 0, 0.2)
    inner = [(r - wall, max(wall, z)) for r, z in body_profile]

    bottle = _surface(
        "PET bottle",
        [*body_profile, (neck / 2 + wall, height), (neck / 2, height), *reversed(inner)],
        plastic,
        (x, 0),
    )
    fill_radius = neck / 2 - 0.015
    _surface(
        "Filled body",
        [
            *((r - 0.015, z + 0.005) for r, z in inner),
            (fill_radius, height - 0.95),
            (fill_radius - 0.04, height - 0.99),
            (fill_radius - 0.12, height - 1.00),
        ],
        water,
        (x, 0),
    )
    _surface("Cap", [(1.31, height - 0.87), (1.31, height + 0.21), (1.23, height + 0.29)], opaque, (x, 0))
    stem, bulb = d["stem_length"], d["bulb_height"]
    bulb_r, stem_r = d["bulb_diameter"] / 2, d["stem_diameter"] / 2
    tip = d["diver_tips"][0]
    diver = _surface(
        "Pipette with open stem",
        [
            (stem_r, tip),
            (stem_r, tip + stem),
            (bulb_r - 0.12, tip + stem + 0.30),
            (bulb_r, tip + stem + 0.63),
            (bulb_r, tip + stem + bulb - 0.48),
            (bulb_r - 0.22, tip + stem + bulb - 0.12),
            (0.17, tip + stem + bulb),
            (0.13, tip + stem + bulb - 0.06),
            (bulb_r - 0.27, tip + stem + bulb - 0.17),
            (bulb_r - 0.06, tip + stem + bulb - 0.49),
            (bulb_r - 0.06, tip + stem + 0.65),
            (bulb_r - 0.18, tip + stem + 0.34),
            (0.18, tip + stem),
            (0.18, tip),
            (stem_r, tip),
        ],
        pipette,
        (x, 0),
        open_ends=True,
    )
    # Leave an air pocket above the waterline in the bulb.
    _surface(
        "Water drawn into pipette",
        [
            (0.17, tip + 0.03),
            (0.17, tip + stem),
            (bulb_r - 0.19, tip + stem + 0.35),
            (bulb_r - 0.07, tip + stem + 0.66),
            (bulb_r - 0.07, tip + stem + 1.40),
            (bulb_r - 0.12, tip + stem + 1.38),
        ],
        water,
        (x, 0),
    )
    nut_r = d["nut_width"] / 2
    nut_bottom = tip + stem - d["nut_height"] - 0.11
    nut_top = nut_bottom + d["nut_height"]
    nut = _surface(
        "Hex nut",
        [(stem_r, nut_top), (nut_r, nut_top), (nut_r, nut_bottom), (stem_r, nut_bottom), (stem_r, nut_top)],
        silver,
        (x, 0),
        segments=6,
        open_ends=True,
    )
    # Measure cross sections of the actual meshes before checking the translated trial poses.
    throat = min(((v.co.x - x) ** 2 + v.co.y**2) ** 0.5 for v in bottle.data.vertices if v.co.z > height - 0.2)
    diver_radius = max(((v.co.x - x) ** 2 + v.co.y**2) ** 0.5 for obj in (diver, nut) for v in obj.data.vertices)
    diver_height = max(v.co.z for v in diver.data.vertices) - min(v.co.z for v in diver.data.vertices)
    if throat - diver_radius < 0.12 or nut_bottom <= tip or nut_top >= tip + stem:
        raise ValueError("Check that the stem opening clears the nut and the bulb clears the bottle neck")
    if min(d["diver_tips"]) <= wall or max(d["diver_tips"]) + diver_height >= height:
        raise ValueError("At every height the whole diver must fit between the base and cap")
    print(f"Diver {2 * diver_radius:.2f} cm across × {diver_height:.2f} cm, opening {2 * throat:.2f} cm across.")
    print(f"Radial clearance {throat - diver_radius:.2f} cm; diver tips {d['diver_tips']} cm above tray.")

    tray_x, tray_y = d["tray"]
    cup_radius, cup_height = d["cup"]
    cup_x = 6.5
    if max(abs(x) + radius, cup_x + cup_radius) >= tray_x / 2 or max(radius, cup_radius) >= tray_y / 2:
        raise ValueError("Keep the bottle and prep cup completely on the tray")
    _surface(
        "Prep cup",
        [
            (cup_radius - 0.65, 0),
            (cup_radius - 0.57, 0.10),
            (cup_radius - 0.09, cup_height - 0.32),
            (cup_radius, cup_height - 0.18),
            (cup_radius, cup_height - 0.06),
            (cup_radius - 0.08, cup_height),
            (cup_radius - 0.18, cup_height),
            (cup_radius - 0.22, cup_height - 0.10),
            (cup_radius - 0.8, 0.2),
            (0.01, 0.2),
        ],
        teal,
        (cup_x, 0.8),
    )
    cup_fill = cup_height * 0.65
    cup_fill_r = cup_radius - 0.44
    _surface(
        "Cup water",
        [(cup_radius - 0.81, 0.25), (cup_fill_r, cup_fill), (cup_fill_r - 0.08, cup_fill - 0.045)],
        water,
        (cup_x, 0.8),
    )
    tray = material("Lilac molded plastic tray", (0.34, 0.27, 0.58), (4, 4, 4), 0, 0.26)
    molded_basin(tray_x - 1.2, tray_y - 1.2, 0.48, 0.30, 0.58, 2.4, tray).location.z = -0.48
    table = material("Blue-gray tabletop", (0.22, 0.32, 0.38), (4, 4, 4), 0.003)
    box("Table", (0, 0, -1), (250, 250, 1), table, 0)
    light((-20, -23, 35), (0, 0, 9), 9500, 25)
    light((25, 16, 29), (0, 0, 9), 8200, 20)
