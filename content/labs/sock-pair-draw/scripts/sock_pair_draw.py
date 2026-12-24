"""Model the open paper bag and six plain socks before they are hidden.

Purpose: Check that all socks fit the bag and that the third sock always completes a pair.
Scope: Centimetres from dimensions.yaml size a pleated paper shell and six flat knitted socks on the floor.
Usage: Run make model sock-pair-draw or make render sock-pair-draw from the repository root.
Outputs: Add the bag, three blue and three red socks, floorboards and lighting to the studio scene.
Failure: Raise ValueError when socks overlap, float, do not fit the bag or cannot settle the question.
Used by: The local studio workflow for the sock-pair-draw lab's illustrated opening.
"""

from itertools import combinations
from math import isclose

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material

# The outline runs from the cuff down the heel, along the sole and back over the toes, as shares of foot and height.
OUTLINE = [(0.44, 1), (0.98, 1), (0.98, 0.45), (0.97, 0.24), (0.8, 0.12), (0.4, 0.01), (0.12, 0.02), (0.0, 0.16)]
OUTLINE += [(0.08, 0.3), (0.34, 0.41), (0.44, 0.55)]


def _bag(d: dict, x: float) -> None:
    """Fold both narrow sides inward and leave the top open."""
    a, b, height, fold = d["bag_width"] / 2, d["bag_depth"] / 2, d["bag_height"], d["pleat"]
    ring = [(-a, -b), (a, -b), (a - fold, 0), (a, b), (-a, b), (-a + fold, 0)]
    vertices = [(u, v, z) for z in (0, height) for u, v in ring]
    faces = [(5, 4, 3, 2, 1, 0)] + [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)]
    mesh = bpy.data.meshes.new("Kraft paper")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material("Kraft paper", (0.62, 0.36, 0.15), (8, 8, 14), 0.018))
    bag = bpy.data.objects.new("Open bag", mesh)
    bpy.context.collection.objects.link(bag)
    wall = bag.modifiers.new("Paper thickness", "SOLIDIFY")
    wall.thickness = 0.05
    wall.offset = 1
    bag.location = (x, 0, wall.thickness)


def _sock(d: dict, x: float, y: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Lay one soft sock flat with a ribbed cuff at the far end."""
    foot, height, thick = d["sock_foot"], d["sock_height"], d["sock_thickness"]
    soft = thick * 0.4
    curve = bpy.data.curves.new("Knitted sock", "CURVE")
    curve.dimensions = "2D"
    curve.fill_mode = "BOTH"
    curve.extrude, curve.bevel_depth, curve.bevel_resolution = thick / 2 - soft, soft, 5
    line = curve.splines.new("BEZIER")
    line.bezier_points.add(len(OUTLINE) - 1)
    line.use_cyclic_u = True
    for point, (u, v) in zip(line.bezier_points, OUTLINE):
        point.co = ((u - 0.5) * (foot - 2 * soft), (v - 0.5) * (height - 2 * soft), 0)
        kind = "VECTOR" if v == 1 else "AUTO"
        point.handle_left_type = point.handle_right_type = kind
    sock = bpy.data.objects.new("Knitted sock", curve)
    bpy.context.collection.objects.link(sock)
    sock.location = (x, y, thick / 2)
    curve.materials.append(finish)
    left, right = (OUTLINE[0][0] - 0.5) * foot, (OUTLINE[1][0] - 0.5) * foot
    ribs = 9
    pitch = (right - left) / ribs
    for i in range(ribs):
        centre = (x + left + (i + 0.5) * pitch, y + height / 2 - 1.8, thick / 2)
        box("Ribbed cuff", centre, (pitch * 1.1, 3.6, thick), finish, 0.28)
    return sock


def _check_draws(d: dict) -> None:
    """Try every possible handful: two socks may differ, three never do."""
    socks = [colour for colour in range(d["colours"]) for _ in range(d["socks_per_colour"])]
    two = [len(set(hand)) < 2 for hand in combinations(socks, 2)]
    three = [len(set(hand)) < 3 for hand in combinations(socks, 3)]
    if all(two) or not any(two) or not all(three):
        raise ValueError("Two socks must sometimes match and three must always hold a pair")
    print(f"Pairs in {sum(two)} of {len(two)} handfuls of two and {sum(three)} of {len(three)} handfuls of three")


def assemble() -> None:
    """Lay the two colours in two rows beside the bag and measure them."""
    d = dimensions()
    _check_draws(d)
    count = d["socks_per_colour"] * d["colours"]
    clear = d["bag_width"] - 2 * d["pleat"]
    if d["sock_foot"] >= clear or d["sock_height"] >= d["bag_height"]:
        raise ValueError("A flat sock must pass through the opening and stay below the rim")
    if (count + 2) * d["sock_thickness"] >= d["bag_depth"]:
        raise ValueError("The socks and the two spare ones must leave room for a hand")
    if d["sock_spacing"] <= d["sock_foot"] or d["row_spacing"] <= d["sock_height"]:
        raise ValueError("The socks must lie apart")

    bag_x = -26
    first = bag_x + d["bag_width"] / 2 + 5 + d["sock_foot"] / 2
    _bag(d, bag_x)
    colours = [("Blue knit", (0.02, 0.16, 0.62)), ("Red knit", (0.72, 0.035, 0.025))]
    socks = []
    for row, (name, tint) in enumerate(colours):
        finish = material(name, tint, (6, 6, 6), 0.03)
        y = (0.5 - row) * d["row_spacing"]
        socks += [_sock(d, first + i * d["sock_spacing"], y, finish) for i in range(d["socks_per_colour"])]
    bpy.context.view_layer.update()
    for sock in socks:
        low = min((sock.matrix_world @ v.co).z for v in sock.to_mesh().vertices)
        sock.to_mesh_clear()
        if not isclose(low, 0, abs_tol=0.01):
            raise ValueError("Each sock must rest on the floor")
        size = sock.dimensions
        if size.x > d["sock_foot"] + 0.3 or size.y > d["sock_height"] + 0.3:
            raise ValueError(f"A sock measures {size.x:.1f} × {size.y:.1f} cm")
    floorboards()
    light((-30, -30, 70), (0, 0, 0), 30000, 40)
    light((45, 10, 60), (0, 0, 0), 14000, 45)
    print(f"{len(socks)} socks rest on the floor and fit an opening of {clear:g} × {d['bag_depth']:g} cm")
