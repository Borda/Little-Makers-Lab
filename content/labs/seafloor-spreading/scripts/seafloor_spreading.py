"""Build the folded ridge and measure two matching paper strips at three pulls.

Purpose: Model how equal strips feed through a shared slit as their oldest bands move away from the ridge.
Scope: Read centimetres from out/geometry.json. Check the paper paths at the centre, beneath the card and along the
    slopes, using a constant-radius bend to represent the paper turning around the opening.
Usage: Run make model seafloor-spreading or make lab seafloor-spreading from the repository root.
Outputs: Add the ridge and middle pull to the shared studio and report the clearances and measured stripe positions.
Failure: Raise ValueError if either path crosses the opposite side, reaches past its card or intersects the table.
Used by: The shared Blender studio for dimension checks and the illustrated opening.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _wing(data: dict, side: int, slope: float, cardstock: bpy.types.Material) -> None:
    """Shape one planar half of the folded card with a rectangular cutout in its ridge edge."""
    length, half_width = data["card_length"] / 2, data["card_width"] / 2
    slot, notch = data["notch_width"] / 2, data["notch_depth"]
    boundary = [(0, -half_width), (length, -half_width), (length, half_width), (0, half_width)]
    boundary += [(0, slot), (notch, slot), (notch, -slot), (0, -slot)]
    vertices = [(side * s * cos(slope), y, data["rise"] - s * sin(slope)) for s, y in boundary]
    if side < 0:
        vertices.reverse()
    mesh = bpy.data.meshes.new("Notched folded card")
    mesh.from_pydata(vertices, [], [tuple(range(len(vertices)))])
    mesh.update()
    paper = bpy.data.objects.new("Ridge slope", mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(cardstock)
    solidify = paper.modifiers.new("Card thickness", "SOLIDIFY")
    solidify.thickness = data["card_thickness"]


def _ribbon(
    data: dict,
    side: int,
    slope: float,
    count: int,
    bands: list[bpy.types.Material],
) -> tuple[bpy.types.Object, float]:
    """Build a constant-width ribbon from its exposed tip through the slot to its tucked tail."""
    unit = data["band_length"]
    exposed = count * unit
    radius = data["bend_radius"]
    arc = pi * radius
    length = data["strip_length"]
    width = data["strip_width"]
    lip = data["notch_depth"]
    above = 0.024
    # Start with colour boundaries and add vertices where the face bends around the lip.
    stations = {0, unit, 2 * unit, 3 * unit, exposed, exposed + arc, length}
    stations.update(exposed + arc * step / 12 for step in range(1, 12))
    travel_distances = sorted(stations)
    vertices: list[tuple[float, float, float]] = []
    for travel in travel_distances:
        if travel <= exposed:
            along, normal = exposed - travel, above
        elif travel < exposed + arc:
            turn = (travel - exposed) / radius
            along, normal = -radius * sin(turn), above - radius + radius * cos(turn)
        else:
            along, normal = travel - exposed - arc, above - 2 * radius
        s = along + lip
        x = side * (s * cos(slope) + normal * sin(slope))
        z = data["rise"] - s * sin(slope) + normal * cos(slope)
        vertices.extend((x, y, z) for y in (-width / 2, width / 2))
    clearance = min(side * point[0] for point in vertices)
    if clearance <= 0 or min(point[2] for point in vertices) <= 0:
        raise ValueError(f"Ribbon collides at {count} bands: half-gap {clearance:g} cm")
    if exposed + lip >= data["card_length"] / 2 or length - exposed - arc + lip >= data["card_length"] / 2:
        raise ValueError("The ribbon exceeds the card footprint")

    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Numbered paper strip")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new("Paper strip", mesh)
    bpy.context.collection.objects.link(strip)
    for color in bands:
        mesh.materials.append(color)
    for index, face in enumerate(mesh.polygons):
        midpoint = (travel_distances[index] + travel_distances[index + 1]) / 2
        face.material_index = min(3, int(midpoint / unit))
    edge_index = 2 * travel_distances.index(unit)
    slot_index = 2 * travel_distances.index(exposed)
    distance = (mesh.vertices[edge_index].co - mesh.vertices[slot_index].co).length
    if not isclose(distance, exposed - unit, abs_tol=0.00001):
        raise ValueError(f"Visible stripe edge is displaced by {distance:g} cm")
    return strip, distance


def assemble() -> None:
    """Check clearance in all three trials and display the second pair of bands."""
    data = dimensions()
    slope = asin(2 * data["rise"] / data["card_length"])
    side_clearance = (data["notch_width"] - data["strip_width"]) / 2
    below = 2 * data["bend_radius"] - 0.024
    if side_clearance <= 0 or below <= data["card_thickness"]:
        raise ValueError("The slit must clear the full width and folded path of both strips")
    cardstock = material("Ocean blue cardstock", (0.055, 0.35, 0.54), (26, 26, 26), 0.016)
    surface = material("Warm marble desktop", (0.62, 0.55, 0.44), (6, 6, 6), 0.01)
    tape = material("Pale masking tape", (0.85, 0.74, 0.45), (24, 24, 24), 0.012)
    ink = material("Dark pencil", (0.035, 0.042, 0.06), (40, 40, 40), 0)
    colors = [(0.96, 0.60, 0.09), (0.89, 0.33, 0.22), (0.56, 0.34, 0.75), (0.89, 0.88, 0.76)]
    bands = [material(f"Paper band {index}", color, (30, 30, 30), 0.004) for index, color in enumerate(colors, 1)]
    box("Table", (0, 0, -1), (100, 100, 2), surface, 0)
    for side in (-1, 1):
        _wing(data, side, slope, cardstock)
        x = side * data["card_length"] / 2 * cos(slope)
        for y in (-7.6, 7.6):
            box("Tape at foot of card", (x, y, 0.028), (1.5, 2.25, 0.025), tape, 0.03)
        for count in data["band_counts"]:
            strip, distance = _ribbon(data, side, slope, count, bands)
            print(
                f"{count} band(s), side {side:+}: band 1 offset {distance:g} cm, slit side clearance {side_clearance:g} cm"
            )
            if count != 2:
                bpy.data.objects.remove(strip, do_unlink=True)
        for number in (1, 2):
            s = data["notch_depth"] + (2.5 - number) * data["band_length"]
            x = side * (s * cos(slope) + 0.034 * sin(slope))
            z = data["rise"] - s * sin(slope) + 0.034 * cos(slope)
            bpy.ops.object.text_add(location=(x, 0, z), rotation=(0, side * slope, 0))
            label = bpy.context.object
            label.name = f"Band {number} pencil mark"
            label.data.body = str(number)
            label.data.align_x = "CENTER"
            label.data.align_y = "CENTER"
            label.data.size = 0.75
            label.data.materials.append(ink)
    light((-20, -23, 35), (0, 0, 0), 14500, 25)
    light((25, 12, 27), (0, 0, 0), 5500, 22)
