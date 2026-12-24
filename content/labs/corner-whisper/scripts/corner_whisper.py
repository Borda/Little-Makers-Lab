"""Build the bent speaking hose on the floor round a wall corner.

Purpose: Check the open bore, that the hose clears the wall corner and that it reaches both seated children.
Scope: Read centimetres from out/geometry.json in the lab working directory. Form both
    walls and the end rims as one open-bore mesh. Model the tube at rest without a person.
    The resting hose has a quarter-circle bend between two straight, equal runs.
Usage: Run make model corner-whisper or make render corner-whisper from the repository root.
Outputs: Add the wall, hose, floor and studio lighting to the current Blender scene.
Failure: Raise ValueError if the bore, floor contact, bend length, corner clearance, reach or line of sight is invalid.
Used by: The shared Blender studio for the corner whisper lab and chapter opening.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, sin, tau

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
    # Distance to the first-quadrant wall is straight for its two faces and radial for its corner.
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


def _check_seats(d) -> None:
    """Confirm that the wall hides the children from each other and that the hose reaches both of them."""
    along, out = d["seat_from_corner"], d["head_from_wall"]
    # The straight line between the heads crosses the wall when its midpoint lies behind both faces.
    depth = (along - out) / 2
    # The bend stays on the floor and each end rises straight to the mouth or the ear.
    route = 2 * hypot(along - d["bend_radius"], d["head_height"]) + pi * d["bend_radius"] / 2
    if depth <= 0 or route >= d["hose_length"]:
        raise ValueError("Check that the wall hides both heads and that the hose reaches them")
    print(f"Seats verified: sight line {depth:.1f} cm inside the wall, {d['hose_length'] - route:.1f} cm of spare hose")


def assemble() -> None:
    """Place the hose on the floor round the outer corner of two walls."""
    d = dimensions()
    plastic = material("Yellow plastic hose", (0.86, 0.47, 0.03), (3, 5, 6), 0.003, 0.3)
    _hose(d, plastic)
    _check_seats(d)

    plaster = material("Painted wall", (0.50, 0.66, 0.70), (2, 2, 2), 0.02)
    trim = material("White skirting", (0.88, 0.88, 0.84), (2, 2, 2), 0.01)
    boards = material("Oak floor", (0.33, 0.21, 0.12), (0.5, 6, 6), 0.02)
    width, height = d["wall_width"], d["wall_height"]
    depth, rise = d["skirting_depth"], d["skirting_height"]
    box("Wall", (width / 2, width / 2, height / 2), (width, width, height), plaster, 0.3)
    side = width / 2 - depth / 2
    box("Skirting", (side, side, rise / 2), (width + depth, width + depth, rise), trim, 0.3)
    box("Floor", (0, 0, -1), (500, 500, 2), boards, 0)
    light((-150, -90, 190), (10, 10, 20), 420000, 130)
    light((60, -190, 150), (20, 10, 20), 240000, 130)
