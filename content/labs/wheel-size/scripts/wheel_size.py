"""Check how far the wheels of a card measuring wheel roll in one turn on a paper track.

Purpose: Model a folded handle with a corrugated wheel on a split pin at the start of the track and confirm that one
    complete rim length fits the marked line for every wheel size.
Scope: Read centimetres from the prepared geometry. Check the strip, the free legs, the pin, the view of the red line
    and the rolling edge at rest. Friction, slipping and the strength of the card are omitted.
Usage: Run make model wheel-size or make render wheel-size from the project root.
Outputs: Add the prepared track, ruler, measuring wheel and spare wheel to the Blender scene. Report the rim lengths
    and the spare track in centimetres.
Failure: Raise ValueError if a wheel, leg, pin, mark or contact point fails the dimensional checks.
Used by: tools/studio.py during local model and illustrated book builds.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from geometry import flat_disc, mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

SIDES = 256


def _check_handle(d) -> float:
    """Check the folded strip, the glued part, the free legs and the pin, then return the length of one leg."""
    width, length, layer = d["strip"]
    leg = length / 2
    free = leg - d["glue"] - d["hole"]
    if free < max(d["limits"]) / 2 + 0.5:
        raise ValueError("Keep the legs free of glue above the largest wheel")
    if min(d["limits"]) / 2 - d["hole"] < d["min_gap"]:
        raise ValueError("Keep the legs clear of the paper under the smallest wheel")
    if min(d["limits"]) / 2 - d["hole"] < d["min_visible"]:
        raise ValueError("The red line must show below the legs")
    if width / 2 - d["pin"][2] < 0.6:
        raise ValueError("Leave card on both sides of the pin hole")
    stack = d["wheel_thickness"] + 2 * layer
    if d["pin"][1] - stack < 1:
        raise ValueError("The pin legs must pass the wheel and both legs and still open")
    print(f"Handle {leg:g} cm long, legs free for {free:g} cm above the pin, pin passes {stack:.2f} cm of card")
    small = min(d["diameters"]) / 2
    half = (width / 2) / sin(radians(d["handle_tilt"]))
    print(f"Pointing up, the red line shows beyond {half:.2f} cm from the pin, the small wheel reaches {small:g} cm")
    if half > small - d["min_visible"]:
        raise ValueError("The red line must peek out beside the handle at half a turn")
    return leg


def _wheel(name, diameter, d, card, liner):
    """Make one upright wheel round the origin: two smooth liners with a corrugated edge between them."""
    radius, thick = diameter / 2, d["wheel_thickness"]
    skin = 0.05
    rings = [
        (radius, -thick / 2),
        (radius, -thick / 2 + skin),
        (radius - 0.06, 0),
        (radius, thick / 2 - skin),
        (radius, thick / 2),
    ]
    vertices = [(r * sin(2 * pi * i / SIDES), y, -r * cos(2 * pi * i / SIDES)) for r, y in rings for i in range(SIDES)]
    faces = [
        (a + i, a + (i + 1) % SIDES, a + (i + 1) % SIDES + SIDES, a + i + SIDES)
        for a in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    faces += [tuple(range(SIDES)), tuple(range(len(vertices) - SIDES, len(vertices)))]
    wheel = mesh_object(name, vertices, faces, card)
    wheel.data.materials.append(liner)
    for face in wheel.data.polygons:
        face.material_index = 0 if len(face.vertices) > 4 else 1
    return wheel


def _check_roll(wheel, line, sheet, diameter):
    """Measure one circuit along the front rim of the upright wheel and compare it with the track."""
    bpy.context.view_layer.update()
    points = [wheel.matrix_world @ wheel.data.vertices[i].co for i in range(SIDES)]
    length = sum((points[i] - points[i - 1]).length for i in range(SIDES))
    start = line.location.x - line.dimensions.x / 2
    deck = sheet.location.z + sheet.dimensions.z / 2
    if not isclose(length, pi * diameter, abs_tol=0.001) or length > line.dimensions.x:
        raise ValueError(f"The measured rim of {length:g} cm must match one turn and fit the track")
    contact = min(points, key=lambda p: p.z)
    if not isclose(contact.z, deck, abs_tol=0.0001) or not isclose(contact.x, start, abs_tol=0.0001):
        raise ValueError("Stand the wheel on the paper over the start of the line")
    print(f"Wheel {diameter:g} cm, one turn {length:.3f} cm, track left {line.dimensions.x - length:.3f} cm")


def _red_line(d, diameter, ink):
    """Draw the red line from the centre to the rim on the front of a wheel round the origin."""
    span = diameter / 2 - 0.05
    return box("Red line", (0, -d["wheel_thickness"] / 2 - 0.006, -span / 2), (d["red_line"], 0.01, span), ink, 0)


def _handle(d, leg, axle, thin, seam, gold):
    """Fold the strip over the wheel, glue its upper part and put the pin through both legs."""
    width, _, layer = d["strip"]
    outer, inner = d["wheel_thickness"] / 2 + layer / 2 + 0.02, layer / 2
    top, bottom = leg - d["hole"], -d["hole"]
    joined, bend = top - d["glue"], top - d["glue"] - 1.6
    turn = Matrix.Translation(axle) @ Matrix.Rotation(radians(-d["handle_tilt"]), 4, "Y")
    for side in (-1, 1):
        path = [(outer, bottom), (outer, bend), (inner, joined), (inner, top)]
        vertices = [
            (x, side * (y + shift), z)
            for y, z in path
            for x in (-width / 2, width / 2)
            for shift in (-layer / 2, layer / 2)
        ]
        faces = [(0, 1, 3, 2), (12, 14, 15, 13)]
        for a in range(0, 12, 4):
            faces += [
                (a, a + 2, a + 6, a + 4),
                (a + 1, a + 5, a + 7, a + 3),
                (a, a + 4, a + 5, a + 1),
                (a + 2, a + 3, a + 7, a + 6),
            ]
        part = mesh_object("Handle leg", vertices, faces, thin)
        part.matrix_world = turn
    line = box("Glue line", (0, -layer - 0.01, joined), (width, 0.01, 0.05), seam, 0)
    line.matrix_world = turn @ line.matrix_world
    front = -outer - layer / 2
    head = d["pin"][0]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=axle + Vector((0, front, 0)))
    knob = bpy.context.object
    knob.name, knob.scale = "Pin head", (head, 0.16, head)
    knob.data.materials.append(gold)
    for face in knob.data.polygons:
        face.use_smooth = True
    for side in (-1, 1):
        flap = box("Pin leg", (side * 0.7, -front + 0.03, 0), (1.4, 0.05, 0.3), gold, 0.01)
        flap.matrix_world = turn @ flap.matrix_world


def assemble() -> None:
    """Check every wheel size on the track, then show the large wheel in its handle and the small one beside it."""
    d = dimensions()
    small, large = d["diameters"]
    low, high = d["limits"]
    width, depth, thickness = d["sheet"]
    track, y = d["track"], d["track_y"]
    if not low <= small < large <= high or not 0 < track <= min(width, d["ruler"][0]):
        raise ValueError("Use two different wheels and a straight track within the sheet and ruler")
    leg = _check_handle(d)
    paper = material("Paper", (0.95, 0.91, 0.82), (16, 16, 16), 0.003)
    ink = material("Graphite", (0.02, 0.03, 0.05), (7, 7, 7), 0.001)
    red = material("Red pencil", (0.75, 0.03, 0.02), (12, 12, 12), 0.002)
    card = material("Corrugated cardboard", (0.62, 0.38, 0.17), (6, 6, 40), 0.01)
    edge = material("Cut cardboard edge", (0.42, 0.24, 0.1), (30, 30, 30), 0.03)
    thin = material("Thin card", (0.95, 0.62, 0.2), (14, 14, 14), 0.003)
    gold = material("Brass", (0.85, 0.55, 0.12), (8, 8, 8), 0.001, 0.25)
    sheet = box("A4", (0, 0, -thickness / 2), d["sheet"], paper, 0)
    line = box("Track", (0, y, 0), (track, 0.08, 0.001), ink, 0)
    box("Start mark", (-track / 2, y, 0), (0.08, 2.8, 0.001), ink, 0)

    for diameter in sorted({low, small, high, large}):
        wheel = _wheel(f"Wheel {diameter:g} cm", diameter, d, card, edge)
        axle = Vector((-track / 2, y, diameter / 2))
        wheel.matrix_world = Matrix.Translation(axle)
        _check_roll(wheel, line, sheet, diameter)
        if diameter not in (small, large):
            bpy.data.objects.remove(wheel, do_unlink=True)
            continue
        mark = _red_line(d, diameter, red)
        place = Matrix.Translation(axle)
        if diameter == small:
            x, parked_y = d["parked"]
            if (
                abs(x) + diameter / 2 > width / 2
                or abs(parked_y) + diameter / 2 > depth / 2
                or parked_y + diameter / 2 >= y
            ):
                raise ValueError("Keep the spare wheel on the sheet and clear of the track")
            place = Matrix.Translation((x, parked_y, d["wheel_thickness"] / 2)) @ Matrix.Rotation(-pi / 2, 4, "X")
            flat_disc("Pin hole", (x, parked_y, d["wheel_thickness"] + 0.012), 0.22, 0.004, ink)
        wheel.matrix_world = place
        mark.matrix_world = place @ mark.matrix_world
        if diameter == large:
            _handle(d, leg, axle, thin, edge, gold)

    wood = material("Maple", (0.9, 0.54, 0.23), (0.18, 12, 12), 0.01)
    length, breadth, high = d["ruler"]
    near = y + 3.4
    box("Ruler", (0, near + breadth / 2, high / 2), d["ruler"], wood, 0.04)
    for i in range(2 * length + 1):
        tick = 1.25 if i % 10 == 0 else 0.85 if i % 2 == 0 else 0.5
        box("Graduation", ((i - length) / 2, near + tick / 2, high), (0.045, tick, 0.003), ink, 0)
    surface = material("Table", (0.055, 0.42, 0.42), (5, 5, 5), 0.007)
    box("Table", (0, 0, -1 - thickness), (100, 100, 2), surface, 0.1)
    light((-20, -18, 28), (0, 0, 0), 6200, 18)
    light((18, 8, 18), (0, 0, 0), 3000, 14)
