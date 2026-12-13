"""Model the paper buzzer and measure its finger and vent clearances.

Purpose: Check the assembled instrument and all three listening positions before illustrating the card.
Scope: Read centimetres from the studio's prepared geometry. The square is represented by a flat membrane and
    an idealised pleated skirt. The fingertip is a temporary probe. No membrane dynamics or sound are simulated.
Usage: Run make model paper-kazoo or make render paper-kazoo at the repository root.
Outputs: Leave the instrument on a blue table in the Blender studio and print the measured clearances.
Failure: Raise ValueError for a blocked hole, poor paper fit or incorrect fingertip position before saving.
Used by: tools/studio.py in the model and illustrated builds of the paper buzzer.
"""

from math import atan, cos, hypot, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _shell(name, rings, finish, cap=False):
    """Join circular sections about the tube axis, closing the paper's end or the annular wall."""
    count = len(rings[0])
    faces = [list(range(count))] if cap else []
    for i in range(len(rings) - int(cap)):
        a, b = i * count, (i + 1) % len(rings) * count
        for j in range(count):
            k = (j + 1) % count
            faces.append([a + j, b + j, b + k, a + k])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([point for ring in rings for point in ring], [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _check_fit(d, tube, paper, band):
    """Measure the open bore, vent, paper overlap, band seat and fingertip gaps in local coordinates."""

    def check(label, actual, expected):
        """Allow for Blender's single precision in centimetres."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    rim = max(v.co.x for v in tube.data.vertices)
    check("Tube length", rim - min(v.co.x for v in tube.data.vertices), d["length"])
    check("Tube diameter", tube.dimensions.z, d["diameter"])
    # A ray through the hole must hit the far wall, while the air column remains open.
    hit, point, _, _ = tube.ray_cast((0, -d["diameter"], 0), (0, 1, 0))
    if not hit or tube.ray_cast((-d["length"], 0, 0), (1, 0, 0))[0]:
        raise ValueError("The tube must be hollow with a single vent")
    check("Inner wall", point.y, d["diameter"] / 2 - d["wall"])
    hole = [v.co.x for v in tube.data.vertices if -rim < v.co.x < rim]
    check("Vent diameter", max(hole) - min(hole), d["hole"])
    check("Vent centre", rim - (max(hole) + min(hole)) / 2, d["length"] / 2)
    clearance = min(v.co.x for v in paper.data.vertices) - max(hole)
    if clearance <= 0:
        raise ValueError("A corner of the paper could cover the vent")
    band_start = min(v.co.x for v in band.data.vertices)
    band_end = max(v.co.x for v in band.data.vertices)
    if not rim - (d["paper_side"] - d["diameter"]) / 2 < band_start < band_end < rim:
        raise ValueError("The entire band must fit over the shortest paper flap")
    seat = min(hypot(v.co.y, v.co.z) for v in band.data.vertices)
    check("Band seat", seat, d["diameter"] / 2 + d["paper_thickness"])
    surface = paper.data.polygons[0].center.x
    check("Membrane at rim", surface - rim, d["paper_thickness"])
    radius = d["finger_radius"]
    if radius >= point.y:
        raise ValueError("The fingertip must fit inside the free span")
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius)
    finger = bpy.context.object
    for gap in (1, 0, 1):
        finger.location.x = surface + radius + gap
        bpy.context.view_layer.update()
        tip = min((finger.matrix_world @ v.co for v in finger.data.vertices), key=lambda p: p.x)
        hit, contact, _, _ = paper.ray_cast(finger.location, (-1, 0, 0))
        if not hit:
            raise ValueError("Missing paper at the centre")
        check("Finger clearance", tip.x - contact.x, gap)
        print(f"Fingertip to membrane: {tip.x - contact.x:.3f} cm")
    bpy.data.objects.remove(finger, do_unlink=True)
    print(f"Vent centre {rim:g} cm from rim, paper clearance {clearance:.3f} cm, band radius {seat:g} cm")


def assemble() -> None:
    """Fold a square over the right end and seat the left rim and band on the table."""
    d = dimensions()
    r, end = d["diameter"] / 2, d["length"] / 2
    angles = [2 * pi * i / 192 for i in range(192)]

    def ring(x, radius):
        """Sample one cross section in the plane normal to the tube."""
        return [(x, radius * cos(a), radius * sin(a)) for a in angles]

    card = material("Kraft card", (0.54, 0.275, 0.105), (21, 17, 18), 0.018)
    inner = r - d["wall"]
    tube = _shell("Tube", [ring(end, r), ring(-end, r), ring(-end, inner), ring(end, inner)], card)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=d["hole"] / 2, depth=r, location=(0, -r, 0), rotation=(pi / 2, 0, 0)
    )
    punch = bpy.context.object
    vent = tube.modifiers.new("Side vent", "BOOLEAN")
    vent.object = punch
    vent.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = tube
    bpy.ops.object.modifier_apply(modifier=vent.name)
    bpy.data.objects.remove(punch, do_unlink=True)

    centre = end - d["band_inset"]
    start, stop = centre - d["band_width"] / 2, centre + d["band_width"] / 2
    seat = r + d["paper_thickness"]
    outer = seat + d["band_thickness"]
    rubber = material("Coral rubber", (0.9, 0.045, 0.012), (12, 12, 12), 0.005)
    band = _shell("Band", [ring(stop, outer), ring(start, outer), ring(start, seat), ring(stop, seat)], rubber)
    # Each ray reaches the edge of a square at a different distance. Gather the excess beyond the band.
    edge = []
    for a in angles:
        flap = d["paper_side"] / (2 * max(abs(cos(a)), abs(sin(a)))) - r
        radius = seat + (0.15 + 0.105 * sin(21 * a) + 0.04 * cos(37 * a)) * (1 + sin(a))
        edge.append((end - flap, radius * cos(a), radius * sin(a)))
    white = material("Baking parchment", (0.96, 0.90, 0.75), (24, 24, 24), 0.005)
    paper = _shell("Paper", [ring(end + d["paper_thickness"], seat), ring(start, seat), edge], white, cap=True)
    bpy.context.view_layer.update()
    _check_fit(d, tube, paper, band)

    tilt = atan((outer - r) / (start + end))
    for part in (tube, paper, band):
        part.rotation_euler.y = -tilt
        part.location.z = r * cos(tilt) + end * sin(tilt)
    blue = material("Blue tabletop", (0.067, 0.24, 0.36), (5, 6, 8), 0.01)
    box("Table", (0, 0, -1), (100, 100, 2), blue, 0)
    light((-8, -8, 17), (0, 0, 2), 2200, 9)
    light((10, 4, 9), (0, 0, 2), 1000, 8)
