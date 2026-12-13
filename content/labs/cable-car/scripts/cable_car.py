"""Build the hanging paper cabin and check the same run at three slopes.

Purpose: Let a reader match a hollow straw, taped card and marked string to the side view.
Scope: Dimensions in centimetres come from out/geometry.json. The straight string represents
    the line between two adult grips. The model tests fit and table clearance only. It does
    not simulate friction, hand motion, string sag or the speed of the cabin.
Usage: Run make model cable-car or make render cable-car from the repository root.
Outputs: Add the middle run, table and lighting to the shared studio scene.
Failure: Raise ValueError for invalid dimensions or an assembly that cannot clear the table.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from math import asin, cos, hypot, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _straw(d):
    """Make an open-ended tube with separate inner and outer walls along the string."""
    half = d["straw_length"] / 2
    inner, outer = d["straw_bore"] / 2, d["straw_diameter"] / 2
    if not 0 < d["string_diameter"] / 2 < inner < outer:
        raise ValueError("The string needs room inside the straw and a positive wall thickness")
    profile = [(-half, inner), (-half, outer), (half, outer), (half, inner)]
    vertices = []
    faces = []
    for i in range(64):
        angle = tau * i / 64
        for j, (x, radius) in enumerate(profile):
            vertices.append((x, radius * sin(angle), radius * cos(angle)))
            a, b = 4 * i + j, 4 * i + (j + 1) % 4
            faces.append((a, b, (b + 4) % 256, (a + 4) % 256))
    mesh = bpy.data.meshes.new("Open straw")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    straw = bpy.data.objects.new("Straw", mesh)
    bpy.context.collection.objects.link(straw)
    straw.data.materials.append(material("Teal straw", (0.008, 0.39, 0.39), (10, 10, 10), 0.004))
    # The straw hangs on the top of the string, leaving room below it.
    straw.location.z = d["string_diameter"] / 2 - inner
    return straw


def _cabin(d, straw, tape):
    """Attach the paper behind the straw and draw a row of windows on its front."""
    width, height, thickness = d["paper_width"], d["paper_height"], d["paper_thickness"]
    radius = d["straw_diameter"] / 2
    paper = material("Vermilion paper", (0.98, 0.085, 0.018), (21, 21, 21), 0.009)
    ink = material("Indigo pencil", (0.018, 0.045, 0.12), (13, 13, 13), 0.007)
    sky = material("Blue pencil", (0.21, 0.65, 0.93), (9, 9, 9), 0.01)
    cream = material("Cream pencil", (0.97, 0.89, 0.63), (11, 11, 11), 0.01)
    card = box("Cabin", (0, radius + thickness / 2, -height / 2), (width, thickness, height), paper, 0)
    card.parent = straw
    for x in (-width * 0.3, 0, width * 0.3):
        for name, y, side, color in [("Frame", -0.02, 1.94, ink), ("Pane", -0.04, 1.66, sky)]:
            pane = box(name, (x, y, 0.46), (side, 0.02, side), color, 0.008)
            pane.parent = card
        glint = box("Reflection", (x - 0.28, -0.06, 0.69), (0.14, 0.02, 1.03), cream, 0)
        glint.parent = card
        glint.rotation_euler.y = 0.74
    stripe = box("Stripe", (0, -0.02, -1.12), (width, 0.02, 0.31), cream, 0)
    stripe.parent = card
    # Fold two strips over the roof and down both faces of the paper.
    wrap = radius + 0.006
    for x in (-width * 0.34, width * 0.34):
        profile = (
            [(radius, -0.85)]
            + [(-wrap * cos(tau * i / 64), wrap * sin(tau * i / 64)) for i in range(-7, 33)]
            + [(radius + thickness, -0.85)]
        )
        mesh = bpy.data.meshes.new("Tape")
        mesh.from_pydata(
            [(x + dx, y, h) for y, h in profile for dx in (-0.55, 0.55)],
            [],
            [(i, i + 1, i + 3, i + 2) for i in range(0, 2 * len(profile) - 2, 2)],
        )
        mesh.update()
        strip = bpy.data.objects.new("Tape over straw", mesh)
        bpy.context.collection.objects.link(strip)
        strip.data.materials.append(tape)
        strip.parent = straw
    return card


def _check_fit(d, line, markers, cord, straw, card):
    """Measure the tube, the contact at both grip marks and the lowest card corner."""
    span = d["string_length"] - 2 * d["grip"]
    low, middle, high = d["starts"]
    if not d["finish"] < low < middle < high < d["finish"] + span:
        raise ValueError("Each start must be higher than the finish and reachable on the same line")
    if not 0 < d["paper_width"] == d["straw_length"] < span:
        raise ValueError("The paper must match the straw and fit between the hands")
    bpy.context.view_layer.update()
    string_radius = max(v.co.x for v in cord.data.vertices)
    bore = min(hypot(v.co.y, v.co.z) for v in straw.data.vertices)
    gap = 2 * (bore - string_radius)
    if gap <= 0 or not isclose(straw.location.z + bore, string_radius, abs_tol=1e-5):
        raise ValueError("The string must touch the top of the bore without binding")
    if not isclose(card.location.y - card.dimensions.y / 2, straw.dimensions.y / 2, abs_tol=1e-5):
        raise ValueError("The paper must touch the back of the straw")

    for start in (low, high, middle):
        line.location.z = (start + d["finish"]) / 2
        line.rotation_euler.y = asin((start - d["finish"]) / span)
        # With straight translation, every corner is lowest at the finish.
        for side, marker, height in zip((-1, 1), markers, (start, d["finish"]), strict=True):
            straw.location.x = side * (span - d["straw_length"]) / 2
            bpy.context.view_layer.update()
            grip = marker.matrix_world @ Vector((-side * marker.dimensions.x / 2, 0, -marker.location.z))
            end = straw.matrix_world @ Vector((side * max(v.co.x for v in straw.data.vertices), 0, -straw.location.z))
            if (end - grip).length > 1e-4 or not isclose(grip.z, height, abs_tol=1e-4):
                raise ValueError("The end of the sleeve must reach the station at its specified height")
        clearance = min((card.matrix_world @ v.co).z for v in card.data.vertices)
        if clearance <= 0:
            raise ValueError("The cabin touches the table")
        print(
            f"Start {start} cm: travel {2 * straw.location.x:g} cm, bore gap {gap:.2f} cm, table gap {clearance:.2f} cm"
        )
    straw.location.x = 0


def assemble() -> None:
    """Keep the middle slope on display after checking both ends of each run."""
    d = dimensions()
    line = bpy.data.objects.new("Stations", None)
    bpy.context.collection.objects.link(line)
    braid = material("Braided cord", (0.046, 0.025, 0.015), (20, 20, 11), 0.024)
    tape = material("Gold tape", (1, 0.6, 0.016), (20, 20, 20), 0.004, 0.31)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=d["string_diameter"] / 2, depth=d["string_length"])
    cord = bpy.context.object
    cord.name = "Cord"
    cord.rotation_euler.y = tau / 4
    cord.data.materials.append(braid)
    cord.parent = line
    markers = []
    for side in (-1, 1):
        x = side * (d["string_length"] / 2 - d["grip"] + 0.8)
        marker = box("Grip flag", (x, 0, -0.88), (1.6, 0.24, 2), tape, 0.02)
        marker.parent = line
        markers.append(marker)
    straw = _straw(d)
    straw.parent = line
    card = _cabin(d, straw, tape)
    _check_fit(d, line, markers, cord, straw, card)
    table = material("Cool slate", (0.31, 0.5, 0.62), (9, 9, 9), 0.015)
    box("Table", (0, 0, -1), (250, 400, 2), table, 0)
    light((-18, -22, 38), (0, 0, 11), 13000, 20)
    light((20, 6, 28), (0, 0, 11), 7500, 16)
