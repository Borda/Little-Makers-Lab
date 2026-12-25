"""Build the four-cup wind rotor on its bottle stand and check bearing, balance, clearance and tipping.

Purpose: Give the illustrator the taped cups, marked cup, card cross, pen cap bearing and weighted bottle at scale.
Scope: Read centimetres from out/geometry.json. Lay each paper cup on its side with its mouth along the tangent of the
    rotor. Estimate the balance, the lean, the starting breeze and the tipping wind from stated masses and drag values.
    The airflow and the friction of a real pen cap on a real skewer are outside this model.
Usage: Run make model cup-anemometer or make render cup-anemometer from the repository root.
Outputs: Add the model and a garden table to the shared studio and report the measured clearances and limits.
Failure: Raise ValueError if a cup misses its arm, the rotor is top-heavy, touches the stand, or the stand tips early.
Used by: The shared Blender studio for model checks and both publication view renders.
"""

from itertools import combinations, pairwise
from math import atan, atan2, cos, degrees, hypot, isclose, pi, sin, sqrt, tau
from random import Random

import bpy
from garden import picnic_table
from geometry import mesh_object
from liquids import liquid
from mathutils import Matrix, Vector
from studio import box, dimensions, material

UP = Vector((0, 0, 1))
AIR, GRAVITY = 1.2, 9.81
# Drag of a hollow and of a rounded cup face, and of a bottle standing across the wind.
HOLLOW, ROUNDED, BOTTLE = 1.4, 0.4, 1.1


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


def _cup(d, side, arm_top, paper, rim_finish, tape):
    """Lay an open cup on its slanting wall across the cardboard arm and strap it down."""
    angle = pi * side / 2
    radial = Vector((cos(angle), sin(angle), 0))
    tangent = Vector((-sin(angle), cos(angle), 0))
    r, foot, wall, depth = d["cup_radius"], d["cup_foot_radius"], d["cup_wall"], d["cup_depth"]
    lean = atan((r - foot) / depth)
    axis = tangent * cos(lean) + UP * sin(lean)
    normal = UP * cos(lean) - tangent * sin(lean)
    rim = radial * d["cup_offset"] + tangent * d["rim_from_arm_centre"] + UP * arm_top + normal * r
    profile = [(-depth, foot), (0, r), (0, r - wall), (-depth + wall, foot - wall)]
    n = 64
    vertices = [
        rim + axis * x + radius * (radial * cos(i * tau / n) + normal * sin(i * tau / n))
        for x, radius in profile
        for i in range(n)
    ]
    faces = [tuple(range(n)), tuple(reversed(range(3 * n, 4 * n)))]
    for start in range(0, 3 * n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a + n, b + n, b, a))
    cup = mesh_object("Marked cup" if side == 3 else "Paper cup", vertices, faces, paper)
    mesh = cup.data
    mesh.materials.append(rim_finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
        if n + 2 <= face.index < 2 * n + 2:
            face.material_index = 1

    # The seam line under the cup must lie on the card across the whole arm.
    low_rim, low_foot = rim - normal * r, rim - axis * depth - normal * foot
    reach = [low_foot.dot(tangent), low_rim.dot(tangent)]
    if not isclose(low_rim.z, arm_top, abs_tol=0.001) or not isclose(low_foot.z, arm_top, abs_tol=0.001):
        raise ValueError(f"{cup.name} must lie flat on the top of its arm")
    if reach[0] > -d["arm_width"] / 2 or not 0 < reach[1] <= d["arm_width"] / 2:
        raise ValueError(f"{cup.name} must span the arm with its rim just inside the edge")

    _strap(d, radial, tangent, rim, axis, normal, arm_top, tape)
    centre = rim - axis * depth * 0.45
    return cup, centre


def _strap(d, radial, tangent, rim, axis, normal, arm_top, tape):
    """Run one flat band of tape from the arm over the cup and down over the end of the arm."""
    r, foot, depth, half = d["cup_radius"], d["cup_foot_radius"], d["cup_depth"], d["tape_width"] / 2
    rows = []
    for edge in (-half, half):
        back = d["rim_from_arm_centre"] - edge
        radius = r - (r - foot) * back / depth + 0.03
        centre = rim - axis * back
        row = [radial * 3.4 + tangent * edge + UP * (arm_top + 0.03)]
        row += [
            centre + radius * (cos(phase) * radial + sin(phase) * normal)
            for phase in (pi * (1.12 - 1.24 * i / 40) for i in range(41))
        ]
        end = d["arm_length"] / 2 + 0.03
        row += [radial * end + tangent * edge + UP * z for z in (arm_top, arm_top - d["arm_thickness"] - 0.03)]
        row.append(radial * (end - 1.8) + tangent * edge + UP * (arm_top - d["arm_thickness"] - 0.03))
        rows.append(row)
    n = len(rows[0])
    mesh_object("Tape strap", rows[0] + rows[1], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], tape)


def _cross(d, mouth, card):
    """Stack two arms with one round hole that grips the pen cap."""
    bore, thickness = d["pen_cap_diameter"] / 2, d["arm_thickness"]
    beside = d["arm_width"] / 2 - bore
    if beside < 0.7:
        raise ValueError("The arm needs at least 0.7 cm of card on both sides of the pen cap")
    for layer, size in enumerate(((d["arm_length"], d["arm_width"]), (d["arm_width"], d["arm_length"]))):
        z = mouth + thickness * (layer + 0.5)
        arm = box("Card arm", (0, 0, z), (*size, thickness), card, 0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=bore, depth=2 * thickness, location=(0, 0, z))
        cutter = bpy.context.object
        modifier = arm.modifiers.new("Cap hole", "BOOLEAN")
        modifier.object = cutter
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
        for x, solid in ((0, False), (bore + 0.1, True)):
            if arm.ray_cast(Vector((x, 0, thickness)), Vector((0, 0, -1)), distance=2 * thickness)[0] != solid:
                raise ValueError("Each arm needs a clear hole for the cap and sound card beside it")
    return beside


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


def _balance(d, tip, mouth, centres):
    """Return the depth of the centre of mass below the bearing point and the lean from one misplaced cup."""
    parts = [(d["mass_arm"], UP * (mouth + d["arm_thickness"] * (i + 0.5))) for i in range(2)]
    parts += [(d["mass_cup"], centre) for centre in centres]
    parts.append((d["mass_pen_cap"], UP * (mouth + d["pen_cap_length"] / 2)))
    total = sum(mass for mass, _ in parts)
    middle = sum((mass * place for mass, place in parts), Vector()) / total
    below = tip - middle.z
    if below < 1 or hypot(middle.x, middle.y) > 0.001:
        raise ValueError("The centre of mass must hang at least 1 cm below the bearing point, on the axis")
    return total, below, degrees(atan2(d["mass_cup"] * 0.5 / total, below))


def _wind(d, total, tip, mouth):
    """Estimate the breeze that starts the rotor and the wind that tips the stand, in metres per second."""
    area = pi * (d["cup_radius"] / 100) ** 2
    turning = (HOLLOW - ROUNDED) * area * d["cup_offset"] / 100
    # A flat end turning on a flat roof rubs at two thirds of its radius.
    friction = 0.3 * total / 1000 * GRAVITY * d["skewer_diameter"] / 200 * 2 / 3
    start = sqrt(friction / (0.5 * AIR * turning))
    cups = (HOLLOW + ROUNDED + 1.2) * area * (mouth + d["cup_radius"]) / 100
    bottle = BOTTLE * 2 * d["bottle_radius"] * d["bottle_height"] / 1e4 * d["bottle_height"] / 200
    hold = d["mass_stand"] / 1000 * GRAVITY * d["bottle_foot_radius"] / 100
    tipping = sqrt(hold / (0.5 * AIR * (cups + bottle)))
    push = hold / (tip / 100)
    if start > 1 or tipping < 8 or push < 0.5:
        raise ValueError("The rotor must start below 1 m/s and the stand must hold to at least 8 m/s and 0.5 N")
    return start, tipping, push


def assemble() -> None:
    """Check the bearing, the four cups and the free sweep above the bottle."""
    d = dimensions()
    tip = d["skewer_length"]
    mouth = tip - d["pen_cap_depth"]
    lid_top = d["bottle_height"]
    play = d["pen_cap_bore"] - d["skewer_diameter"]
    if not 0 < play or not d["pen_cap_bore"] < d["pen_cap_diameter"] or d["lid_hole"] < d["skewer_diameter"]:
        raise ValueError("The skewer must turn inside the pen cap and pass the lid")

    card = material("Brown corrugated card", (0.52, 0.30, 0.13), (16, 6, 12), 0.024)
    paper = material("Cream paper cup", (0.83, 0.74, 0.55), (13, 13, 13), 0.005)
    rim = material("Cup rolled rim", (0.88, 0.82, 0.68), (10, 10, 10), 0.004)
    tape = material("Clear tape", (0.66, 0.78, 0.84), (8, 8, 8), 0.003)
    marked = material("Paper cup coloured red", (0.75, 0.10, 0.05), (13, 13, 13), 0.005)
    teal = material("Teal pen cap", (0.03, 0.42, 0.38), (6, 6, 6), 0.004)
    beside = _cross(d, mouth, card)
    cups = [
        _cup(d, side, mouth + d["arm_thickness"] * (side % 2 + 1), marked if side == 3 else paper, rim, tape)
        for side in range(4)
    ]
    centres = [centre for _, centre in cups]

    # Bounding rectangles give a conservative separation for each adjacent pair.
    points = [[vertex.co for vertex in cup.data.vertices] for cup, _ in cups]
    bounds = [[(min(p[i] for p in cup), max(p[i] for p in cup)) for i in range(2)] for cup in points]
    gaps = [max(max(a[0] - b[1], b[0] - a[1]) for a, b in zip(left, right)) for left, right in combinations(bounds, 2)]
    to_cap = min(hypot(p.x, p.y) for cup in points for p in cup) - d["pen_cap_diameter"] / 2
    if min(gaps) <= 0 or to_cap < 1:
        raise ValueError("Cups need space from each other and from the pen cap")

    # The rotor leans until the mouth of the pen cap touches the skewer.
    lean = atan(play / 2 / d["pen_cap_depth"])
    reach = max(hypot(p.x, p.y) for cup in points for p in cup)
    clearance = tip - d["pen_cap_depth"] * cos(lean) - reach * sin(lean) - lid_top
    if clearance < 1:
        raise ValueError("The leaning cross must stay at least 1 cm above the bottle lid")
    total, below, off = _balance(d, tip, mouth, centres)
    start, tipping, push = _wind(d, total, tip, mouth)

    outer, bore = d["pen_cap_diameter"] / 2, d["pen_cap_bore"] / 2
    top = mouth + d["pen_cap_length"]
    _lathe("Pen cap", [(outer, mouth), (outer, top - 0.12), (outer - 0.12, top), (0.01, top)], teal)
    fillet = [(outer + 0.02, mouth + 2), (outer + 0.02, mouth + 0.64), (outer + 0.9, mouth + 0.64)]
    for side in range(4):
        angle, half = pi * side / 2, 0.4
        across = Vector((-sin(angle), cos(angle), 0))
        along = Vector((cos(angle), sin(angle), 0))
        rows = [along * r + across * edge + UP * z for edge in (-half, half) for r, z in fillet]
        mesh_object("Tape corner", rows, [(0, 1, 4, 3), (1, 2, 5, 4)], tape)
    # Turn the finished rotor so that the pen cap shows between two cups.
    for part in list(bpy.context.scene.objects):
        part.matrix_world = Matrix.Rotation(pi / 8, 4, "Z") @ part.matrix_world
    _stand(d)
    print(
        f"Cups lie flat on four arms, {min(gaps):.2f} cm apart and {to_cap:.2f} cm from the pen cap. "
        f"Card beside the cap {beside:.2f} cm. Play in the cap {play:.2f} cm (bore {2 * bore:.2f} cm)."
    )
    print(
        f"Rotor {total:.0f} g, centre of mass {below:.2f} cm below the bearing, lean limit {degrees(lean):.1f} degrees, "
        f"lean with one cup 0.5 cm off {off:.1f} degrees, clearance above the lid {clearance:.2f} cm when leaning."
    )
    print(
        f"Skewer {tip - lid_top:.1f} cm above the lid. Estimated start at {start:.1f} m/s, tipping at {tipping:.1f} m/s, "
        f"sideways push at the top {push:.2f} N."
    )
    picnic_table(0, 26)
