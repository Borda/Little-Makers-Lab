"""Build the three-straw panpipes held in a folded card body.

Purpose: Give the lab and chapter artwork a dimensioned view of the same instrument a child makes.
Scope: Read centimetres from out/geometry.json and model three equal-bore straws with open blowing rims and
    flat closed ends, two short straw pieces that fill the gaps, one tape strip over the row and a thin card body.
    The front half of the card is bent over the row along its shortest path, and its free edge meets the back half.
Usage: Run make model straw-flute or make render straw-flute in the repository root.
Outputs: Populate the shared tabletop scene and print the tube lengths, the mouth clearance and the width of the glued seam.
Failure: Raise if a bore, cap, spacer or rim is out of place, the card hides a closed end or the seam is too narrow.
Used by: The straw-flute model and render workflow. The scene supports fit checks, while playable pitch requires a physical trial.
"""

from math import acos, atan2, cos, hypot, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, finish):
    """Add one mesh with a single finish."""
    mesh = bpy.data.meshes.new(f"{name} surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _straw(name, length, start, y, z, outer, inner, finish):
    """Make an axially open, round tube with a solid wall and a visible cut rim."""
    count = 48
    vertices = [
        (x, y + radius * cos(2 * pi * i / count), z + radius * sin(2 * pi * i / count))
        for x, radius in ((start, outer), (start + length, outer), (start + length, inner), (start, inner))
        for i in range(count)
    ]
    faces = [
        (
            ring * count + i,
            ring * count + (i + 1) % count,
            ((ring + 1) % 4) * count + (i + 1) % count,
            ((ring + 1) % 4) * count + i,
        )
        for ring in range(4)
        for i in range(count)
    ]
    tube = _mesh(name, vertices, faces, finish)
    for face in tube.data.polygons:
        face.use_smooth = face.index // count in (0, 2)
    return tube, count


def _hug(first, last, axis, radius, floor, reach):
    """Trace a sheet that rises from the floor, lies over the row and returns to the floor.

    reach holds the distances from the first and the last axis to the two places where it touches the floor.
    """
    left, right = [], []
    for distance, side in ((reach[0], left), (reach[1], right)):
        slope = atan2(axis - floor, distance) + acos(
            sqrt(distance**2 + (axis - floor) ** 2 - radius**2) / hypot(distance, axis - floor)
        )
        side.append((distance, floor))
        side += [(radius * sin(slope * k / 8), axis + radius * cos(slope * k / 8)) for k in range(8, -1, -1)]
    return [(first - y, z) for y, z in left] + [(last + y, z) for y, z in reversed(right)]


def _measured(profile):
    """Add the length along the sheet to every point."""
    total, result = 0.0, []
    for i, (y, z) in enumerate(profile):
        total += hypot(y - profile[i - 1][0], z - profile[i - 1][1]) if i else 0
        result.append((total, y, z))
    return result


def _sheet(name, profile, near, far, thickness, finish):
    """Extrude a bent sheet between two cut edges given along its flat length."""
    vertices = []
    for i, (along, y, z) in enumerate(profile):
        before, after = profile[max(i - 1, 0)], profile[min(i + 1, len(profile) - 1)]
        dy, dz = after[1] - before[1], after[2] - before[2]
        size = hypot(dy, dz)
        top = (y - dz / size * thickness, z + dy / size * thickness)
        vertices += [(near(along), y, z), (far(along), y, z), (far(along), *top), (near(along), *top)]
    last = 4 * (len(profile) - 1)
    faces = [
        (4 * i + a, 4 * i + (a + 1) % 4, 4 * i + 4 + (a + 1) % 4, 4 * i + 4 + a)
        for i in range(len(profile) - 1)
        for a in range(4)
    ]
    return _mesh(name, vertices, [*faces, (3, 2, 1, 0), (last, last + 1, last + 2, last + 3)], finish)


def _tubes(d, start, first, axis, tape):
    """Place the three sounding straws and compare every rim, bore and cap."""
    outer, inner, thickness = d["outer_radius"], d["inner_radius"], d["cap_thickness"]
    colors = [(0.39, 0.19, 0.70), (0.93, 0.33, 0.08), (0.04, 0.55, 0.57)]
    finishes = [material(f"Straw {i + 1}", color, (30, 30, 5), 0.001, 0.38) for i, color in enumerate(colors)]
    for index, length in enumerate(reversed(d["lengths"])):
        y = first + index * d["spacing"]
        tube, count = _straw(f"Tube {length:g} cm", length, start, y, axis, outer, inner, finishes[index])
        end = start + length
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=count,
            radius=outer,
            depth=thickness,
            location=(end + thickness / 2, y, axis),
            rotation=(0, pi / 2, 0),
        )
        cap = bpy.context.object
        cap.name = f"Sealed end {length:g} cm"
        cap.data.materials.append(tape)
        # The folded piece reaches this far up the straw on both sides, and the wrapped piece covers it.
        sleeve = (d["seal_tape"] - 2 * outer) / 2
        _straw(f"Tape sleeve {length:g} cm", sleeve + thickness, end - sleeve, y, axis, outer + thickness, outer, tape)
        mouth = min(vertex.co.x for vertex in tube.data.vertices)
        far_end = max(vertex.co.x for vertex in tube.data.vertices)
        cap_inner = min((cap.matrix_world @ vertex.co).x for vertex in cap.data.vertices)
        heights = [vertex.co.z for vertex in list(tube.data.vertices)[2 * count :]]
        bore = max(heights) - min(heights)
        pairs = [(mouth, start), (far_end - mouth, length), (cap_inner, far_end), (bore, 2 * inner)]
        if not all(isclose(a, b, abs_tol=0.00001) for a, b in pairs):
            raise ValueError(f"{tube.name}: bore, rim or cap is out of position")
        print(f"{tube.name}: {far_end - mouth:g} cm long, {bore:g} cm bore, open rim in line, cap in contact")
    return finishes[1]


def _body(d, start, first, axis, card, tape):
    """Fold the card over the row, tape the row down and close the free edge."""
    half, height = d["card"][0] / 2, d["card"][1]
    thick, corner, edge = d["card_thickness"], d["corner_radius"], d["edge_height"]
    last, outer = first + 2 * d["spacing"], d["outer_radius"]
    top = start + d["mouth_clear"]

    def near(along):
        over = max(0, along - half + corner)
        return top + corner - sqrt(max(0, corner**2 - over**2))

    def far(along):
        return top + height - (height - edge) * along / half

    steps = [half * i / 40 for i in range(41)]
    _sheet("Card back", [(y, y, 0) for y in steps], near, far, thick, card)
    strip = _hug(first, last, axis, outer, thick, (first - 0.3, 1))
    band = start + d["band_start"]
    _sheet(
        "Tape strip over the row",
        _measured([*strip, (last + 1.3, thick)]),
        lambda _: band,
        lambda _: band + d["band_width"],
        d["band_thickness"],
        tape,
    )
    bend = _measured(_hug(first, last, axis, outer + d["band_thickness"], thick, (first, d["seam_reach"])))
    used, meeting, _ = bend[-1]
    seam = half - used
    rest = [(used + seam * i / 12, meeting + seam * i / 12, thick) for i in range(1, 13)]
    _sheet("Card front", bend + rest, near, far, thick, card)
    lip = meeting + seam
    closing = [(lip - 0.6, 2 * thick), (lip, 2 * thick), (lip + 0.08, thick), (half + 0.01, thick)]
    closing = [(lip - 0.6 + 0.1 * i, 2 * thick) for i in range(6)] + closing[1:]
    _sheet("Tape over the free edge", [(min(y, half), y, z) for y, z in closing], near, far, d["band_thickness"], tape)
    if seam < d["seam_min"] or not lip < half:
        raise ValueError(f"The two halves meet on {seam:.2f} cm, too little to glue")
    for index, length in enumerate(reversed(d["lengths"])):
        hidden = far(first + index * d["spacing"]) - start
        if hidden > length - 0.5:
            raise ValueError(f"The body hides the closed end of the {length:g} cm straw")
        print(
            f"{length:g} cm straw: {hidden - d['mouth_clear']:.2f} cm inside the body, {length - hidden:.2f} cm below it"
        )
    print(f"Halves meet on {seam:.2f} cm, front edge ends {half - lip:.2f} cm before the back edge")


def assemble() -> None:
    """Check the row, the gaps between the straws and the body around them."""
    d = dimensions()
    lengths, outer, inner, spacing = d["lengths"], d["outer_radius"], d["inner_radius"], d["spacing"]
    if lengths != sorted(set(lengths)) or len(lengths) != 3 or not 0 < inner < outer < spacing / 2:
        raise ValueError("Fit requires three distinct lengths, positive walls and separated equal bores")
    if not isclose(spacing, 4 * outer):
        raise ValueError("A piece of the same straw must fill the gap between two straws")
    if d["band_start"] < d["mouth_clear"] or d["mouth_clear"] < 2:
        raise ValueError("Tape and card must stay at least 2 cm from the lips")
    start = -lengths[-1] / 2
    first = d["fold_margin"] + outer
    axis = d["card_thickness"] + outer
    tape = material("Honey masking tape", (0.95, 0.56, 0.13), (55, 55, 65), 0.002)
    card = material("Kraft card", (0.72, 0.47, 0.25), (30, 30, 30), 0.002)
    before = set(bpy.data.objects)
    orange = _tubes(d, start, first, axis, tape)
    for index in (0.5, 1.5):
        place = start + d["mouth_clear"]
        _straw(f"Straw piece {index:g}", d["spacer"], place, first + index * spacing, axis, outer, inner, orange)
    _body(d, start, first, axis, card, tape)
    # Centre the instrument on the table without changing any fit.
    for part in set(bpy.data.objects) - before:
        part.location.y -= d["card"][0] / 4
    print(
        f"Common open end at {start:g} cm, body {d['mouth_clear']:g} cm below the rims, gaps filled by {2 * outer:g} cm pieces"
    )
    table = material("Warm slate tabletop", (0.48, 0.57, 0.62), (25, 30, 12), 0.005)
    box("Table", (0, 0, -0.5), (95, 84, 1), table, 0.12)
    light((-12, -9, 15), (0, 0, 0), 1800, 12)
    light((10, 7, 12), (0, 0, 0), 900, 8)
