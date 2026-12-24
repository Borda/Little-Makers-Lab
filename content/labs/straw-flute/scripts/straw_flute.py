"""Build the three-straw panpipes with a common line of open rims.

Purpose: Give the lab and chapter artwork a dimensioned view of the same instrument a child makes.
Scope: Read centimetres from out/geometry.json and model three equal-bore straws with open blowing rims,
    flat closed ends and two tape strips, one below and one above. An idealised tape cap covers each closed end and a tape sleeve wraps its sides.
Usage: Run make model straw-flute or make render straw-flute in the repository root.
Outputs: Populate the shared tabletop scene and print the measured tube lengths, bore and alignment.
Failure: Raise if the walls cannot surround a bore or the tube, tape and end caps cannot meet as intended.
Used by: The straw-flute model and render workflow. The scene supports fit checks, while playable pitch requires a physical trial.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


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
    mesh = bpy.data.meshes.new(f"{name} wall")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tube = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(tube)
    tube.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = face.index // count in (0, 2)
    return tube, count


def assemble() -> None:
    """Check all three bores, cap contacts, tape contacts and open end alignment."""
    d = dimensions()
    lengths = d["lengths"]
    outer, inner = d["outer_radius"], d["inner_radius"]
    spacing = d["spacing"]
    band_start, band_width = d["band_start"], d["band_width"]
    thickness = d["cap_thickness"]
    if lengths != sorted(set(lengths)) or len(lengths) != 3 or not 0 < inner < outer < spacing / 2:
        raise ValueError("Fit requires three distinct lengths, positive walls and separated equal bores")
    if not 0 < band_start < band_start + band_width < lengths[0] or thickness <= 0:
        raise ValueError("The band must touch each tube between its ends")
    start = -lengths[-1] / 2
    tape = material("Honey masking tape", (0.95, 0.56, 0.13), (55, 55, 65), 0.002)
    colors = [(0.04, 0.55, 0.57), (0.93, 0.33, 0.08), (0.39, 0.19, 0.70)]
    band_x = start + band_start + band_width / 2
    band_length = 2 * (spacing + outer + d["band_overhang"])
    under, over = (
        box(name, (band_x, 0, z), (band_width, band_length, thickness), tape, 0.01)
        for name, z in (
            ("Tape strip under the row", thickness / 2),
            ("Tape strip over the row", 2 * outer + 1.5 * thickness),
        )
    )
    axis = outer + thickness
    for index, (length, color) in enumerate(zip(lengths, colors, strict=True)):
        y = (index - 1) * spacing
        finish = material(f"Straw {index + 1}", color, (30, 30, 5), 0.001, 0.38)
        tube, count = _straw(f"Tube {length:g} cm", length, start, y, axis, outer, inner, finish)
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
        bore_vertices = [vertex.co.z for vertex in list(tube.data.vertices)[2 * count :]]
        bore = max(bore_vertices) - min(bore_vertices)
        over_contact = min((over.matrix_world @ vertex.co).z for vertex in over.data.vertices)
        under_contact = max((under.matrix_world @ vertex.co).z for vertex in under.data.vertices)
        if not all(
            isclose(a, b, abs_tol=0.00001)
            for a, b in [
                (mouth, start),
                (far_end - mouth, length),
                (cap_inner, far_end),
                (bore, 2 * inner),
                (over_contact, axis + outer),
                (under_contact, axis - outer),
            ]
        ):
            raise ValueError(f"{tube.name}: bore, rim, cap or tape contact is out of position")
        print(f"{tube.name}: {far_end - mouth:g} cm long, {bore:g} cm bore, cap and both tape strips in contact")
    print(f"Common open end at {start:g} cm, {spacing - 2 * outer:g} cm gap between straws")
    table = material("Warm slate tabletop", (0.48, 0.57, 0.62), (25, 30, 12), 0.005)
    box("Table", (0, 0, -0.5), (95, 84, 1), table, 0.12)
    light((-12, -9, 15), (0, 0, 0), 1800, 12)
    light((10, 7, 12), (0, 0, 0), 900, 8)
