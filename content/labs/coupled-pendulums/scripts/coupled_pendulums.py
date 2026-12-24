"""Assemble and check the two pendulums suspended between stable chair backs.

Purpose: Show the common flexible support, equal pendulums, and the first bob's release position.
Scope: Make a static setup in centimetres. Check the suspension distances, the shorter
    challenge and the available clearance before saving the opening pose.
Usage: Run make model coupled-pendulums or make render coupled-pendulums from the repository root.
Outputs: Add two wooden chairs, a support cord, string and two rolled fabric bobs to the studio.
Failure: Stop Blender if a pendulum fails its specified length or the bobs cannot hang clear.
Used by: Standalone and publication builds through the local Blender studio.
"""

from itertools import pairwise
from math import isclose, pi, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cord(name: str, top: Vector, bottom: Vector, radius: float, surface: bpy.types.Material) -> None:
    """Join two specified suspension points with a cord of fixed thickness."""
    delta = bottom - top
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=delta.length, location=(top + bottom) / 2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(surface)


def assemble() -> None:
    """Check equal suspension lengths, the shorter challenge and unobstructed space."""
    spec = dimensions()
    height, span = spec["pivot_height"], spec["support_span"]
    separation, length = spec["pivot_separation"], spec["pendulum_length"]
    radius, release = spec["sock_diameter"] / 2, spec["release_offset"]
    sag = spec["cord_sag"]
    short_length = length - spec["challenge_shortening"]
    wood = material("Warm maple", (0.50, 0.26, 0.10), (18, 18, 0.23), 0.034)
    seat = material("Blue chair seats", (0.044, 0.31, 0.37), (8, 8, 7), 0.025)
    floor = material("Pale stone floor", (0.51, 0.61, 0.64), (14, 14, 5), 0.034)
    rope = material("Natural cotton cord", (0.85, 0.67, 0.36), (14, 14, 14), 0.024)
    yarn = (
        material("Vermilion sock", (0.84, 0.17, 0.053), (9, 15, 11), 0.12),
        material("Blue sock", (0.069, 0.30, 0.74), (9, 15, 11), 0.12),
    )
    box("Floor", (0, 0, -0.75), (270, 230, 1.5), floor, 0)
    for sign in (-1, 1):
        inside = sign * (span / 2 + 1.5)
        outside = inside + sign * 27
        centre = (inside + outside) / 2
        for y in (-14, 14):
            box("Inner chair back post", (inside, y, (height + 4) / 2), (3, 3, height + 4), wood, 0.45)
            box("Outer chair leg", (outside, y, 16), (3, 3, 32), wood, 0.4)
        box("Chair seat", (centre, 0, 32), (32, 34, 3), seat, 0.8)
        box("Chair back rail", (inside, 0, height), (3, 31, 4), wood, 0.45)

    # The cord hangs lower at the two knots, so it can yield and pass each tug on.
    # Swing motion is perpendicular to it.
    anchors = (Vector((-span / 2, 0, height)), Vector((span / 2, 0, height)))
    pivots = tuple(Vector((side * separation / 2, 0, height - sag)) for side in (-1, 1))
    points = (anchors[0], *pivots, anchors[1])
    for a, b in pairwise(points):
        _cord("Shared support cord", a, b, 0.32, rope)

    centres = (
        pivots[0] + Vector((0, -release, -sqrt(length**2 - release**2))),
        pivots[1] + Vector((0, 0, -length)),
    )
    short_centre = pivots[1] - Vector((0, 0, short_length))
    for label, top, centre, color in zip(("A", "B"), pivots, centres, yarn, strict=True):
        attachment = centre + (top - centre).normalized() * radius
        _cord(f"Pendulum {label} string", top, attachment, 0.2, rope)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=radius, location=centre)
        bob = bpy.context.object
        bob.name = f"Rolled sock {label}"
        bob.data.materials.append(color)
        for face in bob.data.polygons:
            face.use_smooth = True
        bpy.ops.mesh.primitive_torus_add(major_radius=radius + 0.05, minor_radius=0.2, location=centre)
        band = bpy.context.object
        band.name = f"String around sock {label}"
        band.rotation_euler = (pi / 2, 0, pi / 2)
        band.data.materials.append(rope)

    # Spacing along the cord is the closest the swing planes and their bobs can approach.
    lengths = [(top - centre).length for top, centre in zip(pivots, centres, strict=True)]
    clearance = separation - 2 * radius
    # One piece runs from the knot to the sock, once around it, and leaves an end for both knots.
    spare = spec["string_length"] - (length - radius) - 2 * pi * radius
    if not (
        all(isclose(v, length, abs_tol=0.001) for v in lengths)
        and isclose((pivots[1] - short_centre).length, short_length, abs_tol=0.001)
        and min(centres[0].z, centres[1].z, short_centre.z) - radius > 0
        and clearance > 0
        and spare >= 10
        and span / 2 - separation / 2 > radius
    ):
        raise ValueError("Check pendulum lengths and clearances between the chairs")
    print(f"Pendulum lengths {length:g} cm; challenge {short_length:g} cm; swing planes {separation:g} cm apart")
    print(f"Release offset {release:g} cm; minimum gap between bobs {clearance:g} cm")
    print(f"Cord sag {sag:g} cm; string left for knots {spare:.1f} cm")
    light((-47, -58, 110), (0, 0, 48), 95000, 57)
    light((52, -30, 70), (0, 0, 50), 47000, 47)
