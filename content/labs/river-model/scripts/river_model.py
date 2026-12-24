"""Build the sand river and measure its channel and collecting basin.

Purpose: Check the family can fit a winding channel and three pours in the tray.
Scope: Use the centimetre dimensions and water volume prepared by the studio. The meshes
    describe the starting banks, a furrow behind each bank, a strip of water in the channel and a shallow pool.
    All pours use the same slope. No sediment transport, absorption or flow is simulated.
Usage: Run make model river-model or make render river-model from the repository root.
Outputs: Populate the Blender scene and print channel measurements and basin levels.
Failure: Raise ValueError if the channel breaches the slope, runs uphill or lacks space
    for the stated water supply downstream.
Used by: tools/studio.py for the local model, preview and illustrated lab opening.
"""

from math import isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _river(d):
    """Sweep a trapezoidal groove through the slope, keeping its end open above the basin."""
    start, edge = -d["tray_length"] / 2, d["tray_width"] / 2
    radius, depth = d["channel_width"] / 2, d["channel_depth"]
    sand = []
    water = []
    # Each cross section runs from the front of the tray to the back. The two
    # lower corners of the channel lie halfway between its centre and its lips.
    for i in range(97):
        fraction = i / 96
        x = start + fraction * d["slope_length"]
        y = d["bend_offset"] * sin(tau * fraction)
        z = d["high_end"] + (d["low_end"] - d["high_end"]) * fraction
        sand.extend(
            [
                (x, -edge, z),
                (x, y - radius, z),
                (x, y - radius / 2, z - depth),
                (x, y + radius / 2, z - depth),
                (x, y + radius, z),
                (x, edge, z),
                (x, edge, 0),
                (x, -edge, 0),
            ]
        )
        water.extend([(x, y + side * radius * 0.85, z - depth * 0.3) for side in (-1, 1)])

    mesh = bpy.data.meshes.new("Channel sections")
    # Close both ends and the underside so the outlet shows the exposed sand.
    faces = [tuple(range(8)), tuple(reversed(range(len(sand) - 8, len(sand))))]
    for i in range(0, len(sand) - 8, 8):
        for j in range(8):
            k = (j + 1) % 8
            faces.append((i + j, i + j + 8, i + k + 8, i + k))
    mesh.from_pydata(sand, [], faces)
    mesh.update()
    slope = bpy.data.objects.new("Sand slope", mesh)
    bpy.context.collection.objects.link(slope)
    slope.data.materials.append(material("Damp sand", (0.73, 0.42, 0.15), (16, 16, 16), 0.11, 0.94))

    # Show the water dropping into the collecting end without prescribing an erosion pattern.
    water.extend([(x + 0.45, side * radius, 0.2) for side in (-1, 1)])
    surface = bpy.data.meshes.new("Current")
    surface.from_pydata(water, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(water) - 2, 2)])
    surface.update()
    stream = bpy.data.objects.new("River", surface)
    bpy.context.collection.objects.link(stream)
    blue = material("Water", (0.015, 0.38, 0.66), (1.2, 2.8, 1), 0.08, 0.14)
    stream.data.materials.append(blue)
    dark = material("Furrow", (0.3, 0.14, 0.04), (16, 16, 16), 0.05, 0.96)
    for side in (-1, 1):
        _furrow(d, side).data.materials.append(dark)
    length = d["tray_length"] - d["slope_length"]
    box("Pool", (x + length / 2, 0, 0.1), (length, 2 * edge, 0.2), blue, 0.015)
    return slope


def _furrow(d, side):
    """Scratch a shallow line behind one bank at the first bend, following the bank."""
    start, crest = -d["tray_length"] / 2, d["slope_length"] / 4
    gap = d["channel_width"] / 2 + d["furrow_gap"]
    strip = []
    for i in range(13):
        run = crest + d["furrow_length"] * (i / 12 - 0.5)
        fraction = run / d["slope_length"]
        y = d["bend_offset"] * sin(tau * fraction) + side * gap
        z = d["high_end"] + (d["low_end"] - d["high_end"]) * fraction + 0.03
        strip.extend([(start + run, y + width, z) for width in (-0.1, 0.1)])
    mesh = bpy.data.meshes.new("Furrow")
    mesh.from_pydata(strip, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(strip) - 2, 2)])
    mesh.update()
    line = bpy.data.objects.new("Furrow", mesh)
    bpy.context.collection.objects.link(line)
    return line


def _check_fit(d, tray, rim, slope):
    """Measure each section and check the water level after each cumulative pour."""
    graph = bpy.context.evaluated_depsgraph_get()

    def points(obj):
        """Read the mesh in world coordinates after applying modifiers."""
        obj = obj.evaluated_get(graph)
        return [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]

    def check(label, actual, expected):
        """Allow for Blender coordinate precision in centimetres."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    xs, ys, zs = zip(*points(tray))
    floor = max(zs)
    top = min(max(p.z for p in points(wall)) for wall in rim)
    check("Tray length", max(xs) - min(xs), d["tray_length"])
    check("Tray width", max(ys) - min(ys), d["tray_width"])
    check("Rim height", top - floor, d["rim"])
    vertices = points(slope)
    check("Slope start", vertices[0].x, min(xs))
    check("Slope length", vertices[-1].x - min(xs), d["slope_length"])
    check("High bank", vertices[0].z - floor, d["high_end"])
    check("Low bank", vertices[-8].z - floor, d["low_end"])
    last_bed = top
    bends = []
    for i in range(0, len(vertices), 8):
        front, near, left, right, far, back, base, foot = vertices[i : i + 8]
        check("Front edge", front.y, min(ys))
        check("Back edge", back.y, max(ys))
        check("Tray contact", base.z, floor)
        check("Tray contact", foot.z, floor)
        check("Channel width", far.y - near.y, d["channel_width"])
        check("Channel depth", near.z - left.z, d["channel_depth"])
        check("Channel depth", far.z - right.z, d["channel_depth"])
        if not front.y < near.y < left.y < right.y < far.y < back.y:
            raise ValueError("Both banks must fit inside the tray")
        if not floor < left.z < near.z < top or left.z >= last_bed:
            raise ValueError("Keep the bed downhill, above the tray and below the rim")
        bends.append((near.y + far.y) / 2)
        last_bed = left.z
    check("First bend", max(bends), d["bend_offset"])
    check("Second bend", min(bends), -d["bend_offset"])
    if max(bends) + d["channel_width"] / 2 + d["furrow_gap"] >= max(ys):
        raise ValueError("The furrow behind the outer bank must fit inside the tray")
    area = (max(xs) - vertices[-1].x) * (max(ys) - min(ys))
    if area <= 0 or d["pour_ml"] <= 0:
        raise ValueError("Leave a collecting basin and supply water")
    for count in (1, 2, 3):
        level = count * d["pour_ml"] / area
        if floor + level >= last_bed:
            raise ValueError("Collected water could reach the channel outlet")
        print(f"Pour {count}: basin area {area:g} cm², depth {level:.3f} cm, outlet {last_bed - floor:g} cm")
    print(f"Channel: {far.y - near.y:g} cm wide, {near.z - left.z:g} cm deep, bends {max(bends):g}/{min(bends):g} cm")


def assemble() -> None:
    """Set a glazed tray on the table and check the river before lighting it."""
    d = dimensions()
    length, width, height = d["tray_length"], d["tray_width"], d["rim"]
    glaze = material("Teal glaze", (0.012, 0.13, 0.16), (4, 4, 4), 0.003, 0.23)
    tray = box("Tray floor", (0, 0, -0.15), (length, width, 0.3), glaze, 0)
    rim = []
    z = (height - 0.3) / 2
    for side in (-1, 1):
        x, y = side * (length / 2 + 0.2), side * (width / 2 + 0.2)
        rim.append(box("End", (x, 0, z), (0.4, width + 0.8, height + 0.3), glaze, 0.12))
        rim.append(box("Side", (0, y, z), (length, 0.4, height + 0.3), glaze, 0.12))
    slope = _river(d)
    _check_fit(d, tray, rim, slope)
    table = material("Pale maple", (0.74, 0.66, 0.54), (0.7, 12, 12), 0.008)
    box("Table", (0, 0, -1.3), (150, 150, 2), table, 0.2)
    light((-8, -20, 32), (0, 0, 2), 9800, 20)
    light((25, 18, 30), (0, 0, 2), 8000, 24)
