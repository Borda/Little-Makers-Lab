"""Set a paper house on an upturned shoebox, facing a desk lamp.

Purpose: Check that the paper hides the holes and the torch fits below the box, and show the parts before the test.
Scope: Blender assembles a box with three real holes, a folded sheet with a drawn house, a torch and a lamp.
    The scene uses centimetres throughout. It does not calculate how much light passes through the paper.
Usage: Run make model daytime-stars or make render daytime-stars from the repository root.
Outputs: Add the parts, a pale table and lights to the shared studio and print the checked clearances.
Failure: Raise ValueError if a hole stays uncovered, the house hides a star or the torch or lamp is misplaced.
Used by: The local studio workflow for the illustrated opening of daytime-stars.
"""

from itertools import pairwise
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _rod(name: str, ends: tuple, radii: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Run a round section between two points."""
    start, end = Vector(ends[0]), Vector(ends[1])
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=radii[0], radius2=radii[1], depth=(end - start).length, location=(start + end) / 2
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth_by_angle()
    return obj


def _panel(name: str, points: list, surface: bpy.types.Material) -> bpy.types.Object:
    """Fill a flat outline with colour."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [tuple(range(len(points)))])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(surface)
    return obj


def _shoebox(d: dict) -> None:
    """Build an open box standing on its rim with three holes in the short side at x = 0."""
    length, width, height = d["box"]
    wall = d["wall"]
    card = material("Pale cardboard", (0.72, 0.5, 0.29), (6, 6, 6), 0.004)
    front = box("Front wall", (wall / 2, 0, height / 2), (wall, width, height), card, 0)
    for y in d["hole_places"]:
        ends = ((-1, y, d["hole_height"]), (1, y, d["hole_height"]))
        drill = _rod("Drill", ends, (d["hole_diameter"] / 2,) * 2, card)
        cut = front.modifiers.new("Hole", "BOOLEAN")
        cut.operation = "DIFFERENCE"
        cut.object = drill
        bpy.context.view_layer.objects.active = front
        bpy.ops.object.modifier_apply(modifier=cut.name)
        bpy.data.objects.remove(drill)
    box("Back wall", (length - wall / 2, 0, height / 2), (wall, width, height), card, 0.05)
    for side in (-1, 1):
        box("Long wall", (length / 2, side * (width - wall) / 2, height / 2), (length, wall, height), card, 0.05)
    box("Top", (length / 2, 0, height - wall / 2), (length, width, wall), card, 0.05)


def _paper(d: dict) -> tuple:
    """Hang the folded sheet from the top edge and draw the house at its fold."""
    width, tall = d["paper"]
    height = d["box"][2]
    white = material("White paper", (0.95, 0.95, 0.93), (16, 16, 16), 0.002)
    sheet = box("Folded sheet", (-0.04, 0, height / 2 + 0.02), (0.06, width, height + 0.04), white, 0)
    flap = tall - height
    box("Paper flap", (flap / 2 - 0.05, 0, height + 0.04), (flap, width, 0.06), white, 0)
    tape = material("Yellow paper tape", (0.95, 0.6, 0.08), (9, 9, 9), 0.003)
    for y in (-6, 6):
        box("Tape", (flap, y, height + 0.09), (3.2, 3, 0.04), tape, 0)
    wide, high = d["house"]
    x, foot, eaves = -0.09, 0.4, 0.4 + 0.6 * (high - 0.4)
    half, body = wide / 2, wide / 2 - 0.8
    blue = material("Blue pencil on paper", (0.2, 0.46, 0.8), (14, 14, 14), 0)
    red = material("Red pencil on paper", (0.72, 0.07, 0.04), (14, 14, 14), 0)
    _panel("House", [(x, -body, foot), (x, body, foot), (x, body, eaves), (x, -body, eaves)], blue)
    roof = _panel("Roof", [(x, -half, eaves), (x, half, eaves), (x, 0, high)], red)
    return sheet, roof


def _torch(d: dict) -> None:
    """Lay the torch beside the box, ready to go under it."""
    x, y = 4, -17
    head, end = d["torch_diameter"] / 2, x + d["torch_length"]
    teal = material("Teal plastic", (0.02, 0.42, 0.4), (12, 12, 12), 0.004, 0.35)
    yellow = material("Yellow plastic", (0.95, 0.5, 0.05), (12, 12, 12), 0.004, 0.35)
    red = material("Red plastic", (0.7, 0.05, 0.03), (9, 9, 9), 0)
    _rod("Torch body", ((x, y, head), (x + 6, y, head)), (1.4, 1.4), yellow)
    _rod("Torch neck", ((x + 6, y, head), (x + 8, y, head)), (1.4, head), teal)
    _rod("Torch head", ((x + 8, y, head), (end, y, head)), (head, head), teal)
    glass = material("Pale lens", (0.95, 0.92, 0.75), (1, 1, 1), 0)
    _rod("Glass", ((end, y, head), (end + 0.05, y, head)), (head * 0.8,) * 2, glass)
    box("Switch", (x + 3.4, y, head + 1.4), (1.8, 0.8, 0.4), red, 0.18)


def _lamp(d: dict) -> bpy.types.Object:
    """Stand a desk lamp with its foot at the chosen distance and aim it at the house."""
    teal = material("Teal plastic shade", (0.03, 0.42, 0.4), (3, 3, 3), 0, 0.35, finish="plastic")
    yellow = material("Yellow plastic foot", (0.95, 0.52, 0.06), (3, 3, 3), 0, 0.35, finish="plastic")
    steel = material("Grey metal", (0.45, 0.5, 0.54), (1, 1, 1), 0)
    lens = material("Pale lens", (1, 0.93, 0.7), (1, 1, 1), 0)
    x = -d["lamp_gap"] - 6
    foot = _rod("Lamp foot", ((x, 0, 0), (x, 0, 1.6)), (6, 5.4), yellow)
    elbow, neck = Vector((x - 7, 0, 17)), Vector((x + 3, 0, d["lamp_height"] - 4))
    _rod("Lower arm", ((x, 0, 1.4), elbow), (0.5, 0.5), steel)
    _rod("Upper arm", (elbow, neck), (0.5, 0.5), steel)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=elbow)
    bpy.context.object.data.materials.append(steel)
    aim = (Vector((0, 0, 6)) - neck).normalized()
    start = neck - 2 * aim
    rim = start + 8 * aim
    _rod("Lamp shade", (start, rim), (2, 5), teal)
    _rod("Lamp glass", (rim - 0.1 * aim, rim + 0.06 * aim), (4.5, 4.5), lens)
    return foot


def assemble() -> None:
    """Check the covered holes, the free sky above the house, the torch space and the lamp distance."""
    d = dimensions()
    length, width, height = d["box"]
    _shoebox(d)
    sheet, roof = _paper(d)
    _torch(d)
    foot = _lamp(d)
    top = material("Pale blue painted wood", (0.5, 0.7, 0.8), (0.2, 8, 12), 0.004)
    box("Table", (0, 0, -1), (700, 700, 2), top, 0.15)
    bpy.context.view_layer.update()

    radius = d["hole_diameter"] / 2
    if max(map(abs, d["hole_places"])) + radius > min(width, sheet.dimensions.y) / 2 - 1:
        raise ValueError("The paper must cover every hole with a margin")
    if d["hole_height"] + radius > height - 1 or d["paper"][1] - height < 2:
        raise ValueError("The holes sit too high or the paper does not reach over the top edge")
    sky = d["hole_height"] - radius - max(v.co.z for v in roof.data.vertices)
    if sky < 1.5:
        raise ValueError("The house reaches into the stars")
    if min(b - a for a, b in pairwise(d["hole_places"])) < 4 * radius:
        raise ValueError("The stars stand too close to be counted")
    room = length - d["torch_length"]
    if room < 12 or d["torch_diameter"] > height - 3:
        raise ValueError("The torch needs space under the box and in front of its glass")
    gap = -max((foot.matrix_world @ v.co).x for v in foot.data.vertices)
    if not isclose(gap, d["lamp_gap"], abs_tol=0.05):
        raise ValueError(f"The foot of the lamp stands {gap:.1f} cm from the paper")
    light((-46, -52, 62), (0, 0, 5), 75000, 18)
    light((40, -30, 60), (0, 0, 5), 16000, 34)
    print(f"Three holes covered, {sky:.1f} cm of sky above the house, {room:g} cm for the torch, lamp at {gap:.1f} cm")
