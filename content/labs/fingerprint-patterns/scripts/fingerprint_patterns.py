"""Model a paper worksheet with three invented ridge shapes.

Purpose: Show the three invented ridge patterns and removable tracing paper on the table.
Scope: Read centimetres from out/geometry.json and place five synthetic ridges per sample.
    The line families are teaching shapes with no source in fingerprints from any person.
Usage: Run make model fingerprint-patterns or make render fingerprint-patterns from the repository root.
Outputs: Add the paper, invented ink curves, labels, tabletop and lighting to the shared studio scene.
Failure: Raise an error before publishing the model if the samples overlap or a curve extends outside its drawing area.
Used by: The Little Makers Lab Blender model and rendering workflow for the ridge pattern card.
"""

from math import cos, pi, sin

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Draw and check closed, crossing and returning paths on the same sheet."""
    d = dimensions()
    length, width, thickness = d["sheet"]
    sample_width, sample_height = d["sample"]
    spacing, count = d["spacing"], d["ridge_count"]
    if not sample_width < spacing < (length - sample_width) / 2 or sample_height >= width:
        raise ValueError("The three drawing areas must fit on the paper without overlapping")

    overlay_width, overlay_height, overlay_thickness = d["overlay"]
    if not sample_width < overlay_width < 2 * spacing - sample_width or not sample_height < overlay_height < width:
        raise ValueError("The tracing paper must cover one sample and leave its neighbour visible")

    paper = material("Cream drawing paper", (0.92, 0.85, 0.72), (16, 16, 18), 0.004)
    ink = material("Blue pencil", (0.015, 0.04, 0.084), (19, 19, 19), 0.002)
    table = material("Heather tabletop", (0.20, 0.13, 0.30), (0.7, 0.7, 4), 0.016)
    box("A4 landscape sheet", (0, 0, thickness / 2), (length, width, thickness), paper, 0.008)

    # Build three different routes from the same five concentric or parallel offsets.
    whorl = [
        [(radius * cos(2 * pi * step / 40), radius * 0.72 * sin(2 * pi * step / 40)) for step in range(40)]
        for radius in (0.54 * (index + 1) for index in range(count))
    ]
    arch = [
        [(x, 1.7 * cos(pi * x / 6.4) ** 2 + 0.44 * (index - 2) - 0.7) for x in (step * 0.16 for step in range(-20, 21))]
        for index in range(count)
    ]
    loop = [
        [(-3.2, -radius)]
        + [(0.5 + radius * cos(pi * step / 40), radius * sin(pi * step / 40)) for step in range(-20, 21)]
        + [(-3.2, radius)]
        for radius in (0.36 * (index + 1) for index in range(count))
    ]

    line_radius = 0.055
    for name, center, ridges in (("A", -spacing, whorl), ("B", 0.0, arch), ("C", spacing, loop)):
        curve = bpy.data.curves.new(f"Invented ridges {name}", "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = line_radius
        curve.bevel_resolution = 2
        curve.materials.append(ink)
        for ridge in ridges:
            if any(
                abs(x) + line_radius >= sample_width / 2 or abs(y) + line_radius >= sample_height / 2 for x, y in ridge
            ):
                raise ValueError(f"A ridge in sample {name} extends outside its drawing area")
            line = curve.splines.new("POLY")
            line.points.add(len(ridge) - 1)
            for point, (x, y) in zip(line.points, ridge, strict=True):
                point.co = (x, y, thickness, 1)
            line.use_cyclic_u = name == "A"
        obj = bpy.data.objects.new(f"Sample {name}", curve)
        bpy.context.collection.objects.link(obj)
        obj.location = (center, 0.9, 0)

        label = bpy.data.curves.new(f"Label {name}", "FONT")
        label.body = name
        label.size = 0.92
        label.align_x = "CENTER"
        label.materials.append(ink)
        letter = bpy.data.objects.new(f"Label {name}", label)
        bpy.context.collection.objects.link(letter)
        letter.location = (center, -3.4, thickness + 0.004)

    # The overlaid paper leaves the ridge beneath visible in the opening view.
    tracing_paper = material("Tracing paper", (0.9, 0.95, 1.0), (15, 15, 15), 0.002)
    tracing_paper.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.17
    box(
        "Removable tracing paper",
        (-spacing, 0.9, thickness + line_radius + overlay_thickness / 2 + 0.01),
        (overlay_width, overlay_height, overlay_thickness),
        tracing_paper,
        0,
    )
    print(
        f"Tracing paper: {overlay_width:g} × {overlay_height:g} cm over one {sample_width:g} × {sample_height:g} cm sample"
    )
    print(
        f"Ridge card verified: {length:g} × {width:g} cm paper, three {sample_width:g} × {sample_height:g} cm samples, "
        f"{spacing - sample_width:g} cm between adjacent areas and {count} paths in each"
    )
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-17, -15, 33), (0, 0, 0), 1800, 27)
    light((17, 7, 19), (0, 0, 0), 530, 18)
