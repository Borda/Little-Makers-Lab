"""Build the double card arrow on its bottle stand and check balance, wind side, clearance and tipping.

Purpose: Give the illustrator the glued arrow with its coin, the pen cap bearing and the weighted bottle at scale.
Scope: Read centimetres from out/geometry.json. Bend both card layers around the coin and the pen cap. Estimate the
    balance point, the lean, the side that yields to the wind, the starting breeze and the tipping wind from stated
    masses and drag values. The airflow and the friction of a real pen cap on a real skewer are outside this model.
Usage: Run make model wind-vane or make render wind-vane from the repository root.
Outputs: Add the weather vane and a table to the shared studio and report the measured clearances and limits.
Failure: Raise ValueError if the coin or cap does not fit, the arrow is top-heavy, its nose would yield before its
    tail, or it reaches the stand or the waving card.
Used by: The shared Blender studio for model checks and illustrated editions of the weather vane.
"""

from itertools import pairwise
from math import atan, atan2, cos, degrees, hypot, pi, sin, sqrt, tau
from random import Random

import bmesh
import bpy
from geometry import mesh_object
from liquids import liquid
from mathutils import Matrix
from studio import box, dimensions, light, material

AIR, GRAVITY = 1.2, 9.81
# Drag of a flat card and of a bottle standing across the wind.
FLAT, BOTTLE = 1.2, 1.1


def _lathe(name, profile, finish, *, closed=False):
    """Turn a list of radius and height pairs around the vertical axis."""
    n = 64
    vertices = [(r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    rows = len(profile)
    faces = [
        (j * n + i, j * n + (i + 1) % n, (j + 1) % rows * n + (i + 1) % n, (j + 1) % rows * n + i)
        for j in range(rows if closed else rows - 1)
        for i in range(n)
    ]
    if not closed:
        faces += [tuple(reversed(range(n))), tuple(range((rows - 1) * n, rows * n))]
    for face in mesh_object(name, vertices, faces, finish).data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _outline(d):
    """List the stations along the arrow with the outer and the inner half-height of the card."""
    point, shaft, tail = d["point_height"] / 2, d["shaft_height"] / 2, d["tail_height"] / 2
    notch = d["arrow_length"] - d["notch_depth"]
    return [
        (0, 0, 0),
        (d["point_length"], point, 0),
        (d["point_length"], shaft, 0),
        (d["tail_start"], shaft, 0),
        (d["tail_shoulder"], tail, 0),
        (notch, tail, 0),
        (d["arrow_length"], tail, tail),
    ]


def _area(d):
    """Return the area of one card layer and its centre from the tip."""
    area = moment = 0
    for (x0, a0, b0), (x1, a1, b1) in pairwise(_outline(d)):
        h0, h1, width = 2 * (a0 - b0), 2 * (a1 - b1), x1 - x0
        if width > 0:
            piece = (h0 + h1) * width / 2
            area += piece
            moment += piece * (x0 + width * (h0 + 2 * h1) / (3 * (h0 + h1)))
    return area, moment / area


def _gap(d, x):
    """Return half of the opening between the two layers at one distance from the tip."""
    from_cap, from_coin = abs(x - d["cap_from_tip"]), abs(x - d["coin_from_tip"])
    cap = d["pen_cap_diameter"] / 2 * (1 + cos(pi * min(from_cap / 3, 1))) / 2
    coin = d["coin_thickness"] / 2 * min(1, max(0, (d["coin_diameter"] / 2 + 0.3 - from_coin) / 0.3))
    return max(cap, coin)


def _layer(d, side, middle, inside, outside, red):
    """Bend one card layer around the coin and the cap.

    The point is painted on the outer face.
    """
    stations = []
    for start, end in pairwise(_outline(d)):
        steps = max(1, round((end[0] - start[0]) / 0.12))
        stations += [[a + (b - a) * i / steps for a, b in zip(start, end, strict=True)] for i in range(steps + 1)]
    for half in (-1, 1):
        vertices, faces = [], []
        for x, outer, inner in stations:
            near = _gap(d, x)
            far = near + d["card_thickness"]
            section = ((near, inner), (near, outer), (far, outer), (far, inner))
            vertices += [(x - d["cap_from_tip"], side * y, middle + half * z) for y, z in section]
        for a in range(0, 4 * (len(stations) - 1), 4):
            faces += [(a + j, a + (j + 1) % 4, a + 4 + (j + 1) % 4, a + 4 + j) for j in range(4)]
        mesh = mesh_object("Card arrow layer", vertices, faces, inside).data
        mesh.materials.append(outside)
        mesh.materials.append(red)
        for face in mesh.polygons:
            if face.index % 4 == 2:
                face.material_index = 2 if stations[face.index // 4 + 1][0] <= d["point_length"] else 1
        work = bmesh.new()
        work.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(work, faces=work.faces)
        work.to_mesh(mesh)
        work.free()


def _tape(d, side, mouth, finish):
    """Run one strip from the lower edge of the shaft up over the free part of the pen cap."""
    radius, half = d["pen_cap_diameter"] / 2, 0.5
    top = mouth + d["shaft_height"]
    rows = []
    for z in (mouth, top, top + 0.25, mouth + d["pen_cap_length"] - 0.5):
        for i in range(13):
            x = half * (i / 6 - 1)
            flat = _gap(d, d["cap_from_tip"] + x) + d["card_thickness"]
            rows.append((x, side * ((flat if z <= top else sqrt(radius**2 - x**2)) + 0.02), z))
    faces = [(13 * j + i, 13 * j + i + 1, 13 * j + i + 14, 13 * j + i + 13) for j in range(3) for i in range(12)]
    mesh_object("Tape strip", rows, faces, finish)


def _stand(d):
    """Stand the skewer in a bottle of stones with the lid as its upper support."""
    h, r, foot, lid = d["bottle_height"], d["bottle_radius"], d["bottle_foot_radius"], d["lid_radius"]
    neck = h - d["lid_height"]
    outer = [(foot, 0), (r - 0.1, 0.5), (r, 1.1)]
    for z in (6, 11):
        outer += [(r, z - 0.3), (r - 0.12, z), (r, z + 0.3)]
    outer.append((r, neck - 5.5))
    steps = 14
    for i in range(1, steps + 1):
        s = i / steps
        outer.append((r + (1.25 - r) * (1 - cos(pi * s)) / 2, neck - 5.5 + 4.7 * s))
    outer.append((1.25, neck + 0.9))
    pet = material("Clear PET plastic", (0.72, 0.88, 0.95), (1, 1, 1), 0, 0.08)
    liquid(pet, (0.86, 0.95, 0.98), ripple=0, index=1.08, transmission=0.96)
    _lathe("Bottle", [*outer, *((rr - 0.06, max(z, 0.06)) for rr, z in reversed(outer))], pet)

    def inside(z):
        """Return the inner radius of the bottle at one height."""
        for (r0, z0), (r1, z1) in pairwise(outer):
            if z0 <= z <= z1:
                return r0 + (r1 - r0) * (z - z0) / max(z1 - z0, 1e-6) - 0.08
        return 1.1

    rng = Random(4)
    greys = [
        material(f"Smooth river stone {i}", c, (5, 5, 5), 0.02)
        for i, c in enumerate(((0.20, 0.17, 0.14), (0.33, 0.27, 0.20), (0.11, 0.12, 0.13), (0.42, 0.37, 0.30)))
    ]
    z = 0.75
    while z < neck - 1.2:
        ring = inside(z) - 0.56
        count = max(3, int(tau * ring / 0.98))
        turn = rng.random() * tau
        for i in range(count):
            angle = turn + i * tau / count
            place = (ring * cos(angle), ring * sin(angle), z + rng.uniform(-0.25, 0.25))
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.52, location=place)
            stone = bpy.context.object
            stone.name = "Stone"
            stone.scale = (rng.uniform(0.8, 1.1), rng.uniform(0.8, 1.1), rng.uniform(0.6, 0.95))
            stone.rotation_euler = (rng.random() * 3, rng.random() * 3, rng.random() * 3)
            stone.data.materials.append(rng.choice(greys))
            for face in stone.data.polygons:
                face.use_smooth = True
        z += 0.74
    blue = material("Blue bottle lid", (0.05, 0.25, 0.55), (6, 6, 6), 0.004)
    hole = d["lid_hole"] / 2
    _lathe(
        "Bottle lid", [(hole, neck + 0.95), (lid, neck), (lid, h - 0.1), (lid - 0.1, h), (hole, h)], blue, closed=True
    )
    wood = material("Bamboo skewer", (0.78, 0.55, 0.27), (1.5, 1.5, 0.2), 0.01)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32,
        radius=d["skewer_diameter"] / 2,
        depth=d["skewer_length"] - 0.1,
        location=(0, 0, d["skewer_length"] / 2 + 0.05),
    )
    bpy.context.object.name = "Skewer"
    bpy.context.object.data.materials.append(wood)


def _balance(d, tip, middle, mouth):
    """Return the vane mass, its balance point from the tip and its depth below the bearing point."""
    area, centre = _area(d)
    card = 2 * area * d["card_density"]
    carried = card + d["mass_coin"]
    point = (card * centre + d["mass_coin"] * d["coin_from_tip"]) / carried
    total = carried + d["mass_pen_cap"]
    below = tip - (carried * middle + d["mass_pen_cap"] * (mouth + d["pen_cap_length"] / 2)) / total
    if below < 1:
        raise ValueError("The centre of mass must hang at least 1 cm below the bearing point")
    if abs(point - d["cap_from_tip"]) > 0.3:
        raise ValueError(f"The arrow balances {point:.2f} cm from the tip, away from the drawn cap")
    return total, point, below


def _wind(d, total, tip, middle):
    """Check that the tail yields and estimate the starting breeze and the wind that tips the stand."""
    area, centre = _area(d)
    behind = centre - d["cap_from_tip"]
    # Nearly in line with the wind, each part pulls with the square of its height and the tail works in the wake.
    point, tail = d["point_height"] ** 2, d["tail_height"] ** 2 - d["point_height"] ** 2
    ends = (d["point_length"] * 2 / 3, (d["tail_start"] + d["arrow_length"]) / 2)
    in_line = (point * ends[0] + tail * ends[1]) / (point + tail) - d["cap_from_tip"]
    if behind < 2.5 or in_line < 1:
        raise ValueError("The wind must push well behind the pen cap, or the point will not face it")
    # A flat end turning on a flat roof rubs at two thirds of its radius.
    friction = 0.3 * total / 1000 * GRAVITY * d["skewer_diameter"] / 200 * 2 / 3
    start = sqrt(friction / (0.5 * AIR * FLAT * area / 1e4 * behind / 100))
    sail = FLAT * area / 1e4 * middle / 100
    bottle = BOTTLE * 2 * d["bottle_radius"] * d["bottle_height"] / 1e4 * d["bottle_height"] / 200
    hold = d["mass_stand"] / 1000 * GRAVITY * d["bottle_foot_radius"] / 100
    tipping = sqrt(hold / (0.5 * AIR * (sail + bottle)))
    if start > 1 or tipping < 8 or hold / (tip / 100) < 0.5:
        raise ValueError("The vane must start below 1 m/s and the stand must hold to at least 8 m/s and 0.5 N")
    return behind, in_line, start, tipping


def _fits(d):
    """Return the glue margin around the coin and the play in the cap after checking the parts that nest."""
    half_angle = atan2(d["point_height"] / 2, d["point_length"])
    margin = d["coin_from_tip"] * sin(half_angle) - d["coin_diameter"] / 2
    play = d["pen_cap_bore"] - d["skewer_diameter"]
    if not 0 < play or not d["pen_cap_bore"] < d["pen_cap_diameter"] or d["lid_hole"] < d["skewer_diameter"]:
        raise ValueError("The skewer must turn inside the pen cap and pass the lid")
    if margin < 0.3 or d["coin_from_tip"] + d["coin_diameter"] / 2 > d["point_length"]:
        raise ValueError("The coin needs 0.3 cm of card beside it and must stay inside the point")
    if d["cap_from_tip"] - 3 < d["point_length"] or d["cap_from_tip"] + 3 > d["tail_start"]:
        raise ValueError("The card needs 3 cm of dry shaft on both sides of the cap to bend round it")
    return margin, play


def assemble() -> None:
    """Check the glued arrow, its bearing and the free sweep above the bottle and beside the waving card."""
    d = dimensions()
    tip, lid_top = d["skewer_length"], d["bottle_height"]
    mouth = tip - d["pen_cap_depth"]
    middle = mouth + d["shaft_height"] / 2
    margin, play = _fits(d)
    total, point, below = _balance(d, tip, middle, mouth)
    behind, in_line, start, tipping = _wind(d, total, tip, middle)

    # The arrow leans until the mouth of the pen cap touches the skewer.
    lean = atan(play / 2 / d["pen_cap_depth"])
    slip = below * total / (total - d["mass_pen_cap"]) * play / 2 / d["pen_cap_depth"]
    reach = d["arrow_length"] - d["cap_from_tip"]
    drop = tip - middle + d["tail_height"] / 2
    clearance = tip - drop * cos(lean) - reach * sin(lean) - lid_top
    if clearance < 0.5:
        raise ValueError("The leaning tail must stay at least 0.5 cm above the bottle lid")
    beside = d["bottle_radius"] + d["fan_stop"] - hypot(reach, d["card_thickness"])
    if beside < 2 or d["fan_stop"] >= d["fan_distance"]:
        raise ValueError("The waving card must stop at least 2 cm before the turning tail")

    inside = material("Grey back of a cereal box", (0.50, 0.45, 0.37), (13, 13, 13), 0.006)
    gold = material("Yellow card", (0.95, 0.60, 0.08), (9, 9, 9), 0.008)
    red = material("Red felt-tip on card", (0.72, 0.09, 0.05), (9, 9, 9), 0.008)
    tape = material("Clear tape", (0.66, 0.78, 0.84), (8, 8, 8), 0.003)
    teal = material("Teal pen cap", (0.03, 0.42, 0.38), (6, 6, 6), 0.004)
    for side in (-1, 1):
        _layer(d, side, middle, inside, gold, red)
        _tape(d, side, mouth, tape)
    outer, top = d["pen_cap_diameter"] / 2, mouth + d["pen_cap_length"]
    _lathe("Pen cap", [(outer, mouth), (outer, top - 0.12), (outer - 0.12, top), (0.01, top)], teal)
    # Turn the finished arrow a little so that its two layers show.
    for part in list(bpy.context.scene.objects):
        part.matrix_world = Matrix.Rotation(-pi / 10, 4, "Z") @ part.matrix_world
    _stand(d)
    print(
        f"Coin margin {margin:.2f} cm. Vane {total:.1f} g, balance {point:.2f} cm from the tip, "
        f"centre of mass {below:.2f} cm below the bearing."
    )
    print(
        f"Play in the cap {play:.2f} cm, lean limit {degrees(lean):.1f} degrees, reached with the cap "
        f"{slip:.2f} cm off balance. Leaning tail {clearance:.2f} cm above the lid, "
        f"level shaft {mouth - lid_top:.2f} cm above it."
    )
    print(
        f"Wind pushes {behind:.2f} cm behind the cap broadside and {in_line:.2f} cm behind it nearly in line. "
        f"Estimated start at {start:.1f} m/s, tipping at {tipping:.1f} m/s. "
        f"The waving card stops {beside:.2f} cm from the turning tail."
    )
    table = material("Pale cool tabletop", (0.58, 0.69, 0.70), (8, 8, 10), 0.006)
    box("Table", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-20, -23, 46), (0, 0, 15), 15800, 25)
    light((17, 15, 40), (0, 0, 16), 9600, 20)
