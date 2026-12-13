"""Build the bent speaking hose on a low work surface.

Purpose: Check the open bore and that the hose clears the carton in a tabletop corner.
Scope: Read centimetres from out/geometry.json in the lab working directory. Form both
    walls and the end rims as one open-bore mesh. Model the tube at rest without a person.
    The resting hose has a quarter-circle bend between two straight, equal runs.
Usage: Run make model corner-whisper or make render corner-whisper from the repository root.
Outputs: Add the box, hose, surface and studio lighting to the current Blender scene.
Failure: Raise ValueError if the bore, floor contact, bend length or corner clearance is invalid.
Used by: The shared Blender studio for the corner whisper lab and chapter opening.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _hose(d, rubber):
    """Sweep a hollow, ribbed circular section along two tangents and an open bend."""
    radius = d["bend_radius"]
    length = d["hose_length"]
    inner, outer = d["inner_diameter"] / 2, d["outer_diameter"] / 2
    arc = pi * radius / 2
    straight = (length - arc) / 2
    if not 0 < inner < outer - d["rib_depth"] < outer < radius or straight <= 0:
        raise ValueError("The hose needs an open bore and two positive straight runs")

    sides = 48
    rows = round(length / d["rib_pitch"] * 8)
    vertices = []
    centers = []
    for row in range(rows + 1):
        distance = row / rows * length
        # The two straight runs meet the curve tangent to its endpoints.
        if distance < straight:
            x, y, nx, ny = -radius, straight - distance, -1.0, 0.0
        elif distance > straight + arc:
            x, y, nx, ny = distance - straight - arc, -radius, 0.0, -1.0
        else:
            angle = pi + (distance - straight) / radius
            nx, ny = cos(angle), sin(angle)
            x, y = radius * nx, radius * ny
        centers.append(Vector((x, y, outer)))
        rib = outer - d["rib_depth"] * (1 - cos(distance / d["rib_pitch"] * tau)) / 2
        for ring in (rib, inner):
            for side in range(sides):
                angle = tau * side / sides
                vertices.append((x + ring * cos(angle) * nx, y + ring * cos(angle) * ny, outer + ring * sin(angle)))

    # Bridge each inside/outside pair of rings at the two rims, leaving the central opening clear.
    row_size = 2 * sides
    faces = []
    for side in range(sides):
        following = (side + 1) % sides
        for row in range(rows):
            outer_a = row * row_size + side
            outer_b = row * row_size + following
            faces.append((outer_a, outer_a + row_size, outer_b + row_size, outer_b))
            faces.append((outer_a + sides, outer_b + sides, outer_b + row_size + sides, outer_a + row_size + sides))
        end = rows * row_size
        faces.append((side, following, following + sides, side + sides))
        faces.append((end + side, end + side + sides, end + following + sides, end + following))

    mesh = bpy.data.meshes.new("Open-bore hose")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    hose = bpy.data.objects.new("Speaking hose", mesh)
    bpy.context.collection.objects.link(hose)
    mesh.materials.append(rubber)
    for face in mesh.polygons:
        face.use_smooth = True

    measured_length = sum((after - before).length for before, after in pairwise(centers))
    # Distance to the first-quadrant carton is straight for its two faces and radial for its corner.
    clearance = min(Vector((min(v.co.x, 0), min(v.co.y, 0))).length for v in mesh.vertices)
    openings = [mesh.vertices[index + sides].co for index in (0, rows * row_size)]
    if not (
        isclose(measured_length, length, abs_tol=0.01)
        and isclose(clearance, radius - outer, abs_tol=0.01)
        and isclose(min(v.co.z for v in mesh.vertices), 0, abs_tol=0.00001)
        and all(
            isclose((point - center).length, inner, abs_tol=0.00001)
            for point, center in zip(openings, (centers[0], centers[-1]))
        )
    ):
        raise ValueError("Check hose length, corner clearance, contact and bore")
    print(
        f"Hose fit verified: {measured_length:.2f} cm route, {clearance:.2f} cm corner clearance, {2 * inner:g} cm bore"
    )


def assemble() -> None:
    """Place the hose round the corner of a closed carton on the table."""
    d = dimensions()
    rubber = material("Teal hose", (0.008, 0.23, 0.26), (3, 5, 6), 0.003, 0.26)
    _hose(d, rubber)

    cardboard = material("Kraft cardboard", (0.62, 0.36, 0.16), (4, 5, 13), 0.06)
    tape = material("Paper packing tape", (0.72, 0.53, 0.29), (9, 9, 12), 0.025)
    surface = material("Pale limestone", (0.69, 0.73, 0.70), (0.5, 1, 1), 0.07)
    side, height = d["box_side"], d["box_height"]
    box("Carton", (side / 2, side / 2, height / 2), (side, side, height), cardboard, 0.4)
    box("Paper packing tape", (side / 2, side / 2, height + 0.02), (4.8, side - 0.25, 0.04), tape, 0.015)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0)
    light((-74, -81, 135), (13, 13, 14), 188000, 110)
    light((60, 45, 93), (24, 23, 8), 105000, 100)
