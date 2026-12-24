"""Build the polar-pass model and check the fixed crossing at each turn.

Purpose: Model the marked ball, cardboard ring, paper arrow and paper satellite for the opening illustration.
Scope: Use centimetres from dimensions.yaml. Represent the Earth turn as three discrete orientations around a vertical axis.
Usage: Run make model satellite-track from the repository root to verify fit.
Outputs: Save a Blender scene of the first pass and print the diameter, band length and four crossing sites.
Failure: Raise if the ball does not meet the rim, the satellite does not clear the band or the expected equatorial sites do
    not rotate through the fixed reference.
Used by: The geometry stamp and opening images in the satellite-track lab.
"""

from math import cos, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ring(name: str, center_z: float, inner: float, outer: float, height: float, finish: bpy.types.Material) -> None:
    """Make a shallow open ring with a horizontal upper face."""
    segments = 96
    vertices = [
        (r * cos(2 * pi * index / segments), r * sin(2 * pi * index / segments), z)
        for z, r in (
            (center_z - height / 2, inner),
            (center_z - height / 2, outer),
            (center_z + height / 2, outer),
            (center_z + height / 2, inner),
        )
        for index in range(segments)
    ]
    faces = []
    for layer in range(4):
        for index in range(segments):
            start = layer * segments
            other = (layer + 1) % 4 * segments
            next_index = (index + 1) % segments
            faces.append((start + index, start + next_index, other + next_index, other + index))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(finish)


def assemble() -> None:
    """Check the ball fit, paper geometry and four positions under the fixed orbit."""
    d = dimensions()
    r = d["ball_diameter"] / 2
    opening = d["ring"]["opening_radius"]
    rim_width, rim_height = d["ring"]["wall"], d["ring"]["height"]
    band_width, thickness = d["band_width"], d["paper_thickness"]
    above_rim = sqrt(r * r - opening * opening)
    center_z = rim_height + above_rim
    tabletop = material("Light wooden tabletop", (0.72, 0.6, 0.45), (7, 7, 7), 0.014)
    blue = material("Foam ball", (0.13, 0.42, 0.6), (32, 32, 32), 0.031)
    white = material("White paper", (0.88, 0.86, 0.8), (19, 19, 19), 0.008)
    cardboard = material("Tube cardboard", (0.5, 0.31, 0.16), (11, 11, 11), 0.01)
    yellow = material("Yellow tape", (0.92, 0.52, 0.045), (19, 19, 19), 0.008)
    ink = material("Pencil line", (0.05, 0.1, 0.2), (17, 17, 17), 0.0)

    box("Table", (0, 0, -0.5), (80, 75, 1), tabletop, 0.12)
    _ring("Cardboard ring", rim_height / 2, opening, opening + rim_width, rim_height, cardboard)
    for side in (-1, 1):
        box("Ring tape", (side * (opening + 0.65), 0, 0.02), (1.1, 0.9, 0.03), yellow, 0.005)
        box("Ring tape", (side * (opening + rim_width + 0.02), 0, 0.35), (0.03, 0.9, 0.7), yellow, 0.005)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=r, location=(0, 0, center_z))
    ball = bpy.context.object
    ball.name = "Foam globe"
    ball.data.materials.append(blue)
    for polygon in ball.data.polygons:
        polygon.use_smooth = True

    # Compare the real rim vertices with the ball radius to check the seat all the way around.
    rim = bpy.data.objects["Cardboard ring"]
    upper_inner = rim.data.vertices[-96:]
    if not isclose(ball.dimensions.x, d["ball_diameter"], abs_tol=0.0001) or any(
        not isclose((point.co - ball.location).length, r, abs_tol=0.0001) for point in upper_inner
    ):
        raise ValueError("Globe mesh must contact the upper inner edge of the ring")
    _ring("Paper equator band", center_z, sqrt(r * r - (band_width / 2) ** 2), r + thickness, band_width, white)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.5, depth=0.09, location=(0, 0, center_z + r - 0.02))
    bpy.context.object.name = "North pole tape"
    bpy.context.object.data.materials.append(yellow)
    locations = ("Indonesia", "Pacific Ocean", "Ecuador", "Gabon")
    sites = {}
    for quarter, name in enumerate(locations):
        angle = radians(-90 + 90 * quarter)
        position = Vector((cos(angle), sin(angle), 0))
        sites[name] = position
        bpy.ops.object.text_add(
            location=position * (r + 3 * thickness) + ball.location, rotation=(pi / 2, 0, angle + pi / 2)
        )
        letter = bpy.context.object
        letter.name = name
        letter.data.body = name[0]
        letter.data.align_x, letter.data.align_y = "CENTER", "CENTER"
        letter.data.size = 1.5
        letter.data.offset = 0.02
        letter.data.materials.append(ink)
        fold = angle + pi / 4
        reach = r + thickness
        box(
            "Fold",
            (reach * cos(fold), reach * sin(fold), center_z),
            (0.05, 0.03, band_width),
            ink,
            0.004,
        ).rotation_euler.z = fold + pi / 2

    crossings = []
    for turn in d["example_turns"]:
        angle = radians(turn)
        aligned = [
            name for name, pos in sites.items() if isclose(pos.x * sin(angle) + pos.y * cos(angle), -1, abs_tol=0.0001)
        ]
        if len(aligned) != 1:
            raise ValueError(f"Expected one site under the arrow after {turn:g} degrees")
        crossings.extend(aligned)
    if crossings != ["Indonesia", "Gabon", "Ecuador", "Pacific Ocean"]:
        raise ValueError("The strip order should follow eastward rotation of Earth")

    gap = d["satellite_gap"]
    span, body_length = d["satellite"]
    if gap <= thickness or rim_height + band_width / 2 >= center_z:
        raise ValueError("Paper satellite and equator marks must clear the ball and ring")
    # Between passes the satellite lies flat on the table, so nothing in the opening hangs by itself.
    if not isclose(span, 3 * body_length):
        raise ValueError("The satellite must divide into three squares")
    place, tilt = Vector((6.6, -4.6, 0.02)), 0.18
    along = Vector((cos(tilt), sin(tilt), 0))
    box("Paper satellite", tuple(place), (span, body_length, thickness), white, 0.004).rotation_euler.z = tilt
    lift = Vector((0, 0, 0.018))
    for offset in (-1, 1):
        for shift in (-body_length / 2, -body_length / 6, body_length / 6):
            spot = place + lift + along * offset * (body_length - shift)
            box("Panel line", tuple(spot), (0.05, body_length, 0.01), ink, 0.002).rotation_euler.z = tilt
        middle = place + lift + along * offset * body_length
        box("Panel line", tuple(middle), (body_length, 0.05, 0.01), ink, 0.002).rotation_euler.z = tilt
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.5, depth=0.012, location=tuple(place + lift))
    bpy.context.object.name = "Drawn camera"
    bpy.context.object.data.materials.append(ink)
    width, length = d["arrow_paper"]
    arrow = box("Arrow paper", (0, -opening - 0.5 - length / 2, 0.02), (width, length, thickness), white, 0.004)
    shaft_y = arrow.location.y
    box("Arrow shaft", (0, shaft_y - 0.3, 0.045), (0.25, 2.2, 0.012), ink, 0.003)
    tip_mesh = bpy.data.meshes.new("Arrow tip")
    tip_mesh.from_pydata(
        [(-0.6, shaft_y + 0.6, 0.05), (0.6, shaft_y + 0.6, 0.05), (0, shaft_y + 1.6, 0.05)], [], [(0, 1, 2)]
    )
    tip_mesh.update()
    tip = bpy.data.objects.new("Arrow tip", tip_mesh)
    bpy.context.collection.objects.link(tip)
    tip.data.materials.append(ink)
    if not isclose(arrow.location.x, ball.location.x):
        raise ValueError("The arrow must point at the middle of the ball")
    print(f"Ball diameter {ball.dimensions.x:g} cm; seated at radius {opening:g} cm; equator wrap {2 * pi * r:.2f} cm")
    print(f"Fixed arrow: {list(zip(d['example_turns'], crossings, strict=True))}; satellite gap {gap:g} cm")
    light((-10, -12, 19), (0, 0, 3), 5000, 14)
    light((11, 8, 14), (0, 0, 3), 2500, 11)
