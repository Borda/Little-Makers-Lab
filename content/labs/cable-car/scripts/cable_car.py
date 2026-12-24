"""Build the folded paper cabin and check the same run at three slopes.

Purpose: Let editors match the model to the paper net, roof attachment and tabletop test.
Scope: Dimensions in centimetres come from out/geometry.json. The line between the adult
    grips is straight. The model checks fit, symmetry and geometric clearance for the box
    and the quick flat cabin. It does not simulate friction, hand motion, sag or acceleration.
Usage: Run make model cable-car or make render cable-car from the repository root.
Outputs: Add the boxed cabin, middle run, table and lighting to the shared studio scene.
Failure: Raise ValueError if dimensions cannot reproduce the fits required by the instructions.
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
    """Fold six paper faces around the roof centreline and add the visible markings."""
    width, depth, height = (d[f"cabin_{side}"] for side in ("width", "depth", "height"))
    thickness = d["paper_thickness"]
    roof = -d["straw_diameter"] / 2
    middle = roof - height / 2
    paper = material("Terracotta pencil on paper", (0.90, 0.13, 0.065), (21, 21, 21), 0.009)
    white = material("White paper windows", (0.94, 0.94, 0.94), (11, 11, 11), 0.008)
    ink = material("Indigo pencil", (0.022, 0.036, 0.073), (13, 13, 13), 0.007)
    portrait_colours = [
        ((0.75, 0.42, 0.19), (0.08, 0.33, 0.22)),
        ((0.37, 0.17, 0.085), (0.24, 0.11, 0.44)),
        ((0.91, 0.61, 0.40), (0.08, 0.39, 0.56)),
    ]
    panel_specs = [
        ("Roof", (0, 0, roof - thickness / 2), (width, depth, thickness)),
        ("Floor", (0, 0, roof - height + thickness / 2), (width, depth, thickness)),
    ]
    for side in (-1, 1):
        panel_specs.extend(
            [
                ("Window wall", (0, side * (depth - thickness) / 2, middle), (width, thickness, height)),
                ("End wall", (side * (width - thickness) / 2, 0, middle), (thickness, depth, height)),
            ]
        )
    panels = []
    for name, centre, size in panel_specs:
        panel = box(name, centre, size, paper, 0)
        panel.parent = straw
        panels.append(panel)

    # Paper faces have the same areal density. Window portraits are pencil marks on those faces.
    moment = Vector((0, 0, 0))
    total_area = 0
    for _, centre, size in panel_specs:
        area = size[0] * size[1] * size[2] / thickness
        total_area += area
        moment += Vector(centre) * area
    centre = moment / total_area
    if abs(centre.x) > 1e-5 or abs(centre.y) > 1e-5 or centre.z >= roof:
        raise ValueError("The paper cabin must balance directly below the centred straw")

    zoom = width / 6
    for i, (skin, shirt) in enumerate(portrait_colours):
        colours = [
            material(f"Portrait {i} {name}", rgb, (12, 12, 12), 0.003)
            for name, rgb in (("face", skin), ("shirt", shirt))
        ]
        x = (i - 1) * width * 0.30
        for direction in (-1, 1):
            y = direction * depth / 2
            pane = box("White window", (x, y, middle + 0.25 * zoom), (1.42 * zoom, 0.02, 1.65 * zoom), white, 0.045)
            pane.parent = straw
            for name, dx, z, w, h, color in (
                ("Shoulders", 0, -0.12, 0.83, 0.43, colours[1]),
                ("Face", 0, 0.32, 0.55, 0.66, colours[0]),
                ("Hair", 0, 0.57, 0.56, 0.17, ink),
                ("Left eye", -0.11, 0.37, 0.06, 0.075, ink),
                ("Right eye", 0.11, 0.37, 0.06, 0.075, ink),
                ("Smile", 0, 0.20, 0.15, 0.05, ink),
            ):
                centre = (x + dx * zoom, y + direction * 0.018, middle + z * zoom)
                mark = box(name, centre, (w * zoom, 0.011, h * zoom), color, min(w, h) * 0.15)
                mark.parent = straw

    # Show each paper join as a narrow strip wrapped across both touching faces.
    seam_tape = material("Clear tape on paper", (0.95, 0.30, 0.135), (13, 13, 13), 0.005, 0.42)
    for x_sign in (-1, 1):
        for y_sign in (-1, 1):
            x_edge, y_edge = x_sign * width / 2, y_sign * depth / 2
            front = box(
                "Corner tape on window wall",
                (x_edge - x_sign * 0.10, y_edge, middle),
                (0.20, 0.012, height - 0.10),
                seam_tape,
                0,
            )
            end = box(
                "Corner tape on end wall",
                (x_edge, y_edge - y_sign * 0.10, middle),
                (0.012, 0.20, height - 0.10),
                seam_tape,
                0,
            )
            front.parent = end.parent = straw
        floor_side = box(
            "Floor tape on end", (x_sign * width / 2, 0, roof - height + 0.08), (0.012, depth, 0.16), seam_tape, 0
        )
        floor_side.parent = straw
    front_floor = box("Floor tape on front", (0, -depth / 2, roof - height + 0.08), (width, 0.012, 0.16), seam_tape, 0)
    front_floor.parent = straw

    # Two strips wrap the straw and bridge onto the roof on both sides.
    radius = -roof
    wrap = radius + 0.006
    for x in (-width * 0.30, width * 0.30):
        profile = (
            [(-depth * 0.35, roof + 0.006), (-wrap, roof + 0.006)]
            + [(wrap * sin(tau * i / 64), wrap * cos(tau * i / 64)) for i in range(-16, 17)]
            + [(wrap, roof + 0.006), (depth * 0.35, roof + 0.006)]
        )
        mesh = bpy.data.meshes.new("Tape")
        mesh.from_pydata(
            [(x + dx, y, z) for y, z in profile for dx in (-0.42, 0.42)],
            [],
            [(i, i + 1, i + 3, i + 2) for i in range(0, 2 * len(profile) - 2, 2)],
        )
        mesh.update()
        strip = bpy.data.objects.new("Tape across straw", mesh)
        bpy.context.collection.objects.link(strip)
        strip.data.materials.append(tape)
        strip.parent = straw
    return panels


def _check_fit(d, line, markers, cord, straw, panels):
    """Measure the bore, both end stops and the table gap for the box and flat paper."""
    span = d["string_length"] - 2 * d["grip"]
    low, middle, high = d["starts"]
    if not d["finish"] < low < middle < high < d["finish"] + span:
        raise ValueError("Each start must be higher than the finish and reachable on the same line")
    straw_length = d["straw_length"]
    if not 0 < d["cabin_width"] < straw_length < span:
        raise ValueError("The centred box must sit inside the straw ends and fit between the hands")
    overhang = (straw_length - d["cabin_width"]) / 2
    if not isclose(overhang, 1.0, abs_tol=1e-5):
        raise ValueError("The straw must extend 1 cm beyond each end of the roof")
    bpy.context.view_layer.update()
    string_radius = max(v.co.x for v in cord.data.vertices)
    bore = min(hypot(v.co.y, v.co.z) for v in straw.data.vertices)
    gap = 2 * (bore - string_radius)
    if gap <= 0 or not isclose(straw.location.z + bore, string_radius, abs_tol=1e-5):
        raise ValueError("The string must touch the top of the bore without binding")
    roof = panels[0]
    if not isclose(roof.location.z + roof.dimensions.z / 2, -straw.dimensions.z / 2, abs_tol=1e-5):
        raise ValueError("The centre of the roof must touch the underside of the straw")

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
        box_gap = min((panel.matrix_world @ v.co).z for panel in panels for v in panel.data.vertices)
        # The quick route hangs the long paper edge along the back of the straw as before.
        flat_corner = Vector((straw_length / 2, d["straw_diameter"] / 2, -d["flat_height"]))
        flat_gap = (straw.matrix_world @ flat_corner).z
        if min(box_gap, flat_gap) <= 0:
            raise ValueError("A cabin touches the table")
        print(
            f"Start {start} cm: travel {2 * straw.location.x:g} cm, bore gap {gap:.2f} cm, "
            f"box gap {box_gap:.2f} cm, flat gap {flat_gap:.2f} cm, box overhang {overhang:g} cm"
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
    panels = _cabin(d, straw, tape)
    _check_fit(d, line, markers, cord, straw, panels)
    table = material("Cool slate", (0.31, 0.5, 0.62), (9, 9, 9), 0.015)
    box("Table", (0, 0, -1), (250, 400, 2), table, 0)
    light((-18, -22, 38), (0, 0, 11), 13000, 20)
    light((20, 6, 28), (0, 0, 11), 7500, 16)
