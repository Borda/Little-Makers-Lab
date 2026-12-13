"""Build the polar-pass model and check the fixed crossing at each turn.

Purpose: Model the marked ball, shallow lid, arrow and paper satellite for the opening illustration.
Scope: Use centimetres from dimensions.yaml. Represent the Earth turn as three discrete orientations around a vertical axis.
Usage: Run make model satellite-track from the repository root to verify fit.
Outputs: Save a Blender scene of the first pass and print the diameter, band length and three crossing sites.
Failure: Raise if the ball does not meet the rim, the satellite crosses the surface or the expected equatorial sites do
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
    """Check the ball fit, paper geometry and three positions under the fixed orbit."""
    d = dimensions()
    r = d["ball_diameter"] / 2
    opening = d["lid"]["opening_radius"]
    rim_width, rim_height = d["lid"]["rim_width"], d["lid"]["height"]
    band_width, thickness = d["band_width"], d["paper_thickness"]
    above_rim = sqrt(r * r - opening * opening)
    center_z = rim_height + above_rim
    tabletop = material("Dusty violet tabletop", (0.18, 0.14, 0.23), (7, 7, 7), 0.014)
    blue = material("Foam ball", (0.05, 0.26, 0.41), (32, 32, 32), 0.031)
    white = material("Cream masking tape", (0.83, 0.77, 0.64), (19, 19, 19), 0.008)
    plum = material("Plum lid", (0.42, 0.18, 0.34), (11, 11, 11), 0.01)
    yellow = material("Golden card", (0.92, 0.52, 0.045), (19, 19, 19), 0.008)
    gray = material("Slate paper", (0.11, 0.25, 0.28), (17, 17, 17), 0.008)
    box("Table", (0, 0, -0.5), (80, 75, 1), tabletop, 0.12)
    _ring("Shallow reused lid", rim_height / 2, opening, opening + rim_width, rim_height, plum)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=r, location=(0, 0, center_z))
    ball = bpy.context.object
    ball.name = "Foam globe"
    ball.data.materials.append(blue)
    for polygon in ball.data.polygons:
        polygon.use_smooth = True

    # Compare the real rim vertices with the ball radius to check the seat all the way around.
    rim = bpy.data.objects["Shallow reused lid"]
    upper_inner = rim.data.vertices[-96:]
    if not isclose(ball.dimensions.x, d["ball_diameter"], abs_tol=0.0001) or any(
        not isclose((point.co - ball.location).length, r, abs_tol=0.0001) for point in upper_inner
    ):
        raise ValueError("Globe mesh must contact the upper inner lip of the lid")
    _ring("Paper equator band", center_z, sqrt(r * r - (band_width / 2) ** 2), r + thickness, band_width, white)
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=24, radius=0.24, depth=thickness, location=(0, 0, center_z + side * r)
        )
        bpy.context.object.name = "Pole mark"
        bpy.context.object.data.materials.append(yellow)
    locations = ("Indonesia", "Pacific Ocean", "Ecuador", "Gabon")
    colors = [(0.8, 0.14, 0.09), (0.12, 0.28, 0.53), (0.75, 0.44, 0.035), (0.09, 0.47, 0.28)]
    sites = {}
    for quarter, name in enumerate(locations):
        angle = radians(-90 + 90 * quarter)
        position = Vector((cos(angle), sin(angle), 0))
        sites[name] = position
        mark = box(
            name,
            tuple(position * (r + 2 * thickness) + ball.location),
            (0.33, thickness, 0.57),
            material(name, colors[quarter], (16, 16, 16), 0.004),
            0.016,
        )
        mark.rotation_euler.z = angle + pi / 2

    crossings = []
    for turn in d["example_turns"]:
        angle = radians(turn)
        aligned = [
            name for name, pos in sites.items() if isclose(pos.x * sin(angle) + pos.y * cos(angle), -1, abs_tol=0.0001)
        ]
        if len(aligned) != 1:
            raise ValueError(f"Expected one site under the arrow after {turn:g} degrees")
        crossings.extend(aligned)
    if crossings != ["Indonesia", "Gabon", "Ecuador"]:
        raise ValueError("The strip order should follow eastward rotation of Earth")

    gap = d["satellite_gap"]
    span, body_length = d["satellite"]
    elevation = center_z + 1.0
    _, front, _ = ball.location
    satellite_y = front - r - gap
    # Slightly folded panels stand away from the table-fixed meridian; the paper never touches the globe.
    body = box("Folded paper satellite", (0, satellite_y, elevation), (0.95, 0.72, body_length), white, 0.05)
    for side in (-1, 1):
        panel_width = (span - 0.95) / 2 + 0.08
        panel = box(
            "Folded solar panel",
            (side * (span + 0.95) / 4, satellite_y, elevation),
            (panel_width, 0.10, 0.96),
            gray,
            0.025,
        )
        panel.rotation_euler.y = side * 0.13
    if satellite_y + body.dimensions.y / 2 >= front - r - thickness or rim_height + band_width / 2 >= center_z:
        raise ValueError("Paper satellite and equator marks must clear the ball and lid")
    arrow = box("Table arrow shaft", (0, -5.15, 0.015), (0.28, 2.75, 0.028), yellow, 0.005)
    tip_mesh = bpy.data.meshes.new("Arrow tip")
    tip_mesh.from_pydata([(-0.55, -4.1, 0.027), (0.55, -4.1, 0.027), (0, -3.1, 0.027)], [], [(0, 1, 2)])
    tip_mesh.update()
    tip = bpy.data.objects.new("Table arrow tip", tip_mesh)
    bpy.context.collection.objects.link(tip)
    tip.data.materials.append(yellow)
    box("Spare scrap paper", (4.6, 1.0, 0.025), (2.6, 4.8, 0.045), white, 0.012).rotation_euler.z = -0.25
    if not isclose(arrow.location.x, ball.location.x):
        raise ValueError("Fixed table mark must point through the two poles")
    print(f"Ball diameter {ball.dimensions.x:g} cm; seated at radius {opening:g} cm; equator wrap {2 * pi * r:.2f} cm")
    print(f"Fixed arrow: {list(zip(d['example_turns'], crossings, strict=True))}; satellite gap {gap:g} cm")
    light((-10, -12, 19), (0, 0, 3), 5000, 14)
    light((11, 8, 14), (0, 0, 3), 2500, 11)
