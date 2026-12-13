"""Assemble the tilted paper ring and measure its projected profile.

Purpose: Model the ball, card ring and opposing tape tabs shown on the Saturn observation card.
Scope: Dimensions supplied through the shared studio use centimetres. The rendered view rests on a table, while
    the trial projections use a held model at a fixed viewing distance and assume parallel sight lines.
Usage: Run make model saturn-rings from the repository root to verify fit and save the studio scene.
Outputs: Add the fabricated ring, coloured bands, sphere and tape bridges to the shared Blender scene and report
    the clearances and visible envelope at three angles.
Failure: Raise an error before publishing a scene when the ring contacts the table, fails to fit the ball or
    does not match the card and tape dimensions.
Used by: The saturn-rings card's model and rendered opening.
"""

from math import cos, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _annulus(
    name: str, inner: float, outer: float, z: float, frame: Matrix, finish: bpy.types.Material
) -> bpy.types.Object:
    """Create one flat measured annulus with cardinal points on its boundaries."""
    segments = 96
    directions = [(cos(2 * pi * index / segments), sin(2 * pi * index / segments)) for index in range(segments)]
    vertices = [(radius * x, radius * y, z) for radius in (inner, outer) for x, y in directions]
    faces = [(i, i + segments, (i + 1) % segments + segments, (i + 1) % segments) for i in range(segments)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.matrix_world = frame
    shape.data.materials.append(finish)
    return shape


def _tape(side: int, radius: float, length: float, thickness: float, frame: Matrix, finish: bpy.types.Material) -> None:
    """Follow the curvature of the ball before the tape crosses onto the card."""
    widths = (-0.37, 0.37)
    sphere_edge = sqrt(radius**2 - widths[0] ** 2)
    arc_length = length * 0.45
    angles = [(7 - index) / 7 * arc_length / sphere_edge for index in range(8)]
    profile = [((sphere_edge + 0.006) * cos(angle), sphere_edge * sin(angle)) for angle in angles]
    profile.extend((x, thickness / 2 + 0.01) for x in (radius, sphere_edge + length - arc_length))
    vertices = [(side * x, y, z) for x, z in profile for y in widths]
    faces = [(n, n + 1, n + 3, n + 2) for n in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Curved tape")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tab = bpy.data.objects.new("Opposing tape tab", mesh)
    bpy.context.collection.objects.link(tab)
    tab.matrix_world = frame
    tab.data.materials.append(finish)


def assemble() -> None:
    """Measure the ring fit around the ball and check its appearance as it tilts."""
    d = dimensions()
    ball_radius = d["ball_diameter"] / 2
    inner, outer = d["ring_inner"] / 2, d["ring_outer"] / 2
    card_x, card_y, thickness = d["card"]
    z = ball_radius
    grain = (25, 25, 21)
    back = material("Dark teal worktop", (0.055, 0.20, 0.22), (7, 7, 7), 0.017)
    foam = material("Golden foam", (0.89, 0.46, 0.15), (30, 30, 30), 0.05)
    card = material("Warm lavender card", (0.70, 0.59, 0.79), grain, 0.015)
    shade = material("Purple pencil", (0.29, 0.19, 0.45), grain, 0.01)
    pale = material("Cream pencil", (0.89, 0.82, 0.69), grain, 0.01)
    tape = material("Amber paper tape", (0.78, 0.59, 0.26), grain, 0.008)
    box("Table", (0, 0, -0.5), (110, 100, 1), back, 0.1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius, segments=64, ring_count=32, location=(0, 0, z))
    ball = bpy.context.object
    ball.name = "Soft ball"
    ball.data.materials.append(foam)
    for face in ball.data.polygons:
        face.use_smooth = True

    frame = Matrix.Translation(Vector((0, 0, z))) @ Matrix.Rotation(radians(d["rest_angle"]), 4, "X")
    ring = _annulus("Cut card ring", inner, outer, 0, frame, card)
    solid = ring.modifiers.new("Card thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    for low, high, ink in [(3.3, 3.58, pale), (4.22, 4.65, shade), (5.18, 5.79, pale), (6.2, 6.58, shade)]:
        _annulus("Pencil stripe", low, high, thickness / 2 + 0.002, frame, ink)
    for side in (-1, 1):
        _tape(side, ball_radius, d["tape_length"], thickness, frame, tape)

    radial_lengths = [vertex.co.length for vertex in ring.data.vertices]
    opening, diameter = 2 * min(radial_lengths), 2 * max(radial_lengths)
    clearance = (opening - ball.dimensions.x) / 2
    if not isclose(opening, d["ring_inner"], abs_tol=0.00001) or not isclose(
        diameter, d["ring_outer"], abs_tol=0.00001
    ):
        raise ValueError(f"Unexpected measured ring size: {opening:g} / {diameter:g} cm")
    if not (
        0 < clearance < 0.2
        and diameter < min(card_x, card_y)
        and clearance < 0.55 * d["tape_length"] < outer - ball_radius
    ):
        raise ValueError(f"Ring must fit the stock and pass over the ball; radial clearance {clearance:g} cm")
    graph = bpy.context.evaluated_depsgraph_get()
    finished = ring.evaluated_get(graph)
    points = [vertex.co.copy() for vertex in finished.data.vertices]
    tabletop_clearance = min((frame @ point).z for point in points)
    if tabletop_clearance <= 0:
        raise ValueError(f"The resting ring touches the table at {tabletop_clearance:g} cm")
    for degrees in d["view_angles"]:
        projection = Matrix.Rotation(radians(90 - degrees), 4, "X")
        ordinates = [(projection @ point).y for point in points]
        span = max(ordinates) - min(ordinates)
        ideal = diameter * sin(radians(degrees)) + thickness * cos(radians(degrees))
        if not isclose(span, ideal, abs_tol=0.00001):
            raise ValueError(f"Projected ring at {degrees:g} degrees measures {span:g} cm, expected {ideal:g} cm")
        print(f"Ring opening {opening:.2f} cm, clearance {clearance:.2f} cm, height from {degrees:g}°: {span:.2f} cm")
    print(f"Resting ring clears table by {tabletop_clearance:.2f} cm")
    light((-12, -9, 17), (0, 0, z), 4600, 15)
    light((10, 4, 12), (0, 0, z), 2000, 12)
