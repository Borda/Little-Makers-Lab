"""Assemble the folded wedge beneath the edge of a pocket book.

Purpose: Check the two inner ribs, the contact and the lift at the three marked insertion distances and at the optional
    intermediate distance.
Scope: Read centimetres from the isolated lab's out/geometry.json and model the tabletop assembly. The outer card surfaces
    are ideal folds, and the static poses do not predict friction, buckling, or compression under the book.
Usage: Run make model cardboard-wedge or make render cardboard-wedge from the repository root.
Outputs: Leave the middle marked pose in the Blender scene for the opening illustration and print the measured gaps.
Failure: Raise an error before publishing the scene when the folds or mating surfaces disagree with the listed dimensions.
Used by: The shared Blender studio through the model selected in the lab metadata.
"""

from math import asin, isclose, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _panel_mesh(name, vertices, faces, finish):
    """Link the specified paper or ink surface to the studio scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _wedge(d, run, height):
    """Fold the two equal panels and end wall, leaving the sides open."""
    width = d["width"]
    profile = [(0, 0), (-d["panel_length"], 0), (-run, height)]
    card = material("Uncoated cereal carton", (0.53, 0.29, 0.10), (8, 8, 8), 0.013)
    wedge = _panel_mesh(
        "Folded wedge shell",
        [(x, y, z) for x, z in profile for y in (-width / 2, width / 2)],
        [(0, 2, 3, 1), (2, 4, 5, 3), (4, 0, 1, 5)],
        card,
    )
    wall = wedge.modifiers.new("Card thickness towards the fold interior", "SOLIDIFY")
    wall.thickness = d["card_thickness"]
    wall.offset = -1
    wall.use_even_offset = True

    m = height / run
    golden = material("Buff paper tape", (0.86, 0.60, 0.27), (11, 11, 11), 0.004)
    ink = material("Pencil marks", (0.09, 0.055, 0.035), (8, 8, 8), 0.002)
    for distance, half_line, finish, name in [(0.23, 0.22, golden, "Tape at tip")] + [
        (depth, 0.035, ink, f"{depth:g} cm pencil mark") for depth in d["insertions"]
    ]:
        start, end = [-(distance + side * half_line) * run / d["panel_length"] for side in (-1, 1)]
        mark = _panel_mesh(
            name,
            [(x, y, -m * x + 0.005) for x in (start, end) for y in (-width / 2, width / 2)],
            [(0, 1, 3, 2)],
            finish,
        )
        mark.parent = wedge
    return wedge


def _ribs(d, wedge, run, height):
    """Stand two folded card ribs on the lower panel and check that they hold up the slope."""
    panel, sheet, side = d["panel_length"], d["card_thickness"], d["rib_side"]
    back = -(panel - d["rib_setback"])
    front = back + side
    tall, low = d["rib_tall"], d["rib_low"]
    slope = height / run
    for name, x, rib in (("tall", back, tall), ("low", front, low)):
        # The slope card hangs below its outer face and the rib stands on the lower card.
        room = -x * slope - sheet * sqrt(1 + slope**2) - sheet
        if not 0 <= room - rib <= 0.06:
            raise ValueError(f"The {name} rib end leaves {room - rib:.3f} cm below the slope")
        print(f"Rib fit verified: {name} end {rib * 10:g} mm high, {(room - rib) * 10:.2f} mm below the slope")
    # The heel leans towards the tip, so compare it at the top of the rib.
    if front >= 0 or back <= -panel + tall * (panel - run) / height:
        raise ValueError("The ribs must stay clear of the taped tip and the heel")
    wide_low, wide_tall = side / 2 - low, side / 2 - tall
    places = [side_of * (d["width"] / 2 - d["rib_edge"]) for side_of in (-1, 1)]
    if max(places) + wide_low >= d["width"] / 2 or 2 * max(places) <= 2 * wide_low:
        raise ValueError("The glued feet must lie on the card without overlapping")
    if max(places) >= d["book_width"] / 2:
        raise ValueError("Both ribs must stand under the book")
    card = material("Pale rib carton", (0.80, 0.70, 0.52), (8, 8, 8), 0.013)
    for y in places:
        corners = [(back, y, sheet), (front, y, sheet), (front, y, sheet + low), (back, y, sheet + tall)]
        ends = ((back, wide_tall), (front, wide_low))
        feet = [(x, y + turn * wide, 2 * sheet) for turn in (-1, 1) for x, wide in ends]
        rib = _panel_mesh("Folded rib", corners + feet, [(0, 1, 2, 3), (0, 1, 5, 4), (0, 1, 7, 6)], card)
        fold = rib.modifiers.new("Two card layers", "SOLIDIFY")
        fold.thickness = 2 * sheet
        fold.offset = 0
        rib.parent = wedge


def _book(d):
    """Build a lightweight paperback around its far lower edge, the tabletop pivot."""
    length, width, thickness = d["book_length"], d["book_width"], d["book_thickness"]
    wrapper = material("Jade paperback cover", (0.012, 0.24, 0.18), (23, 23, 23), 0.008)
    paper = material("Paper edges", (0.81, 0.73, 0.58), (0.2, 0.2, 32), 0.016)
    lower = box("Bottom cover", (-length / 2, 0, 0.04), (length, width, 0.08), wrapper, 0)
    for name, centre, size, finish, bevel in [
        ("Top cover", (-length / 2, 0, thickness - 0.04), (length, width, 0.08), wrapper, 0.025),
        (
            "Paper block",
            (-length / 2, 0.04, thickness / 2),
            (length - 0.26, width - 0.32, thickness - 0.16),
            paper,
            0.035,
        ),
        ("Paperback spine", (-length / 2, width / 2 - 0.10, thickness / 2), (length, 0.2, thickness), wrapper, 0.04),
    ]:
        part = box(name, centre, size, finish, bevel)
        part.parent = lower
        part.matrix_parent_inverse = Matrix.Translation(Vector(lower.location)).inverted()
    return lower


def _measure(label, actual, expected):
    """Reject visible assembly errors above Blender's float precision."""
    if not isclose(actual, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {actual:.5f} cm, expected {expected:.5f} cm")


def _trials(d, wedge, lower, run, height):
    """Place the book on the wedge at each mark and measure the actual mesh contacts."""
    panel, length = d["panel_length"], d["book_length"]
    first, middle, deepest = d["insertions"]
    if not 0 < first < middle < deepest < panel or not d["book_width"] < d["width"]:
        raise ValueError("The marks must fit on the slope and remain visible beside the book")
    # The unmodified outer faces define contact; solidify adds thickness inward.
    profile = [wedge.data.vertices[index].co for index in (0, 2, 4)]
    tip, base, heel = profile
    _measure("Base panel", (tip - base).length, panel)
    _measure("Sloping panel", (tip - heel).length, panel)
    _measure("End panel", (heel - base).length, d["heel_length"])
    _measure("Table contact of wedge", min(point.z for point in profile), 0)

    local_lower = [vertex.co.copy() for vertex in lower.data.vertices if vertex.co.z < 0]
    for depth in (first, deepest, 5, middle):
        desired_gap = depth * height / panel
        tilt = Matrix.Rotation(asin(desired_gap / length), 4, "Y")
        pivot = Matrix.Translation(Vector((length / 2, 0, 0)))
        centre = Matrix.Translation(Vector((-length / 2, 0, 0.04)))
        lower.matrix_world = pivot @ tilt @ centre
        corners = sorted((lower.matrix_world @ corner for corner in local_lower), key=lambda point: point.x)
        near, far = corners[0], corners[-1]
        wedge.location.x = near.x + depth * run / panel
        actual_tip = wedge.location + tip
        actual_heel = wedge.location + heel
        fraction = (actual_tip.x - near.x) / (actual_tip.x - actual_heel.x)
        if not 0 < fraction < 1 or actual_tip.x >= far.x:
            raise ValueError("The near edge must meet the slope while the far edge stays beyond the tip")
        _measure("Insertion distance", fraction * (actual_tip - actual_heel).length, depth)
        _measure("Near edge touches ramp", near.z, fraction * actual_heel.z)
        _measure("Far edge touches tabletop", far.z, 0)
        _measure("Vertical gap", near.z, desired_gap)
        print(f"Wedge fit verified: {depth:g} cm along ramp, {near.z * 10:.2f} mm vertical gap, far edge on table")


def _ruler(d, edge):
    """Place the zero end on the table next to the lifted edge."""
    metal = material("Rose ruler", (0.78, 0.31, 0.26), (3, 3, 3), 0.003)
    ink = material("Dark ruler ticks", (0.07, 0.03, 0.02), (12, 12, 12), 0.001)
    x, y = edge - 0.32, -d["width"] / 2 - 0.36
    length = d["ruler_length"]
    box("Upright ruler", (x, y, length / 2), (1.35, 0.12, length), metal, 0.045)
    for i in range(1, round(length * 10)):
        width = 0.53 if i % 10 == 0 else 0.29 if i % 5 == 0 else 0.15
        box("Ruler tick", (x + 0.6 - width / 2, y - 0.064, i / 10), (width, 0.009, 0.018), ink, 0)


def assemble() -> None:
    """Build the moving wedge and load, then add studio lights around the checked pose."""
    d = dimensions()
    panel, end = d["panel_length"], d["heel_length"]
    # An 8–2–8 cm triangle leans slightly at the heel when its base sits flat.
    run = panel - end**2 / (2 * panel)
    height = sqrt(panel**2 - run**2)
    wedge = _wedge(d, run, height)
    _ribs(d, wedge, run, height)
    lower = _book(d)
    _trials(d, wedge, lower, run, height)
    _ruler(d, wedge.location.x - d["insertions"][1] * run / panel)
    table = material("Pale blue worktop", (0.49, 0.64, 0.72), (8, 8, 8), 0.006)
    box("Table", (0, 0, -1), (140, 120, 2), table, 0.15)
    target = Vector((0, 0, 1))
    light((-24, -18, 30), target, 12500, 25)
    light((25, 16, 23), target, 6000, 27)
    # Reach into the open side so that the ribs show.
    light((-10, -34, 5), Vector((-9, -4, 1)), 1500, 10)
