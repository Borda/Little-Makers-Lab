"""Build the draining sieve and the small paper sheet for the illustrated opening.

Purpose: Let a reader recognise the mesh, its supporting bowl, the dry cloth and the intended dimensions of a mini
    sheet. The model checks physical clearance around the same footprint for all three amounts of pulp.
Scope: Read centimetres from the local geometry input. The scene shows one sheet on the cloth and one representative
    wet patch on the mesh. It does not model the drainage rate, cohesion or final thickness of any trial.
Usage: Run make model handmade-paper for geometry or make render handmade-paper for the opening illustrations.
Outputs: Add the bowl and sieve with their contact surfaces, the sample sheets, cloth, tray and lighting to the studio.
Failure: Raise an error if the sieve misses the bowl lip, a sheet spans past the working mesh or the cloth misses the tray.
Used by: The local Blender workflow for the handmade-paper lab.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _lathe(
    name: str,
    x: float,
    profile: list[tuple[float, float]],
    surface: bpy.types.Material,
    *,
    closed: bool = False,
) -> bpy.types.Object:
    """Rotate a bowl or ring section around its centre and close its ends where needed."""
    sides = 96
    angles = [2 * pi * index / sides for index in range(sides)]
    vertices = [(x + radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces: list[tuple[int, ...]] = []
    for row in range(len(profile) if closed else len(profile) - 1):
        next_row = (row + 1) % len(profile)
        for index in range(sides):
            following = (index + 1) % sides
            faces.append(
                (row * sides + index, row * sides + following, next_row * sides + following, next_row * sides + index)
            )
    if not closed:
        faces.extend((tuple(reversed(range(sides))), tuple(range(len(vertices) - sides, len(vertices)))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(surface)
    for polygon in mesh.polygons:
        polygon.use_smooth = polygon.loop_total == 4
    return obj


def _screen(x: float, z: float, radius: float, pitch: float, wire_radius: float, surface: bpy.types.Material) -> None:
    """Stretch wires in both directions across a round opening."""
    curve = bpy.data.curves.new("Fine sieve wires", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire_radius
    curve.bevel_resolution = 2
    curve.materials.append(surface)
    for index in range(-int(radius / pitch), int(radius / pitch) + 1):
        offset = index * pitch
        extent = sqrt(radius**2 - offset**2)
        for a, b in (
            ((x - extent, offset, z, 1), (x + extent, offset, z, 1)),
            ((x + offset, -extent, z + wire_radius, 1), (x + offset, extent, z + wire_radius, 1)),
        ):
            spline = curve.splines.new("POLY")
            spline.points.add(1)
            spline.points[0].co, spline.points[1].co = a, b
    bpy.context.collection.objects.link(bpy.data.objects.new("Crossed wires", curve))


def _paper(name: str, x: float, z: float, radius: float, surface: bpy.types.Material) -> float:
    """Model the sheet's deckled edge and measure its projected diameter."""
    count = 84
    outline = []
    for index in range(count):
        angle = 2 * pi * index / count
        form = 1 - 0.035 * abs(sin(9 * angle)) * abs(sin(2 * angle))
        outline.append((x + radius * form * cos(angle), radius * form * sin(angle), z))
    relief = [(a, b, c + 0.048 + 0.013 * sin(i)) for i, (a, b, c) in enumerate(outline)]
    mesh = bpy.data.meshes.new(name)
    # The children compare cohesion; this texture merely makes the paper edge visible.
    faces: list[tuple[int, ...]] = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    faces.extend((tuple(reversed(range(count))), tuple(range(count, 2 * count))))
    mesh.from_pydata(outline + relief, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(surface)
    return max(vertex.co.x for vertex in mesh.vertices) - min(vertex.co.x for vertex in mesh.vertices)


def assemble() -> None:
    """Check sieve support, mesh area and the common finished sheet footprint."""
    d = dimensions()
    tray_width, tray_depth, tray_top = d["tray"]
    cloth_width, cloth_depth, cloth_height = d["cloth"]
    bowl_x, cloth_x = -5.3, 7.8
    rim, mesh, inside, outside = (
        d[k] for k in ("sieve_rim_radius", "sieve_mesh_radius", "bowl_inside_lip", "bowl_outside_lip")
    )
    bowl_top = tray_top + d["bowl_height"]
    radius, wire = d["sheet_diameter"] / 2, d["wire_radius"]

    if not 0 < radius < mesh < inside < outside < rim or d["mesh_pitch"] <= 2 * wire:
        raise ValueError("Insufficient sieve mesh, drain area or seating on the bowl")
    if (
        bowl_x - outside <= -tray_width / 2
        or cloth_x + cloth_width / 2 >= tray_width / 2
        or cloth_depth >= tray_depth
        or abs(bowl_x - cloth_x) <= outside + cloth_width / 2
        or cloth_width <= 4.2 * radius
        or cloth_depth <= 4 * radius
    ):
        raise ValueError("Bowl or cloth misses its base or lacks room for the sheet")

    tray = material("Dark teal tray", (0.068, 0.23, 0.26), (12, 14, 14), 0.011)
    clay = material("Cream glazed bowl", (0.72, 0.50, 0.29), (16, 16, 17), 0.007, 0.39)
    steel = material("Brushed steel", (0.40, 0.49, 0.53), (23, 4, 25), 0.007, 0.35)
    metal_node = steel.node_tree.nodes.get("Principled BSDF")
    metal_node.inputs["Metallic"].default_value = 0.61
    linen = material("Blue cotton tea towel", (0.12, 0.38, 0.58), (60, 75, 12), 0.021)
    wet = material("Wet pulp", (0.63, 0.66, 0.59), (80, 83, 87), 0.039, 0.62)
    dry = material("Handmade paper", (0.91, 0.86, 0.70), (96, 93, 88), 0.036)
    box("Tray", (0, 0, tray_top / 2), d["tray"], tray, 0.25)
    box("Tea towel", (cloth_x, 0, tray_top + cloth_height / 2), d["cloth"], linen, 0.05)
    _lathe(
        "Drain bowl",
        bowl_x,
        [
            (3.4, tray_top),
            (4.4, tray_top + 0.4),
            (5.9, bowl_top - 0.8),
            (outside, bowl_top),
            (inside, bowl_top),
            (5.35, bowl_top - 1.12),
            (3.8, tray_top + 0.39),
        ],
        clay,
    )
    _lathe(
        "Flat sieve rim",
        bowl_x,
        [(mesh, bowl_top), (rim, bowl_top), (rim, bowl_top + 0.28), (mesh, bowl_top + 0.22)],
        steel,
        closed=True,
    )
    box("Sieve handle", (bowl_x - rim - 0.92, 0, bowl_top + 0.13), (2.1, 1.38, 0.27), steel, 0.12)
    _screen(bowl_x, bowl_top + wire, mesh, d["mesh_pitch"], wire, steel)
    wet_diameter = _paper("Pulp on sieve", bowl_x, bowl_top + 3 * wire, radius, wet)
    dry_diameter = _paper("Sheet on tea towel", cloth_x, tray_top + cloth_height, radius, dry)
    if any(not isclose(size, d["sheet_diameter"], abs_tol=0.01) for size in (wet_diameter, dry_diameter)):
        raise ValueError("The wet or dry illustration misses the common comparison footprint")
    for spoons in d["spoon_counts"]:
        print(
            f"{spoons} spoonful(s): {wet_diameter:.2f} cm target diameter; {mesh - radius:.2f} cm radial drain clearance"
        )
    print(f"Sieve supported by {outside - inside:.2f} cm of bowl lip")
    table = material("Warm kitchen countertop", (0.47, 0.33, 0.22), (12, 13, 14), 0.008)
    box("Table", (0, 0, -0.5), (72, 54, 1), table, 0.13)
    light((-12, -9, 20), (0, 0, 0), 5700, 14)
    light((10, 5, 16), (0, 0, 0), 2600, 12)
