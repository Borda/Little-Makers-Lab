"""Build a spaghetti tripod and measure its height for each spacing.

Purpose: Give the illustrator one view of a complete freestanding tower with all three feet visible.
Scope: Read centimetres from out/geometry.json. Straight strands meet inside a single clay ball. Each of the
    three bottom balls has a small flat patch for table contact. The top ball is pressed flat under an empty
    bottle cap and twenty loose coins wait on the table. Real clay distortion and bending are unmodelled.
Usage: Run make model spaghetti-tower or make render spaghetti-tower at the repository root.
Outputs: Add the widest tripod, table and lighting to the studio and log measured heights for every spacing.
Failure: Raise ValueError before saving if a leg misses its joint, the feet are misplaced, the tips overlap or the
    coins do not fit the cap.
Used by: The Blender studio in tools/studio.py during local model checks and illustrated builds.
"""

from itertools import combinations
from math import isclose, sqrt

import bpy
from geometry import cardboard_ring, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def _ball(centre, radius, clay, flat_top=None):
    """Press the underside against the tabletop, or the top against the cap, without moving the joint centre."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=centre, segments=48, ring_count=32)
    ball = bpy.context.object
    ball.name = "Clay joint"
    for vertex in ball.data.vertices:
        vertex.co.z = max(vertex.co.z, -centre.z)
        if flat_top is not None:
            vertex.co.z = min(vertex.co.z, flat_top)
    ball.data.materials.append(clay)
    bpy.ops.object.shade_smooth()
    return ball


def _cap_and_coins(d, bottom):
    """Set the open cap on the top ball and lay the coins for the test in two stacks beside the tower."""
    outside, wall, height = d["cap_diameter"] / 2, d["cap_wall"], d["cap_height"]
    radius, thickness = d["coin_diameter"] / 2, d["coin_thickness"]
    if radius >= outside - wall:
        raise ValueError("A coin must lie flat inside the cap")
    blue = material("Blue plastic cap", (0.05, 0.3, 0.78), (6, 6, 6), 0.004)
    gold = material("Brass coins", (0.85, 0.55, 0.12), (12, 12, 12), 0.004, 0.3)
    smooth_cylinder("Cap floor", (0, 0, bottom + wall / 2), outside, wall, blue, sides=96)
    cardboard_ring("Cap wall", (0, 0, bottom), outside, wall, height, blue)
    print(f"Cap fit verified: floor {bottom:.2f} cm, rim {bottom + height:.2f} cm above the table")
    for i in range(d["coins"]):
        x = 17.5 if i % 2 else 20.2
        place = (x + 0.05 * (i % 3), -1 + 0.04 * (i % 5), (i // 2 + 0.5) * thickness)
        smooth_cylinder(f"Coin {i + 1}", place, radius, thickness * 0.97, gold, sides=64)


def _check_fit(d, spacing, feet, crown, legs):
    """Measure world-space end faces, clay contact and height above the work surface."""
    bpy.context.view_layer.update()

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    for first, second in combinations(feet, 2):
        check("Foot spacing", (first.location - second.location).length, spacing)

    tips = []
    for foot, leg in zip(feet, legs, strict=True):
        check("Foot contact", min((foot.matrix_world @ v.co).z for v in foot.data.vertices), 0)
        caps = [leg.matrix_world @ face.center for face in leg.data.polygons if len(face.vertices) > 4]
        bottom, top = sorted(caps, key=lambda cap: cap.z)
        check("Strand length", (top - bottom).length, d["strand_length"])
        check("Lower end in centre of foot", (bottom - foot.location).length, 0)
        check("Upper end inside crown", (top - crown.location).length, d["tip_offset"])
        check("Upper end level", top.z, crown.location.z)
        tips.append(top)

    # The legs diverge downwards, so the top is the closest approach.
    for first, second in combinations(tips, 2):
        if (first - second).length <= 2 * d["strand_radius"]:
            raise ValueError("Spaghetti tips overlap inside the top ball")
    height = max((crown.matrix_world @ v.co).z for v in crown.data.vertices)
    print(f"Tower fit verified: foot spacing {spacing:g} cm, height {height:.2f} cm")


def assemble() -> None:
    """Check all four spacings and keep the widest one for the opening picture."""
    d = dimensions()
    clay = material("Turquoise clay", (0.008, 0.65, 0.55), (3, 3, 3), 0.028)
    coral = material("Coral clay", (0.96, 0.085, 0.035), (3, 3, 3), 0.028)
    pasta = material("Dry pasta", (1, 0.55, 0.072), (15, 15, 0.7), 0.006)
    radius = d["clay_radius"]
    if not 0 < d["flat_depth"] < radius or d["tip_offset"] + d["strand_radius"] >= radius:
        raise ValueError("Clay must enclose each strand end")
    narrow, middle, wide = d["spacings"]
    if not 2 * radius < narrow < d["challenge_spacing"] < middle < wide:
        raise ValueError("The feet must fit separately in each triangle")
    for spacing in (narrow, d["challenge_spacing"], middle, wide):
        # The centre-to-corner distance of an equilateral triangle is side / sqrt(3).
        reach = spacing / sqrt(3)
        rise = sqrt(d["strand_length"] ** 2 - (reach - d["tip_offset"]) ** 2)
        base = Vector((0, 0, radius - d["flat_depth"]))
        apex = base + Vector((0, 0, rise))
        crown = _ball(apex, radius, coral, radius - d["flat_depth"])
        feet, legs = [], []
        for x, y in ((0, 1), (-sqrt(3) / 2, -0.5), (sqrt(3) / 2, -0.5)):
            direction = Vector((x, y, 0))
            bottom = base + direction * reach
            top = apex + direction * d["tip_offset"]
            feet.append(_ball(bottom, radius, clay))
            bpy.ops.mesh.primitive_cylinder_add(
                radius=d["strand_radius"], depth=d["strand_length"], location=(bottom + top) / 2
            )
            leg = bpy.context.object
            leg.name = "Spaghetti"
            leg.rotation_euler = (top - bottom).to_track_quat("Z", "Y").to_euler()
            leg.data.materials.append(pasta)
            legs.append(leg)
        _check_fit(d, spacing, feet, crown, legs)
        if spacing != wide:
            for part in [*legs, *feet, crown]:
                bpy.data.objects.remove(part, do_unlink=True)

    _cap_and_coins(d, crown.location.z + radius - d["flat_depth"])
    slate = material("Blue slate", (0.035, 0.077, 0.15), (3, 3, 3), 0.013)
    box("Table", (0, 0, -1), (400, 400, 2), slate, 0.15)
    target = Vector((0, 0, 8))
    light((-30, -15, 40), target, 19500, 25)
    light((25, 16, 34), target, 11000, 23)
